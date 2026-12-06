"""FLEET-UTIL 12-06 (OWNER: disk never blocks work): die reservations are worst case; epyc8 refused 40 GB gate jobs with 'reserved 1990 GB against 1713 GB free'."""
import importlib.machinery, importlib.util, pathlib, unittest
from unittest.mock import patch

P = str(pathlib.Path(__file__).with_name("ot-run"))
loader = importlib.machinery.SourceFileLoader("ot_run_overcommit", P)
m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_overcommit", loader))
loader.exec_module(m)


class Overcommit(unittest.TestCase):
    def rows(self, free):
        return {"epyc8": dict(disk_gb=free)}

    def test_epyc8_case_gate_job_admitted_without_charge(self):
        with patch.object(m, "die_disk_reserved", lambda h, dev=None: 1990):
            self.assertEqual(list(m.drop_low_disk(self.rows(1713), True, 40, explicit=True)), ["epyc8"])   # declared --disk 40: static / gate class, no reservation charge

    def test_route_reservations_capped_at_1_5_x_free(self):
        with patch.object(m, "die_disk_reserved", lambda h, dev=None: 1990):
            # implicit die job (need 60): 1990 + 60 = 2050 <= 1.5 x 1713 = 2569 -> admitted (was refused: 1713 - 1990 < 60)
            self.assertEqual(list(m.drop_low_disk(self.rows(1713), True, 60)), ["epyc8"])
        with patch.object(m, "die_disk_reserved", lambda h, dev=None: 2600):
            self.assertEqual(m.drop_low_disk(self.rows(1713), True, 60), {})                             # beyond 1.5 x free: still refused

    def test_static_class_needs_real_free_disk(self):
        with patch.object(m, "die_disk_reserved", lambda h, dev=None: 0):
            self.assertEqual(m.drop_low_disk({"h": dict(disk_gb=10)}, True, 40, explicit=True), {})
            self.assertEqual(m.drop_low_disk({"h": dict(disk_gb=1000)}, True, 200, explicit=True)["h"]["disk_gb"], 1000)   # > 60 GB declared: normal rule


if __name__ == "__main__":
    unittest.main()
