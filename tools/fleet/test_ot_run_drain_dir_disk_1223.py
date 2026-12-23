"""COORD 12-23: the drain check measures the disk the job's --dir really lies on (the probe resolves symlinks), and without a --dir the best permitted root.
Was: drain_state() probed STATUS_DIR (scratch2) for every job, so a job on scratch3 (184 GB usable) was refused for scratch2's 14 GB.
Runs the real scratch_disk() on probe output of epyc14's layout; the 150 GB root reserve, the 20 GB second-root floor and scratch2's own drain stay."""
import importlib.machinery
import importlib.util
import pathlib
import sys
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
loader = importlib.machinery.SourceFileLoader("ot_run_drain_dir", str(HERE / "ot-run"))
spec = importlib.util.spec_from_loader("ot_run_drain_dir", loader)
m = importlib.util.module_from_spec(spec)
loader.exec_module(m)
import host_drain as HD  # noqa: E402

S2, S3 = "/srv/opentallas-scratch2", "/srv/opentallas-scratch3"


def out(s2_free, root_free, dir_on_root):
    """probe lines of a host with scratch2 on its own disk and scratch3 on the root fs (second root, 150 GB reserve)"""
    return (f"OT_SCRATCH_FREE {S2} {s2_free} 0\nOT_SCRATCH_FREE {S3} {root_free} 1\nOT_ROOTFS 30 {root_free}\n"
            f"OT_SCRATCH_DEV {S2} d2\nOT_SCRATCH_DEV {S3} d1\nOT_DIR_DEV {'d1' if dir_on_root else 'd2'}\nOT_DIR_ONROOT {1 if dir_on_root else 0}\n")


def probe_for(table):
    """fake probe(host, d): d -> (probe text, dir_real, exists)"""
    def probe(host, d):
        key = d if d else None
        if key not in table:
            return host, None
        txt, real = table[key]
        own = 14 if "OT_DIR_DEV d2" in txt else 334 if d else 100
        row = m.scratch_disk({"disk_gb": own}, d, txt + (f"OT_DIR_REAL {real}\n" if real else ""), host)
        return host, row
    return probe


def drain(table, d, host="epyc14"):
    with mock.patch.object(HD, "load_caps", return_value={host: 90}), mock.patch.object(m, "probe", probe_for(table)), mock.patch.object(m, "dir_aware", return_value=True):
        return m.drain_state([host], d)[1]


FULL2 = out(14, 334, False)                 # scratch2 14 GB, root 334 GB free -> scratch3 usable 334 - 150 = 184
ON3 = out(14, 334, True)


class DrainMeasuresTheDirsDisk(unittest.TestCase):
    def test_scratch2_full_and_dir_on_scratch3_with_room_is_admitted(self):
        self.assertEqual(drain({S3 + "/claude/L/job": (ON3, None)}, S3 + "/claude/L/job"), {})

    def test_dir_on_scratch2_is_refused_as_before(self):
        dr = drain({S2 + "/claude/L/job": (FULL2, None)}, S2 + "/claude/L/job")
        self.assertEqual(dr, {"epyc14": (14, 90)})

    def test_scratch3_under_its_reserve_is_refused(self):
        low = out(14, 160, True)                                     # 160 - 150 = 10 usable
        self.assertEqual(drain({S3 + "/claude/L/job": (low, None)}, S3 + "/claude/L/job"), {"epyc14": (10, 90)})

    def test_symlink_from_scratch2_to_scratch3_is_judged_by_the_real_path(self):
        d = S2 + "/claude/L/link"
        self.assertEqual(drain({d: (ON3, S3 + "/claude/L/real")}, d), {})                  # the link points to scratch3 (root fs, authorized): 184 GB
        self.assertEqual(drain({d: (out(14, 160, True), S3 + "/claude/L/real")}, d), {"epyc14": (10, 90)})

    def test_root_filesystem_dir_outside_scratch3_is_refused(self):
        d = "/home/ubuntu/work"
        dr = drain({d: (ON3, d)}, d)
        self.assertEqual(dr, {"epyc14": (0, 90)})

    def test_no_dir_uses_the_best_permitted_root(self):
        self.assertEqual(drain({None: (FULL2, None)}, None), {})                           # scratch2 14, scratch3 184: the best root has room
        self.assertEqual(drain({None: (out(14, 160, False), None)}, None), {"epyc14": (14, 90)})   # no root has room
        self.assertEqual(drain({None: (out(200, 160, False), None)}, None), {})            # scratch2 itself has room

    def test_a_new_dir_with_no_existing_ancestor_is_refused_not_judged_by_the_best_root(self):
        self.assertEqual(drain({None: (FULL2, None)}, S3 + "/claude/L/new"), {"epyc14": (0, 90)})      # COORD 12-23: was "falls back to the best root"


