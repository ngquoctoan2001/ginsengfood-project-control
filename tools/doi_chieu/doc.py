"""Đọc các máy thử Ginsengfood. Chỉ xuất số đếm, không lưu bản ghi chi tiết."""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal

import bai
import goi
import kho
import mau


MAY = {"m3": (99, "m34-pg-1"), "m12": (99, "m12-pg-ops-1"),
       "m8": (99, "m8-postgres-1"), "m7": (63, "m7-m7-db-1"),
       "m5": (98, "m5-gateway-postgres-1")}
MA = "('TPCN/BEAUTYSAM','TPCN/BOJOSAM','TPCN/NEUROSAM','TPCN/POWERSAM')"
TET = "SK-TET-DUONG-LICH-20270101"
BAN = f"""from event_programs p join event_program_versions v on v.program_id=p.id
          where p.program_code='{TET}' and p.published_version_no=1
          and v.version_no=1 and v.status='PUBLISHED'"""

# Câu lệnh cố định. Trích trường ngay trong PostgreSQL, không nhận tham số SQL từ người chạy.
CA = {
    "m3": {
        "web": f"""select s.sku_code sku, s.lot_code lot, w.ops_core_warehouse_id warehouse,
            s.unit, s.available_quantity available, s.reserved_quantity reserved, s.expiry_date hsd
            from ops_core_stock_snapshots s left join ops_core_warehouse_links w
            on s.warehouse_id=w.warehouse_id and w.is_active where s.sku_code in {MA}""",
        "tuoi": f"""select extract(epoch from (now()-min(captured_at)))::int giay
            from ops_core_stock_snapshots where sku_code in {MA}""",
        "giu": """select source_object_id source_id, allocation_id, ops_core_warehouse_id warehouse,
            uom_code unit, quantity, status, allocation_line_count as lines
            from ops_core_reservations where source_object_type='EXTERNAL_ORDER_ITEM'""",
        "gui": """select j->>'task_id' task, j->>'program_code' program,
            j->>'confirmation_window_started_at' as start, j->>'confirmation_window_expires_at' as "end",
            j->>'session_ends_at' session_end, created_at created, first_disposition ket_qua from (
              select convert_from(request_bytes,'UTF8')::jsonb j, created_at, first_disposition
              from order_ivr_command_outbox where command_type='SUBMIT') o""",
        "suat": f"""select sku_code sku,total_quantity amount from event_program_lines
            where version_id in (select v.id {BAN})""",
        "lich": f"""select replace(s->>'date','-','')||'-'||(s->>'slotCode') as session,
            ((s->>'date')||' '||(s->>'memberStart')||'+07')::timestamptz as start,
            ((s->>'date')||' '||(s->>'publicStart')||'+07')::timestamptz as public,
            ((s->>'date')||' '||(s->>'end')||'+07')::timestamptz as "end"
            from (select jsonb_array_elements(v.sessions::jsonb) as s {BAN}) a""",
    },
    "m12": {
        "xuong": f"""select s.sku_code sku, b.lot_code lot, b.warehouse_id warehouse,
            b.uom_code unit, b.available_quantity available, b.reserved_quantity reserved, l.expiry_date hsd
            from op_inventory_lot_balance b join op_external_finished_goods_lot l on b.item_id=l.external_lot_id
            join ref_sku s on s.sku_id=l.sku_id
            where b.item_type='FINISHED_GOODS_EXTERNAL_LOT' and s.sku_code in {MA}""",
        "phan_bo": """select source_object_id source_id, allocation_id, warehouse_id warehouse,
            uom_code unit, allocated_quantity quantity, allocation_status status,
            issued_adjustment_id is not null issued from op_inventory_allocation
            where source_object_type='EXTERNAL_ORDER_ITEM'""",
        "misa": """select count(*) so_luot_thu, count(*) filter (where
            sync_status='FAILED_NEEDS_REVIEW' and last_error_code='MISA_MAPPING_MISSING') thieu_anh_xa,
            count(distinct h.source_object_id) so_nguon,
            (select count(*) from misa_mapping) tong_anh_xa_he_thong
            from misa_sync_event e join accounting_handoff h using(accounting_handoff_id)
            where e.sync_mode='DryRun' and h.handoff_type='MATERIAL_ISSUE_ACCOUNTING'""",
        "tep": """select count(*) so_tep, count(distinct i.evidence_uri) so_duong_dan,
            count(*) filter(where p.form_instance_ids::jsonb ? i.form_instance_id::text) dung_phieu,
            count(*) filter(where i.evidence_hash ~ '^[a-fA-F0-9]{64}$'
                and i.file_size_bytes > 0) co_hash_va_co
            from op_operational_evidence_item i left join op_operational_evidence_packet p
            using(operational_evidence_packet_id)""",
    },
    "m8": {
        "nhan": """select task_id task, program_type program, confirmation_window_started_at as start,
            confirmation_window_expires_at as "end", session_ends_at session_end, created_at created
            from ivr_confirmation_tasks where call_purpose='ORDER_CONFIRMATION' or call_purpose is null""",
    },
    "m7": {
        "viec": f"""select t.sku_code sku, t.kind, t.session_ref as session, t.status, t.due_at due,
            exists(select 1 from m7.gh_product_compliance_profile p
                   where p.status='ACTIVE' and p.sku_id=t.sku_code) co_ho_so
            from m7.gh_event_program_task t join m7.gh_event_program_version v on t.program_version_id=v.id
            where v.program_code='{TET}' and v.version_no=1 and v.status='CURRENT'""",
        "video": """select j.id, j.channels->0->>'channel_ref' kenh,
            jsonb_array_length(j.channels::jsonb) so_kenh, j.approved_payload_sha256 is not null duyet,
            j.sku_code='MOCK-SELLABLE' ma_gia, j.status='PRODUCING' dang_dung,
            exists(select 1 from m7.gh_short_video_package p where p.short_video_id=j.short_video_id
            and p.revoked_at is null and p.size_bytes>0) co_goi,
            d.id yeu_cau, d.sent_at is not null da_gui, d.result_at is not null co_ket_qua
            from m7.gh_sentence_video_job j left join m7.gh_sentence_video_dispatch d
            on j.id=d.job_id and d.kind='PUBLISH' where j.id::text like '01a28246%'""",
    },
    "m5": {
        "trang": """select 'page_ref:'||translate(encode(sha256(convert_to(source_page_id::text,
            'UTF8')),'base64'),'+/=','-_') kenh from page_registry
            where page_role='TEST_PAGE' and status='ACTIVE'""",
        "bai": """select doc #>> '{source,m7JobId}' id, doc #>> '{source,m7RequestId}' yeu_cau
            from content_hub_record where doc #>> '{source,m7JobId}' like '01a28246%'""",
    },
}


