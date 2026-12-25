"""SPILL-FRESH (FLEET-UTIL 12-06): a spill copies current files, and a script the command names must exist on the target (ECTLK q2 died exit 127 on epyc8)."""
import importlib.machinery, importlib.util, pathlib, unittest

P = str(pathlib.Path(__file__).with_name("ot-run"))
loader = importlib.machinery.SourceFileLoader("ot_run_sf", P)
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_sf", loader))
loader.exec_module(m)
R = ["/srv/opentallas-scratch2/claude/ECTLK-REHARDEN"]


class T(unittest.TestCase):
    def test_pick_fresher(self):
        self.assertEqual(m.pick_fresher({"epyc7": 100.0, "epyc10": 5000.0, "epyc8": None}, "epyc7"), "epyc10")
        self.assertEqual(m.pick_fresher({"epyc7": 100.0, "epyc10": 101.0}, "epyc7"), "")          # within slack
        self.assertEqual(m.pick_fresher({"epyc7": None, "epyc10": 5000.0}, "epyc7"), "")           # src unknown: keep the caller's choice
        self.assertEqual(m.pick_fresher({"epyc7": 9000.0, "epyc10": 5000.0}, "epyc7"), "")         # src already newest

    def test_missing_refs(self):
        cmd = ["bash", R[0] + "/run_core_s1.sh", R[0] + "/k19/q2/qkd_ectlk_q2__243.648x172.8", "--out", "/srv/other/claude/x/y.py"]
        have = {R[0] + "/k19/q2/qkd_ectlk_q2__243.648x172.8"}
        miss = m.missing_refs(cmd, R, lambda q: q in have)
        self.assertEqual(miss, [R[0] + "/run_core_s1.sh"])          # the script is missing; outside-root paths and extension-less dirs are not judged
        self.assertEqual(m.missing_refs(cmd, R, lambda q: True), [])


if __name__ == "__main__":
    unittest.main()
