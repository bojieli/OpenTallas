import json
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_grow as L  # noqa: E402
import leaf_grow_legal_step as G  # noqa: E402

PLAN = os.environ.get("OT_LEGAL_STEP_PLAN")  # S81 staged plan (plan_s81_trim_die_courtrows_halo4.json), real-plan test only


class CandidateSteps(unittest.TestCase):
    def test_lattice_and_range(self):
        c = G.candidate_steps(1494.72)
        self.assertEqual(c[0], 138.24)
        self.assertTrue(all(abs(x / 8.64 - round(x / 8.64)) < 1e-9 and 138.24 <= x <= 200 for x in c))
        self.assertIn(164.16, c)

    def test_raster_truncating_widths_skipped(self):
        c = G.candidate_steps(1442.88)          # t36 / t44 / t46 family: +138.24 is raster-illegal
        self.assertNotIn(138.24, c)
        self.assertTrue(all(not L.raster_bad(round(1442.88 + x, 4)) for x in c))
        self.assertEqual(c[0], 146.88)


@unittest.skipUnless(PLAN and Path(PLAN).exists(), "OT_LEGAL_STEP_PLAN not set")
class RealPlan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = json.loads(Path(PLAN).read_text())

    def test_t29_164_16(self):
        r = G.search(self.raw, PLAN, "ot_s81sl_leaf__t29", stop_first=False)
        bad = {x["dx"] for x in r["tried"] if x["error"]}
        self.assertEqual(r["step"], 164.16)
        self.assertTrue({138.24, 155.52} <= bad)

    def test_t36_172_8(self):
        r = G.search(self.raw, PLAN, "ot_s81sl_leaf__t36")
        self.assertEqual(r["step"], 172.8)
        self.assertEqual(r["width"], 1615.68)


if __name__ == "__main__":
    unittest.main()
