"""KV-CLAND-BAND 12-11: repair_offmargin_bands re-places only the ring bands outside the outline margin."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_landing_plan as CP  # noqa: E402
import test_clock_landing_band_resize as R  # noqa: E402


class OffMargin(unittest.TestCase):
    def tearDown(self):
        CP.BAND_RESERVE = "padded"

    def test_offmargin_band_is_replaced_others_identical(self):
        p, side = R._plan()
        bands = p["partition_types"]["a"]["clock"]["landing_contract"]["bands"]
        bands["wide_i"]["rect_um"] = [-4.544, 100.0, 12.736, 143.2]      # the v3e shape: x0 < 0
        self.assertTrue(CP._outside_margin(bands["wide_i"]["rect_um"], [400.0, 300.0]))
        new, rep = CP.repair_offmargin_bands(p, side, ["a"])
        nb = new["partition_types"]["a"]["clock"]["landing_contract"]["bands"]
        self.assertEqual([r["bus"] for r in rep], ["wide_i"])
        self.assertFalse(CP._outside_margin(nb["wide_i"]["rect_um"], [400.0, 300.0]))
        self.assertGreaterEqual(R._area(nb["wide_i"]["rect_um"]) + 1e-6, CP.ring_ff_reserve_um2(63))
        self.assertEqual(nb["wide_i"]["repaired_from_um"], [-4.544, 100.0, 12.736, 143.2])
        for k in ("ft1_i", "monitor_0"):
            self.assertEqual(nb[k], bands[k])
        self.assertEqual(new["partition_types"]["b"], p["partition_types"]["b"])
        self.assertEqual(CP.BAND_RESERVE, "padded")

    def test_starved_only_repairs_starved_not_clean_offmargin(self):
        p, side = R._plan()
        bands = p["partition_types"]["a"]["clock"]["landing_contract"]["bands"]
        big = bands["wide_i"]
        reserve = big["area_reserve_um2"]
        # starved: mostly outside the core; clean: off the 17.28 margin but fully placeable and above need
        bands["wide_i"]["rect_um"] = [-30.0, 100.0, 5.0, 143.2]
        clean = [8.0, 200.0, 8.0 + reserve / 20.0 * 1.05, 220.0]
        bands["ft1_i"] = dict(bands["ft1_i"], rect_um=clean, area_reserve_um2=reserve)
        for tn in ("a", "b"):
            p["partition_types"][tn]["clock"]["landing_contract"]["bands"] = {k: dict(v) for k, v in bands.items()}
        self.assertLess(CP._placeable_um2(bands["wide_i"], [400.0, 300.0]), CP.NEED_RATIO * reserve)
        self.assertGreater(CP._placeable_um2(bands["ft1_i"], [400.0, 300.0]), CP.NEED_RATIO * reserve)
        new, rep = CP.repair_offmargin_bands(p, side, ["a"], starved_only=True)
        nb = new["partition_types"]["a"]["clock"]["landing_contract"]["bands"]
        self.assertEqual([r["bus"] for r in rep], ["wide_i"])
        self.assertEqual(nb["ft1_i"]["rect_um"], clean)
        new2, rep2 = CP.repair_offmargin_bands(p, side, ["a"])
        self.assertEqual(sorted(r["bus"] for r in rep2), ["ft1_i", "wide_i"])
        # a margin factor above 1 also repairs the near-need clean band
        _, rep3 = CP.repair_offmargin_bands(p, side, ["a"], starved_only=True, margin_factor=1.4)
        self.assertEqual(sorted(r["bus"] for r in rep3), ["ft1_i", "wide_i"])

    def test_clean_plan_unchanged(self):
        p, side = R._plan()
        new, rep = CP.repair_offmargin_bands(p, side, ["a"])
        self.assertEqual(rep, [])
        self.assertEqual(new["partition_types"]["a"]["clock"], p["partition_types"]["a"]["clock"])


if __name__ == "__main__":
    unittest.main()
