"""tests for seam_repack.py on a tiny synthetic seam (KV-AREA-HUB 12-10)"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seam_repack as R  # noqa: E402


def mk(wins):
    """two abutting partitions A (type T) | B (type Te), 1000 um high, one E-face seam; wins = [(id, a, b, bits)]"""
    ports = [dict(id=i, face="E", layers=["M4", "M6"], width=w, window_um=[a, b], src=dict(part="A", bus="o_" + i + "_p"), dst=dict(part="B", bus="i_" + i + "_p"))
             for i, a, b, w in wins]
    st = {"T": dict(outline_um=[500, 1000], internal_stations=[dict(conn="bus:o_p1_p", from_um=[0, 100], to_um=[10, 10], regs_um=[[200, 100]])]),
          "Te": dict(outline_um=[500, 1000], internal_stations=[])}
    return dict(partition_types=st, partitions=[dict(name="A", type="T", origin_um=[0, 0], orient="R0"), dict(name="B", type="Te", origin_um=[500, 0], orient="R0")],
                ports=ports, lanes=[])


def dens(p):
    return p["width"] / (p["window_um"][1] - p["window_um"][0])


class T(unittest.TestCase):
    def setUp(self):
        self.raw = mk([("p0", 100.0, 110.0, 100), ("p1", 120.0, 130.0, 120), ("p2", 135.0, 145.0, 100), ("p3", 400.0, 410.0, 10)])

    def test_target_met_order_gap_grid(self):
        new, rep = R.repack(self.raw, "T", runs=[(50.0, 300.0)], target=6.0)
        ps = sorted((p for p in new["ports"] if p["id"] != "p3"), key=lambda p: p["window_um"][0])
        self.assertEqual([p["id"] for p in ps], ["p0", "p1", "p2"])                     # order kept
        for p in ps:
            self.assertLessEqual(dens(p), 6.0 + 1e-6)                                  # pins/um target
        for a, b in zip(ps, ps[1:]):
            self.assertGreaterEqual(b["window_um"][0] - a["window_um"][1], 2.16 - 1e-6)   # abutment gap
        for p in ps:
            self.assertAlmostEqual((p["window_um"][0] / 0.192) % 1.0 + 1e-9, 1e-9, places=6) if False else None
            k = p["window_um"][0] / 0.192
            self.assertLess(abs(k - round(k)), 1e-3)                                    # pin-track grid
        self.assertEqual(rep["moved"], 3)

    def test_outside_untouched(self):
        new, _ = R.repack(self.raw, "T", runs=[(50.0, 300.0)], target=6.0)
        p3 = [p for p in new["ports"] if p["id"] == "p3"][0]
        self.assertEqual(p3["window_um"], [400.0, 410.0])

    def test_multipart_and_segmented_excluded(self):
        raw = mk([("p0", 100.0, 110.0, 100), ("p1_0c", 120.0, 122.0, 1)])
        new, rep = R.repack(raw, "T", runs=[(50.0, 300.0)], target=6.0)
        m = {p["id"]: p for p in new["ports"]}
        self.assertEqual(m["p1_0c"]["window_um"], [120.0, 122.0])                       # the multi-part port never moves
        self.assertGreaterEqual(m["p1_0c"]["window_um"][0] - m["p0"]["window_um"][1], 2.16 - 1e-6) if m["p0"]["window_um"][1] <= 120.0 else self.assertGreaterEqual(m["p0"]["window_um"][0] - 122.0, 2.16 - 1e-6)
        raw2 = mk([("p0", 100.0, 110.0, 100)]); raw2["ports"][0]["segments"] = [dict(window_um=[100.0, 110.0])]
        new2, _ = R.repack(raw2, "T", runs=[(50.0, 300.0)], target=6.0)
        self.assertEqual(new2["ports"], raw2["ports"])

    def test_no_fit_reported_nothing_moved(self):
        raw = mk([("p0", 100.0, 110.0, 1000), ("p1", 112.0, 120.0, 1000)])
        new, rep = R.repack(raw, "T", runs=[(95.0, 125.0)], target=6.0)
        self.assertEqual(new["ports"], raw["ports"])
        self.assertIn("does not fit", str(rep))

    def test_endpoint_follows_and_hop_reported(self):
        raw = mk([("p1", 100.0, 110.0, 100)])
        new, rep = R.repack(raw, "T", runs=[(50.0, 400.0)], target=6.0)
        row = new["partition_types"]["T"]["internal_stations"][0]
        self.assertEqual(len(new["partition_types"]["T"]["internal_stations"]), 1)      # rows kept
        w = new["ports"][0]["window_um"]
        old_c, new_c = 105.0, 0.5 * (w[0] + w[1])
        self.assertAlmostEqual(row["from_um"][1], 100 + (new_c - old_c), places=2)
        self.assertGreater(rep["endpoint_shift_um"], 0.0)
        self.assertIsInstance(rep["hop_over_reach"], list)

    def test_input_not_modified(self):
        before = copy.deepcopy(self.raw)
        R.repack(self.raw, "T", runs=[(50.0, 300.0)], target=6.0)
        self.assertEqual(before, self.raw)

    def test_auto_run(self):
        new, rep = R.repack(self.raw, "T", runs=None, target=6.0)
        self.assertGreater(rep["moved"], 0)
        self.assertTrue(all(dens(p) <= 6.0 + 1e-6 for p in new["ports"] if p["id"] in ("p0", "p1", "p2")))

    def test_dense_free_plan_is_a_noop(self):
        raw = mk([("p0", 100.0, 200.0, 100)])
        new, rep = R.repack(raw, "T", runs=[(50.0, 300.0)], target=6.0)
        self.assertEqual(new, raw)
        self.assertEqual(rep["moved"], 0)


if __name__ == "__main__":
    unittest.main()
