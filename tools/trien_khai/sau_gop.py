"""Máy quản lý chạy ngay sau khi gộp MR. Mặc định chỉ kiểm. Không có chức năng gộp hoặc đẩy Git."""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time

# Đúng hai kho trên .99 của Toàn. M7 dùng job trên main của chính kho M7.
JOBS = {
    "m12": (2, "deploy-99", {"source-boundary", "database-runtime", "backend-core", "frontend",
                             "pester-security-static", "security-source-scanners", "security-powershell-scan", "build-images",
                             "historical-jwt-source-receipt-preview", "preflight-summary", "runtime-summary",
                             "backend-tests: [ApiContract]", "backend-tests: [Integration]"}),
    "m8": (6, "deploy_m8_99", {"api_contract_diff", "dotnet", "governance", "observability_rules",
                              "pii_scan", "publish_images", "security_scan", "tts_candidate_selftest"}),
}
# ID người dùng GitLab .66 của hai mã được cấp. Khi cấp lại phải đối chiếu ID mới.
BOT_IDS = {2: 7, 6: 11}
ACTIVE = {"created", "preparing", "waiting_for_resource", "pending", "running", "scheduled"}
HEX = re.compile("[a-f0-9]{40}")
# Dùng SSH đã xác minh của máy chú. API HTTP chỉ đi trên loopback của .66. Mã đi qua stdin,
# không qua argv, tệp hay log. Không dùng proxy, không theo chuyển hướng.
RELAY = """import http.client, json, os, sys, pwd
if pwd.getpwuid(os.geteuid()).pw_name != 'chudung':
    sys.exit(1)
try:
    token, method, path, body = json.load(sys.stdin)
    c = http.client.HTTPConnection('127.0.0.1', 80, timeout=25)
    c.request(method, path, None if body is None else json.dumps(body),
              headers={'Host':'192.168.1.66', 'PRIVATE-TOKEN':token, 'Content-Type':'application/json'})
    r = c.getresponse()
    if r.status not in (200,201):
        sys.exit(1)
    obj=json.loads(r.read(3000000))
    if isinstance(obj,list) and r.getheader('X-Next-Page'):
        sys.exit(1)
    print(json.dumps(obj))
except Exception:
    sys.exit(1)
"""


class Blocked(Exception):
    pass


def require(ok, why):
    if not ok:
        raise Blocked(why)


def api_for(project):
    require(project in (2, 6) and os.name == "nt", "Cần chạy trên máy quản lý.")
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as reg:
        pack = json.loads(winreg.QueryValueEx(reg, "GITLAB66_AI_TOKEN")[0])
    key = pack[str(project)]
    require(isinstance(key, str) and 16 < len(key) < 512 and key.isprintable(), "Mã chưa sẵn sàng.")

    def call(endpoint, body=None):
        require(endpoint.startswith("/") and ".." not in endpoint, "Đường dẫn sai.")
        if body is not None:
            require(endpoint == "/pipeline" or re.fullmatch(r"/jobs/[1-9][0-9]*/play", endpoint),
                    "Chỉ tạo pipeline hoặc chạy job đã xác minh.")
        args = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "IdentitiesOnly=yes",
                "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=8", "gf66",
                "python3 -IB -c " + shlex.quote(RELAY)]
        request = [key, "GET" if body is None else "POST", f"/api/v4/projects/{project}" + endpoint, body]
        r = subprocess.run(args, input=json.dumps(request).encode(), capture_output=True, timeout=45)
        require(r.returncode == 0, "GitLab chưa xác nhận thao tác. Đọc lại pipeline trước khi thử lại.")
        return json.loads(r.stdout)

    return call


def verify_merge(api, project, iid, checked, main, high):
    require(type(iid) is int and iid > 0 and HEX.fullmatch(checked) and HEX.fullmatch(main), "Sai mã MR hoặc SHA.")
    mr = api(f"/merge_requests/{iid}")
    require(mr.get("iid") == iid and mr.get("state") == "merged" and mr.get("merged_at")
            and mr.get("target_project_id") == mr.get("source_project_id") == project
            and mr.get("target_branch") == "main" and mr.get("sha") == checked,
            "MR chưa gộp hoặc khác bản đã kiểm ba vòng.")
    # Không chấp nhận SHA của nhánh nguồn cho một lần gộp đã sinh commit khác.
    merged = mr.get("merge_commit_sha") or mr.get("squash_commit_sha") or checked
    require(main == merged, "Sai commit sau gộp.")
    if high:
        approvals = api(f"/merge_requests/{iid}/approvals")
        require(any(a.get("user", {}).get("username") == "toan.it"
                    for a in approvals.get("approved_by", [])), "Chưa xác minh được Toàn duyệt trên GitLab.")
    ref = api("/repository/branches/main")
    require(ref.get("protected") is True and ref.get("commit", {}).get("id") == main, "main đã đổi hoặc không được bảo vệ.")


def pipeline_body(module, main):
    body = {"ref": "main"}
    if module == "m12":
        body["variables"] = [{"key": "OPS10_JWT_SELECTED_SOURCE_SHA", "value": main}]
    return body


