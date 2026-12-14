import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import subprocess

import phien_ban as pb


def fake_docker(host):
    return "\n".join(name + "|" + prefix + "ba74a7c2" + "|Up 3 days (healthy)"
                     for h, ns in pb.APPS.values() if host == h for name, prefix in ns.items())


class Versions(unittest.TestCase):
    def test_safe_results_and_missing(self):
        line = "KET-QUA m7 day=khong deploy=bo-qua sha=b9f4b99 ly-do=ci-red"
        other = "KET-QUA m12 day=loi deploy=loi sha=0000000 ly-do=unknown-private"
        out = pb.results([line, other])
        self.assertEqual(out["m7"], line)
        self.assertIsNone(out["m8"])
        self.assertNotIn("private", out["m12"])
        for bad in [[line, line], [line + " more"], [line.replace("ci-red", "chi-kiem-se-deploy")],
                    [line.replace("m7", "m3")]]:
            with self.assertRaises(ValueError):
                pb.results(bad)

    def test_collect_once_per_host(self):
        calls = []
        data = pb.collect(lambda host: calls.append(host) or fake_docker(host))
        self.assertEqual(sorted(calls), [63, 98, 99])
        self.assertEqual(set(data["apps"]), {"m12", "m34-m9", "m8", "m5", "m6", "m7"})
        for app in data["apps"].values():
            self.assertEqual(app["status"], "consistent")
            self.assertEqual(app["revision"], "ba74a7c2")

    def test_missing_or_mixed_image_never_advertises_one_version(self):
        rows = fake_docker(63)
        for value, label in ((None, "unreachable"), ("", "missing"), (rows.splitlines()[0], "missing"),
                             (rows.replace("ba74a7c2", "caba2345", 1), "mixed"),
                             (rows.replace("healthy", "unhealthy", 1), "not-ready"),
                             (rows.replace("healthy", "health: starting"), "not-ready"),
                             (rows.replace("m7-api:", "other:"), "unrecognized"),
                             (rows.replace("ba74a7c2", "latest"), "unrecognized"),
                             (rows + "\n" + rows, "unrecognized")):
            with self.subTest(label=label):
                result = pb.inspect_app("m7", value)
                self.assertEqual(result["status"], label)
                self.assertIsNone(result["revision"])

    def test_no_healthcheck_does_not_imply_healthy(self):
        result = pb.inspect_app("m8", fake_docker(99).replace(" (healthy)", ""))
        self.assertEqual(result["containers"]["m8-worker-1"]["state"], "running")

    def test_only_whitelisted_fields_even_when_unavailable(self):
        sample = fake_docker(63) + "\nunrelated|personal|Up 6 days"
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            pb.publish(folder, pb.collect(lambda host: sample))
            file = folder / pb.SNAPSHOT
            self.assertNotIn("personal", file.read_text())
            pb.publish(folder, pb.collect(lambda host: None))
            self.assertEqual(json.loads(file.read_text())["apps"]["m7"]["status"], "unreachable")
            self.assertEqual(list(folder.iterdir()), [file])

    @patch("phien_ban.subprocess.run")
    def test_ssh_timeout_and_unknown_hosts(self, run):
        run.side_effect = subprocess.TimeoutExpired("ssh", 5)
        self.assertIsNone(pb.ssh_read(99))
        with self.assertRaises(ValueError):
            pb.ssh_read(66)
        self.assertEqual(run.call_count, 1)