def doc(ten):
    host, box = MAY[ten]
    db = 'postgres -d m5' if ten == "m5" else '"$POSTGRES_USER" -d "$POSTGRES_DB"'
    cmd = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
           "-o", "ConnectTimeout=6", f"ssv@192.168.1.{host}",
           f"docker exec -i {box} sh -c 'exec psql -X -qAtw -v ON_ERROR_STOP=1 -U {db}'"]
    sql = ["BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;", "SET LOCAL statement_timeout='5s';",
           "SET LOCAL TIME ZONE 'UTC';"]
    for q in CA[ten].values():
        sql.append(f"SELECT coalesce(json_agg(t),'[]') FROM ({q}) t;")
    r = subprocess.run(cmd, input="\n".join(sql + ["ROLLBACK;"]), capture_output=True,
                       timeout=30, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(ten)
    # json_agg composite có thể xuống dòng giữa hai phần tử.
    raw = r.stdout.strip()
    decoder = json.JSONDecoder(parse_float=Decimal)
    rows = {}
    for name in CA[ten]:
        rows[name], pos = decoder.raw_decode(raw)
        raw = raw[pos:].lstrip()
    if raw:
        raise ValueError(ten)
    return rows


def video(jobs, pages, posts):
    k = {"dong_video": len(jobs), "trang_thu": len(pages), "bai_m5": len(posts)}
    if len(jobs) == 1:
        j = jobs[0]
        for key in ("ma_gia", "dang_dung", "co_goi", "duyet", "da_gui", "co_ket_qua"):
            k[key] = int(bool(j[key]))
        k["dung_kenh"] = int(len(pages) == j["so_kenh"] == 1 and bool(j["kenh"])
                             and pages[0]["kenh"] == j["kenh"])
        k["bai_khop_ma"] = sum(bool(j["yeu_cau"]) and p["id"] == j["id"]
                                and p["yeu_cau"] == j["yeu_cau"] for p in posts)
    return k


def main():
    data, err = {}, []
    for ten in MAY:
        try:
            data.update(doc(ten))
        except (OSError, subprocess.TimeoutExpired, RuntimeError, ValueError):
            err.append(ten)
    out = {"luc_doc": datetime.now(timezone(timedelta(hours=7))).isoformat(timespec="seconds"),
           "khong_doc_duoc": err}
    if "m12" not in err:
        out["K06"] = data["tep"][0]
        out["K07"] = data["misa"][0]
    if "m7" not in err:
        out["N03_ma_khop_ho_so_active"] = len({v["sku"] for v in data["viec"] if v["co_ho_so"]})
    if "m3" not in err:
        out["tuoi_anh_ton_giay"] = data["tuoi"][0]["giay"]
        out["mau_quy_tac_video_m7_9ca5492a_m5_2b769228"] = mau.ma_video(data["suat"])
    nhom = [
        ("K01", kho.kiem, ("web", "xuong", "giu", "phan_bo")),
        ("G01", goi.kiem, ("gui", "nhan")),
        ("N01", bai.kiem, ("suat", "viec", "lich")),
        ("N04", video, ("video", "trang", "bai")),
    ]
    for ca, ham, inputs in nhom:
        if all(key in data for key in inputs):
            out[ca] = ham(*(data[key] for key in inputs))
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return int(bool(err))


if __name__ == "__main__":
    sys.exit(main())