def check_jobs(jobs, project, pid, main, deploy, required):
    names = {j["name"] for j in jobs}
    require(len(names) == len(jobs) and deploy in names and required <= names
            and not names.intersection({"publish_images_fast", "production-promotion", "candidate-gate"}),
            "Thiếu job hoặc sai loại pipeline.")
    for job in jobs:
        p = job["pipeline"]
        require(p["id"] == pid and p["project_id"] == project and p["sha"] == main
                and p["ref"] == "main" and job["commit"]["id"] == main and job["ref"] == "main",
                "Job không thuộc pipeline đang kiểm.")
        if job["name"] != deploy:
            require(job["status"] not in ("failed", "canceled", "skipped") or
                    (job["name"] == "publish_aux_images" and job["allow_failure"] is True),
                    "Có bước kiểm không đạt.")
            if job["status"] != "success" and not (job["name"] == "publish_aux_images" and job["allow_failure"] is True):
                return None
    return next(j for j in jobs if j["name"] == deploy)


def execute(api, module, iid, checked, main, high=True, apply=False, resume=None, wait=time.sleep):
    project, deploy, required = JOBS[module]
    verify_merge(api, project, iid, checked, main, high)
    if not apply and not resume:
        return "Đã đối chiếu MR và main. Chưa tạo pipeline."
    if resume is None:
        prior = api(f"/pipelines?ref=main&sha={main}&source=api&per_page=100")
        require(not prior, "Đã có pipeline API cùng SHA. Kiểm tra và dùng --tiep với ID cũ.")
        pid = api("/pipeline", pipeline_body(module, main))["id"]
    else:
        pid = resume
    require(type(pid) is int and pid > 0, "Sai mã pipeline.")
    print(f"{module} main={main} pipeline={pid}", flush=True)
    played = False
    deadline = time.monotonic() + 14400
    while time.monotonic() < deadline:
        pl = api(f"/pipelines/{pid}")
        require(pl["id"] == pid and pl["project_id"] == project and pl["ref"] == "main" and pl["sha"] == main and
                pl["user"].get("id") == BOT_IDS[project] and
                pl["user"]["username"].startswith(f"project_{project}_bot_") and
                pl["source"] == "api" and pl["status"] in ACTIVE | {"success", "manual"},
                "Pipeline lỗi, sai nguồn hoặc sai SHA.")
        if pl["status"] in ("created", "preparing", "pending"):
            if not apply:
                return "Đang chuẩn bị."
            wait(30)
            continue
        jobs = api(f"/pipelines/{pid}/jobs?per_page=100")
        job = check_jobs(jobs, project, pid, main, deploy, required)
        if job is not None:
            require(job["status"] in ACTIVE | {"success", "manual"}, "Job triển khai không đạt.")
            if job["status"] in ("success", "manual"):
                variables = api(f"/pipelines/{pid}/variables?per_page=100")
                pairs = [(x["key"], x["value"]) for x in variables]
                expected = pipeline_body(module, main).get("variables", [])
                require(pairs == [(x["key"], x["value"]) for x in expected], "Sai biến pipeline.")
                verify_merge(api, project, iid, checked, main, high)
            if job["status"] == "success":
                return f"Job {deploy} đạt, SHA {main}. Đối chiếu lại phiên bản đang chạy."
            if apply and not played and job["status"] == "manual":
                busy = api("/jobs?scope[]=running&scope[]=pending&scope[]=waiting_for_resource&scope[]=preparing&per_page=100")
                require(all(j["name"] != deploy for j in busy), "Có lượt triển khai khác.")
                job_id = job["id"]
                require(type(job_id) is int and job_id > 0, "Sai ID job.")
                response = api(f"/jobs/{job_id}/play", {})
                require(response["id"] == job_id and response["name"] == deploy and response["commit"]["id"] == main,
                        "Chưa xác minh được job đã bấm.")
                played = True
        if not apply:
            return "Chưa có kết quả cuối của job."
        wait(30)
    raise Blocked("Hết thời gian chờ. Kiểm tra pipeline cũ trước khi tiếp tục.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("module", choices=JOBS)
    p.add_argument("mr", type=int)
    p.add_argument("sha_ba_vong", help="SHA 40 ký tự của nhánh nguồn đã kiểm đủ ba vòng.")
    p.add_argument("sha_sau_gop", help="SHA 40 ký tự nhận lại từ GitLab sau khi gộp.")
    p.add_argument("--thuong", action="store_true", help="Chỉ dùng khi đã phân loại thường theo A5.")
    p.add_argument("--thuc-hien", action="store_true", help="Chạy sau khi đã kiểm đủ điều kiện của bản thử.")
    p.add_argument("--tiep", type=int, help="ID pipeline hiện có.")
    a = p.parse_args()
    try:
        print(execute(api_for(JOBS[a.module][0]), a.module, a.mr, a.sha_ba_vong, a.sha_sau_gop,
                      high=not a.thuong, apply=a.thuc_hien, resume=a.tiep))
        return 0
    except Blocked as exc:
        print(str(exc))
    except Exception:
        print("Chưa xác minh được dữ liệu GitLab hoặc biến người dùng. Dừng.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