class WiredToTheJobsDir(unittest.TestCase):
    def test_drain_hosts_and_its_fallback_pass_the_jobs_dir_to_the_probe(self):
        seen = []

        def fake(hosts, d=None):
            seen.append((tuple(hosts), d))
            return HD, ({h: (14, 90) for h in hosts} if len(seen) == 1 else {})
        with mock.patch.object(m, "drain_state", fake), mock.patch.object(m, "dir_has_data", return_value=False):
            got = m.drain_hosts(["epyc14"], S3 + "/claude/L/job", None, fallback=lambda: ["intel3"])
        self.assertEqual(got, ["intel3"])
        self.assertEqual(seen, [(("epyc14",), S3 + "/claude/L/job"), (("intel3",), S3 + "/claude/L/job")])



class DrainFreeFigure(unittest.TestCase):
    """PR-REVIEW-4: the dir's own disk (scratch_disk_gb) and the best-root figure (disk_gb) differ in the real code; the fake probe made them equal"""
    def test_dir_uses_its_own_disk_and_no_dir_uses_the_best_root(self):
        row = {"scratch_disk_gb": 14, "disk_gb": 184}
        self.assertEqual(m.drain_free(row, S2 + "/claude/x"), 14)
        self.assertEqual(m.drain_free(row, None), 184)

    def test_a_disk_refusal_is_zero_not_unknown(self):
        self.assertEqual(m.drain_free({"disk_refusal": "root fs", "scratch_disk_gb": 300, "disk_gb": 300}, "/home/x"), 0)
        self.assertIsNone(m.drain_free({"error": "ssh"}, "/x"))


if __name__ == "__main__":
    unittest.main()


class NewDirOnScratch3(unittest.TestCase):
    """FLEET-FIX 12-23: a NEW --dir (it does not exist yet) under scratch3 was judged by the best permitted root = scratch2; now by its nearest existing ancestor"""
    def test_new_dir_on_scratch3_is_judged_by_scratch3_via_its_existing_parent(self):
        t = {S3 + "/claude/L": (ON3, None)}                                  # only the parent exists
        self.assertEqual(drain(t, S3 + "/claude/L/newjob"), {})
        self.assertEqual(drain(t, S3 + "/claude/L/a/b/newjob"), {})          # two levels missing

    def test_new_dir_on_scratch2_with_scratch2_full_is_still_refused(self):
        t = {S2 + "/claude/L": (FULL2, None)}
        self.assertEqual(drain(t, S2 + "/claude/L/newjob"), {"epyc14": (14, 90)})

    def test_no_existing_ancestor_is_zero_free_so_the_host_drains(self):
        self.assertEqual(drain({None: (FULL2, None)}, S3 + "/claude/L/newjob"), {"epyc14": (0, 90)})         # no ancestor up to /srv: refused

    def test_an_ancestor_probe_that_errors_is_not_taken_as_the_dirs_disk(self):
        calls = []

        def probe(host, d):
            calls.append(d)
            if d == S3 + "/claude/L":
                return host, {"error": "ssh failed", "scratch_disk_gb": 999}        # a failed probe row must never admit
            if d is None:
                return host, {"disk_gb": 14, "scratch_disk_gb": 14}
            return host, None
        with mock.patch.object(HD, "load_caps", return_value={"epyc14": 90}), mock.patch.object(m, "probe", probe), mock.patch.object(m, "dir_aware", return_value=True):
            dr = m.drain_state(["epyc14"], S3 + "/claude/L/new")[1]
        self.assertEqual(dr, {})                                                      # a probe ERROR is unknown (not draining), never the 999 of the errored row and never 0

    def test_the_walk_stops_at_srv_and_never_probes_it(self):
        seen = []

        def probe(host, d):
            seen.append(d)
            return host, ({"disk_gb": 14, "scratch_disk_gb": 14} if d is None else None)
        with mock.patch.object(HD, "load_caps", return_value={"epyc14": 90}), mock.patch.object(m, "probe", probe), mock.patch.object(m, "dir_aware", return_value=True):
            m.drain_state(["epyc14"], "/srv/opentallas-scratch3/claude/L/new")
        self.assertNotIn("/srv", seen)
        self.assertNotIn("/", seen)
