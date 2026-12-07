"""Plan abstract M7 PG pins = what pdngen builds in the partition kit (HEAD-HOSTE-VIEW 12-06: nets were swapped and the
straps ran to the outline, over the interior landing pins).  Reference values measured on a floorplan + pdngen run of the
hd_host_e kit (656.64 x 570.24, CORE_AREA 4.32 4.32 652.32 565.92, OT_PG_DIE_PHASE=1)."""
import unittest

import die_trial


class PgAbstractStripes(unittest.TestCase):
    def setUp(self):
        self.g = die_trial.kit_pg_m7({"outline_um": [656.64, 570.24]})

    def test_ground_is_the_lower_stripe(self):
        self.assertIn((289.104, 4.311, 289.392, 565.929), self.g["VSS"])
        self.assertIn((289.488, 4.311, 289.776, 565.929), self.g["VDD"])

    def test_columns_match_pdngen(self):
        self.assertEqual((len(self.g["VSS"]), len(self.g["VDD"])), (75, 74))

    def test_interior_landing_pin_is_clear_of_every_supply(self):
        px0, py0, px1, py1 = 289.703, 2.440, 289.783, 2.872
        for rects in self.g.values():
            for x0, y0, x1, y1 in rects:
                dx, dy = max(x0 - px1, px0 - x1, 0), max(y0 - py1, py0 - y1, 0)
                self.assertGreaterEqual((dx * dx + dy * dy) ** 0.5, 0.032)


if __name__ == "__main__":
    unittest.main()
