"""FLEET-OPS-R5 11-29: 117 'PROVENANCE write failed ... retry next tick' lines (archive dirs deleted 11-21/22, or owned by another job id) were logged
every tick forever; a failed write is classified, marked on the job and posted once per tick/group, permanent ones are never retried."""
import importlib
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
GONE = "[Errno 2] No such file or directory: '/srv/x/closed/s81_head/t__abc/AUTOPILOT.json'"
OWN = "provenance job id does not own this archive"


class T(unittest.TestCase):
    def setUp(self):
        import autopilot
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["AP_DIR"] = self.tmp.name
        self.ap = ap = importlib.reload(autopilot)
        ap.DRY = False
        ap.save_state = lambda st: None
        self.logs, self.posts = [], []
        ap.log = self.logs.append
        ap.coord_append = lambda rel, line: self.posts.append((rel, line))

    def tearDown(self):
        os.environ.pop("AP_DIR", None)
        self.tmp.cleanup()

    def job(self, i, host="epyc10", die="s81_head"):
        return {"id": i, "status": "SIGNED-UNVERSIONED", "die": die, "type": "t", "archive": f"{host}:/a/{i}", "history": []}

    def test_classify(self):
        c = self.ap.prov_error_class
        self.assertEqual(c(GONE), "gone")
        self.assertEqual(c(OWN), "owner")
        self.assertEqual(c("ssh: connect to host timed out"), "transient")
        self.assertEqual(c("[Errno 28] No space left on device"), "transient")
        self.assertEqual(c("[Errno 13] Permission denied: '/a/PROVENANCE.json'"), "transient")

    def test_permanent_marks_once_and_posts_one_line_per_group(self):
        st = {"jobs": {}}
        batch = []
        for i in range(5):
            j = self.job("j%d" % i)
            st["jobs"][j["id"]] = j
            self.assertEqual(self.ap.prov_write_failed(st, j, GONE, batch), "gone")
        j = self.job("k1", host="epyc9", die="s81")
        self.ap.prov_write_failed(st, j, OWN, batch)
        self.ap.prov_flush_batch(batch)
        self.assertEqual(len(self.posts), 2)                       # (gone, epyc10, s81_head) x5 and (not-owner, epyc9, s81) x1
        self.assertIn("5 s81_head job(s) on epyc10", self.posts[0][1] + self.posts[1][1])
        self.assertTrue(all(self.ap.prov_write_skip(x) for x in st["jobs"].values()))
        self.assertEqual(st["jobs"]["j0"]["prov_write_state"], "archive-gone")
        self.assertEqual(j["prov_write_state"], "not-owner")
        # a second failure of an already marked job does not post again
        b2 = []
        self.ap.prov_write_failed(st, st["jobs"]["j0"], GONE, b2)
        self.assertEqual(b2, [])

    def test_transient_retried_then_marked_and_posted_after_three(self):
        st = {"jobs": {}}
        j = self.job("t1")
        for n in (1, 2):
            b = []
            self.ap.prov_write_failed(st, j, "ssh timeout", b)
            self.assertEqual(b, [])
            self.assertFalse(self.ap.prov_write_skip(j))
        b = []
        self.ap.prov_write_failed(st, j, "ssh timeout", b)
        self.assertEqual(len(b), 1)
        self.assertEqual(j["prov_write_state"], "failing")
        self.assertFalse(self.ap.prov_write_skip(j))               # still retried
        self.ap.prov_write_ok(j)
        self.assertNotIn("prov_write_fail_n", j)
        self.assertNotIn("prov_write_state", j)

    def _retry_setup(self, results):
        ap = self.ap
        ap._ru_fingerprint = lambda: "F"
        ap.apply_legacy = lambda j: False
        ap.resign_carry = lambda j: None
        ap.resolve_provenance = lambda src, flow="", die=None: {"src_commit": "c" * 40, "flow_tag": "flow-x"}
        self.written = []
        ap.record_signed = lambda st, j, host, so: self.written.append(j["id"]) or True
        ap.write_provenance = lambda h, d, j: results[j["id"]]
        jobs = {i: dict(self.job(i), src="main@" + "0" * 40, signoff={}) for i in results}
        return {"jobs": jobs}

    def test_retry_unversioned_gone_is_not_retried_every_tick(self):
        calls = []
        res = {"a1": {"error": GONE}, "a2": {"error": GONE}, "a3": {}}
        st = self._retry_setup(res)
        orig = self.ap.write_provenance
        self.ap.write_provenance = lambda h, d, j: calls.append(j["id"]) or orig(h, d, j)
        self.ap.retry_unversioned(st)
        self.assertEqual(sorted(calls), ["a1", "a2", "a3"])
        self.assertEqual(self.written, ["a3"])
        self.assertEqual(len(self.posts), 1)                       # one aggregated line for both
        self.assertIn("2 s81_head job(s)", self.posts[0][1])
        calls.clear()
        self.ap.retry_unversioned(st)
        self.assertEqual(calls, ["a3"])                            # a1/a2 permanent: never written again (a3's record_signed is stubbed)
        self.assertEqual(len(self.posts), 1)

    def test_retry_unversioned_success_unchanged(self):
        st = self._retry_setup({"b1": {}})
        self.ap.retry_unversioned(st)
        self.assertEqual(self.written, ["b1"])
        self.assertEqual(self.posts, [])
        self.assertNotIn("prov_write_state", st["jobs"]["b1"])


if __name__ == "__main__":
    unittest.main()
