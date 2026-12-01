"""P-AUTOPILOT-TICK-OVERRUN 11-29: retry_unversioned memoises negative provenance verdicts (6 h, key = job inputs + tag/canaries/release-cache
fingerprint) and never exceeds its phase budget (round-robin cursor)."""
import importlib
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
NEG = "no flow release tag carries this commit's flow"


class T(unittest.TestCase):
    def setUp(self):
        import autopilot
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["AP_DIR"] = self.tmp.name
        self.ap = ap = importlib.reload(autopilot)
        ap.DRY = False
        self.calls = []
        self.fp = ["F1"]
        ap._ru_fingerprint = lambda: self.fp[0]
        ap.apply_legacy = lambda j: False
        ap.resign_carry = lambda j: None
        ap.log = lambda m: None
        self.written = []
        ap.write_provenance = lambda h, d, j: self.written.append(j["id"]) or {}
        ap.record_signed = lambda st, j, host, so: True

        def resolve(src, flow="", die=None):
            self.calls.append(src)
            return self.result(src)
        self.result = lambda src: {"src_commit": "x" * 40, "flow_tag": "", "error": NEG}
        ap.resolve_provenance = resolve
        self.st = {"jobs": {f"j{i:02d}": {"id": f"j{i:02d}", "status": "SIGNED-UNVERSIONED", "archive": "h:/a/%d" % i, "src": f"main@{i:040d}",
                                          "die": "s81", "type": "t", "signoff": {"odb": "/d/%d" % i}} for i in range(8)}}

    def tearDown(self):
        os.environ.pop("AP_DIR", None)
        self.tmp.cleanup()

    def memo(self):
        return json.loads((Path(self.tmp.name) / "retry_unversioned_memo.json").read_text())

    def test_negative_skipped_next_tick(self):
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 8)
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 8)                 # all memo-skipped

    def test_key_change_reresolves_only_that_job(self):
        self.ap.retry_unversioned(self.st)
        self.st["jobs"]["j03"]["signoff"] = {"odb": "/d/new"}
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 9)

    def test_fingerprint_change_reresolves_all(self):
        self.ap.retry_unversioned(self.st)
        self.fp[0] = "F2"                                   # new flow tag / canaries.json / release cache
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 16)

    def test_expiry_6h(self):
        self.ap.retry_unversioned(self.st)
        m = self.memo()
        for k in m:
            if k != "_cursor":
                m[k]["t"] -= 7 * 3600
        (Path(self.tmp.name) / "retry_unversioned_memo.json").write_text(json.dumps(m))
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 16)

    def test_transient_error_not_memoised(self):
        self.result = lambda src: {"src_commit": "", "flow_tag": "", "error": "flow watch list tools/flow_canary/canaries.json unreadable"}
        self.ap.retry_unversioned(self.st)
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 16)

    def test_promotion_not_memoised(self):
        self.result = lambda src: {"src_commit": "y" * 40, "flow_tag": "flow-x"}
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.written), 8 if self.ap.RETRY_UNVERSIONED_MAX >= 8 else self.ap.RETRY_UNVERSIONED_MAX)

    def test_budget_guard_and_cursor_resume(self):
        ap = self.ap
        ap.RETRY_UNVERSIONED_S = 1.0
        ap.RETRY_UNVERSIONED_GUARD_S = 0
        slow = lambda src: (time.sleep(0.45), {"src_commit": "", "flow_tag": "", "error": NEG})[1]
        self.result = slow
        t = time.time()
        ap.retry_unversioned(self.st)
        self.assertLess(time.time() - t, 2.5)               # one batch of 6 (parallel) then stop; never 8 serial
        first = len(self.calls)
        self.assertLess(first, 8 + 1)
        ap.RETRY_UNVERSIONED_S = 180
        ap.retry_unversioned(self.st)                       # resumes: the rest, not the memoised first batch
        self.assertEqual(len(self.calls), 8)


    def test_slow_key_does_not_hold_phase(self):
        ap = self.ap
        ap.RETRY_UNVERSIONED_S = 2.0
        ap.RETRY_UNVERSIONED_GUARD_S = 1.0

        def result(src):
            if src.endswith("%040d" % 3):
                time.sleep(8)                               # a missing-commit origin fetch
            return {"src_commit": "", "flow_tag": "", "error": NEG}
        self.result = result
        t = time.time()
        ap.retry_unversioned(self.st)
        self.assertLess(time.time() - t, 3.5)               # not 8 s
        m = self.memo()
        self.assertEqual(len([k for k in m if k != "_cursor"]), 7)      # the 7 fast keys memoised, the slow one retried next tick
        self.assertEqual(m["_cursor"], "j02")

    def test_src_missing_memo_one_hour(self):
        self.result = lambda src: {"src_commit": "", "flow_tag": "", "error": "src commit abc not found on origin (main): push it"}
        self.ap.retry_unversioned(self.st)
        n = len(self.calls)
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), n)                # skipped within the hour
        m = self.memo()
        for k in m:
            if k != "_cursor":
                m[k]["t"] -= 3700
        (Path(self.tmp.name) / "retry_unversioned_memo.json").write_text(json.dumps(m))
        self.ap.retry_unversioned(self.st)
        self.assertEqual(len(self.calls), 2 * n)


if __name__ == "__main__":
    unittest.main()
