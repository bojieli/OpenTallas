"""S81-SVC-PLANROWS 12-11: grow_bands_to_need (clock_landing_plan) adds legal rects to the NAMED ring band of the named
type until its area is headroom x the measured placement need (svc_lo rs t7 hbmrd_i0: need 9,309 um2, band 2,476 um2);
existing rects, other bands and other types stay byte-identical; a band already big enough is unchanged."""
import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_landing_plan as CP  # noqa: E402

HERE = Path(__file__).resolve().parent
BUS = dict(name="rd_i0", face="S", window_um=[300.0, 500.0], width=1120)
OLD = [[149.04, 22.68, 233.04, 30.24], [403.92, 30.24, 410.4, 66.852]]


def _area(r):
    return (r[2] - r[0]) * (r[3] - r[1])


def _plan():
    def ty():
        bands = dict(rd_i0=dict(rect_um=list(OLD[0]), rects_um=copy.deepcopy(OLD), width=1120, instance="u_cland_rd_i0",
                                area_reserve_um2=5155.488, ring_place="ff"),
                     other=dict(rect_um=[600.0, 40.0, 640.0, 60.0], width=64, instance="u_cland_other"),
                     monitor_0=dict(rect_um=[17.28, 200.0, 25.92, 208.64], width=2))
        return dict(outline_um=[900.0, 500.0], hard_cores=[], buses=[copy.deepcopy(BUS)],
                    clock=dict(landing_contract=dict(pins=[], bands=bands)))
    return dict(partition_types=dict(a=ty(), b=ty()))


def _bands(p, tn="a"):
    return p["partition_types"][tn]["clock"]["landing_contract"]["bands"]


def _overlap(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


class BandGrow(unittest.TestCase):
    def test_grows_to_headroom_times_need_and_keeps_old_rects(self):
        p = _plan()
        have = sum(_area(r) for r in OLD)
        need = 9309.0
        self.assertLess(have, need)
        new, rep = CP.grow_bands_to_need(p, {"a": {"rd_i0": need}})
        b = _bands(new)["rd_i0"]
        rs = b["rects_um"]
        self.assertGreaterEqual(sum(_area(r) for r in rs) + 1e-6, need * 1.25)
        for r in OLD:
            self.assertIn(r, rs)
        self.assertEqual(b["rect_um"], rs[0])
        self.assertEqual((b["grown_from_um2"], b["grow_need_um2"]), (round(have, 1), need))
        self.assertLessEqual(b["max_pin_to_band_hop_um"], 405)
        self.assertEqual([r["bus"] for r in rep], ["rd_i0"])
        self.assertEqual(CP.BAND_RESERVE, "padded")

    def test_new_rects_are_legal_and_disjoint(self):
        new, _ = CP.grow_bands_to_need(_plan(), {"a": {"rd_i0": 9309.0}})
        bands = _bands(new)
        rs = bands["rd_i0"]["rects_um"]
        for k, a in enumerate(rs):
            for c in rs[k + 1:]:
                self.assertFalse(_overlap(a, c), (a, c))
            for o in (bands["other"]["rect_um"], bands["monitor_0"]["rect_um"]):
                self.assertFalse(_overlap(a, o), (a, o))
            self.assertTrue(a[0] >= 17.28 - 1e-6 and a[1] >= 17.28 - 1e-6 and a[2] <= 900 - 17.28 + 1e-6)

    def test_other_bands_and_types_byte_identical(self):
        p = _plan()
        new, _ = CP.grow_bands_to_need(p, {"a": {"rd_i0": 9309.0}})
        self.assertEqual(_bands(new)["other"], _bands(p)["other"])
        self.assertEqual(_bands(new)["monitor_0"], _bands(p)["monitor_0"])
        self.assertEqual(new["partition_types"]["b"], p["partition_types"]["b"])
        self.assertEqual(p, _plan())                            # input not mutated

    def test_sufficient_band_unchanged(self):
        p = _plan()
        new, rep = CP.grow_bands_to_need(p, {"a": {"rd_i0": 100.0}})
        self.assertEqual(new, p)
        self.assertTrue(rep[0]["unchanged"])

    def test_unfillable_need_raises(self):
        stages = CP.MULTI_RECT_STAGES
        CP.MULTI_RECT_STAGES = (dict(g=1.08, min_w=4, min_h=2, max_rects=4),)    # coarse stage only: the fine grid is slow
        try:
            with self.assertRaises(ValueError):
                CP.grow_bands_to_need(_plan(), {"a": {"rd_i0": 5e6}})
        finally:
            CP.MULTI_RECT_STAGES = stages

    def test_cli(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            pf, of = Path(d) / "p.json", Path(d) / "o.json"
            pf.write_text(json.dumps(_plan()))
            r = subprocess.run([sys.executable, str(HERE / "clock_landing_plan.py"), "grow-bands", str(pf), "--need",
                                "a:rd_i0:9309", "--out", str(of)], capture_output=True, text=True, cwd=HERE)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("OT_BAND_GROW", r.stdout)
            self.assertGreaterEqual(sum(_area(x) for x in _bands(json.loads(of.read_text()))["rd_i0"]["rects_um"]), 9309 * 1.25 - 1e-3)


if __name__ == "__main__":
    unittest.main()
