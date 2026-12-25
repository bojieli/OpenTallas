import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import n59_land_from_bind as M


class T(unittest.TestCase):
    ages = {"native59": {"dr_from_native_core": {"E5": {"rp_in": 501}}, "last_ctl_to_vm_relay_d": 25}}

    def test_r002g3(self):
        self.assertEqual(M.land_edges(self.ages), 532)

    def test_mismatch_exit(self):
        import json, tempfile
        p = tempfile.mktemp(suffix=".json"); json.dump(self.ages, open(p, "w"))
        self.assertEqual(M.main([p, "--expect", "532"]), 0)
        self.assertEqual(M.main([p, "--expect", "8"]), 1)


if __name__ == "__main__":
    unittest.main()
