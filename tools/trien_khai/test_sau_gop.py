"""Kiểm đường gọi API bằng mẫu nội bộ, hoàn toàn ngoại tuyến."""
import unittest
from unittest.mock import patch
import sau_gop as sg

SHA, HEAD = "a"*40, "b"*40


class Fake:
    def __init__(self, module):
        self.module = module
        p, dep, gates = sg.JOBS[module]
        self.mr = dict(iid=4, state="merged", merged_at="now", target_project_id=p, source_project_id=p,
                       target_branch="main", sha=HEAD, merge_commit_sha=SHA)
        self.tip = {"protected":True, "commit":{"id":SHA}}
        self.approved = True
        self.pipe = dict(id=22, project_id=p, sha=SHA, ref="main", source="api", status="manual",
                         user={"username": f"project_{p}_bot_abc", "id":{2:7,6:11}[p]})
        self.jobs = [dict(name=name, id=i+10, pipeline=self.pipe, ref="main", commit={"id":SHA},
                          status="success" if name != dep else "manual")
                     for i, name in enumerate([dep, *sorted(gates)])]
        self.previous = []
        self.busy = []
        self.variables = sg.pipeline_body(module, SHA).get("variables", [])
        self.posted = []
        self.shift = False
        self.shift_after_check = False

    def __call__(self, path, body=None):
        if body is not None:
            self.posted.append((path,body))
        if path == "/merge_requests/4":
            return self.mr
        if path.endswith("/approvals"):
            return {"approved_by":[{"user":{"username":"toan.it"}}] if self.approved else []}
        if path == "/repository/branches/main":
            if self.shift and self.posted:
                self.tip["commit"]["id"] = HEAD
            return self.tip
        if path.startswith("/pipelines?"):
            return self.previous
        if path == "/pipeline":
            return {"id":22}
        if path == "/pipelines/22":
            return self.pipe
        if path.startswith("/pipelines/22/jobs?"):
            return self.jobs
        if path.startswith("/pipelines/22/variables?"):
            if self.shift_after_check:
                self.tip["commit"]["id"]=HEAD
            return self.variables
        if path.startswith("/jobs?"):
            return self.busy
        if path == "/jobs/10/play":
            self.jobs[0]["status"] = "success"
            return self.jobs[0]
        raise AssertionError(path)

    def run(self, **opts):
        return sg.execute(self,self.module,4,HEAD,SHA,wait=lambda _: None,**opts)


class AfterMergeTests(unittest.TestCase):
    def test_default_readonly(self):
        a = Fake("m12")
        a.run()
        a.run(resume=22)
        self.assertFalse(a.posted)

    def test_only_one_post_per_action(self):
        for module in sg.JOBS:
            a=Fake(module)
            self.assertIn("đạt",a.run(apply=True))
            expected={"ref":"main"}
            if module=="m12":
                expected["variables"]=[{"key":"OPS10_JWT_SELECTED_SOURCE_SHA","value":SHA}]
            self.assertEqual(a.posted,[("/pipeline", expected),("/jobs/10/play",{})])

    def test_wrong_mr_or_branch(self):
        for change in ({"state":"opened"},{"sha":SHA},{"target_branch":"dev"},{"source_project_id":4},
                       {"target_project_id":4},{"merge_commit_sha":HEAD},{"merged_at":None}):
            a=Fake("m12")
            a.mr.update(change)
            with self.assertRaises(sg.Blocked):
                a.run(apply=True)
            self.assertFalse(a.posted)

    def test_existing_pipeline_approval_and_protection(self):
        for key,value in (("previous",[1]),("approved",False),("tip",{"protected":False})):
            a=Fake("m8")
            setattr(a,key,value)
            with self.assertRaises(sg.Blocked):
                a.run(apply=True)
            self.assertFalse(a.posted)

    def test_reject_stale_missing_failed_and_fast(self):
        for change in ("moved","busy","variable","missing","failed","other","job","sha","pipeline","user","fast"):
            a=Fake("m8")
            if change=="moved": a.shift=True
            if change=="busy": a.busy=[dict(name="deploy_m8_99")]
            if change=="variable": a.variables=[dict(key="M8_FAST_DEPLOY",value="true")]
            if change=="missing": a.jobs.pop()
            if change=="failed": a.jobs[1]["status"]="failed"
            if change=="other": a.pipe["source"]="web"
            if change=="job": a.jobs[0]["commit"]["id"]=HEAD
            if change=="sha": a.pipe["sha"]=HEAD
            if change=="pipeline": a.pipe["id"]=100
            if change=="user": a.pipe["user"]={"username":"another"}
            if change=="fast": a.jobs[1]["name"]="publish_images_fast"
            with self.subTest(change=change), self.assertRaises(sg.Blocked):
                a.run(apply=True)
            self.assertEqual(len(a.posted),1)

    def test_resume_completed_no_side_effects(self):
        a=Fake("m12")
        a.jobs[0]["status"]="success"
        self.assertIn("đạt",a.run(apply=True,resume=22))
        self.assertFalse(a.posted)

    def test_resume_blocks_different_bot_even_when_prefix_matches(self):
        for module in sg.JOBS:
            for state in ("success","manual"):
                a=Fake(module)
                a.pipe["user"]["id"] += 1
                a.jobs[0]["status"]=state
                with self.subTest(module=module,state=state), self.assertRaises(sg.Blocked):
                    a.run(apply=True,resume=22)
                self.assertFalse(a.posted)

    def test_resume_checks_variables_and_latest_branch_even_after_success(self):
        for module in sg.JOBS:
            for change in ("variables","tip"):
                a=Fake(module)
                a.jobs[0]["status"]="success"
                if change=="variables":
                    a.variables.append(dict(key="FAST",value="true"))
                else:
                    a.shift_after_check=True
                with self.subTest(module=module,change=change), self.assertRaises(sg.Blocked):
                    a.run(resume=22)
                self.assertFalse(a.posted)

    def test_relay_compiles_and_unknown_project_fails(self):
        compile(sg.RELAY, "<relay>", "exec")
        with patch.object(sg.subprocess,"run") as run, self.assertRaises(sg.Blocked):
            sg.api_for(3)
        run.assert_not_called()


if __name__=="__main__":
    unittest.main()
