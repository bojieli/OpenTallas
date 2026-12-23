"""tapremap: tap index remap after growth; y rows follow the anchored edge, x-only growth is unchanged."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tapremap as T


def legacy_x_only(nx0, ny, nx1, nadd):
    """The pre-change algorithm, verbatim, for ny0==ny1."""
    idx = {}
    for j in range(ny):
        prev = -1
        for i in range(nx0):
            c = 0 if i == 0 else ((i + 0.5) / nx0) * nx1 - 0.5
            i1 = max(prev + 1, min(nx1 - (nx0 - i), int(round(c))))
            prev = i1
            idx[j * nx0 + i] = j * nx1 + i1
    for m in range(nadd + 20):
        idx[nx0 * ny + m] = nx1 * ny + m
    return idx


class XOnly(unittest.TestCase):
    def test_identical_to_legacy(self):
        for nx0, ny, nx1, nadd in [(3, 8, 3, 0), (3, 8, 5, 2), (1, 1, 4, 0), (4, 2, 9, 3), (2, 5, 2, 1)]:
            H = ny * 400.0
            for a in ("low", "high"):
                self.assertEqual(T.build_idx(nx0, ny, nx1, ny, H, H, nadd, a), legacy_x_only(nx0, ny, nx1, nadd))


class YRows(unittest.TestCase):
    def test_y_doubling_low_anchor(self):             # svc_pvso_entry__t1: ny 8 -> 15, anchor-y low
        W0, H0, H1 = 1123.2, 2877.12, 5754.24
        nx, ny0 = T.grid(W0, H0, 400.0)
        _, ny1 = T.grid(W0, H1, 400.0)
        self.assertEqual((ny0, ny1), (8, 15))
        rows = T.row_map(ny0, ny1, H0, H1, "low")
        self.assertEqual(rows[0], 0)
        self.assertTrue(all(b > a for a, b in zip(rows, rows[1:])))      # monotone, injective
        self.assertLess(rows[-1], ny1)
        for j, r1 in enumerate(rows):                                    # kept the distance to the anchored edge (within a pitch)
            self.assertLessEqual(abs((j + .5) * H0 / ny0 - (r1 + .5) * H1 / ny1), H1 / ny1)

    def test_high_anchor_mirrors_low(self):
        lo = T.row_map(8, 15, 2877.12, 5754.24, "low")
        hi = T.row_map(8, 15, 2877.12, 5754.24, "high")
        self.assertEqual(hi, [15 - 1 - r for r in reversed(lo)])
        self.assertEqual(hi[-1], 14)

    def test_index_map_is_injective_and_in_range_with_new_rows_unmapped(self):
        nx0, ny0, nx1, ny1 = 3, 8, 3, 15
        idx = T.build_idx(nx0, ny0, nx1, ny1, 2877.12, 5754.24, 2)
        old = [idx[k] for k in range(nx0 * ny0)]
        self.assertEqual(len(set(old)), len(old)); self.assertLess(max(old), nx1 * ny1)
        self.assertEqual(idx[nx0 * ny0], nx1 * ny1)                      # added taps move behind the new grid
        self.assertEqual(len(set(range(nx1 * ny1)) - set(old)), nx1 * ny1 - nx0 * ny0)

    def test_high_anchor_index_map_keeps_old_rows_at_the_top(self):
        idx = T.build_idx(3, 8, 3, 15, 2877.12, 5754.24, 0, "high")
        self.assertEqual(sorted({idx[k] // 3 for k in range(24)}), list(range(7, 15)))   # old rows occupy the top 8 of 15
        self.assertEqual(idx[0] // 3, 7); self.assertEqual(idx[23] // 3, 14)

    def test_explicit_table_types_are_detected(self):
        self.assertFalse(T.is_explicit({"tap_pitch_um": 400.0}))
        self.assertFalse(T.is_explicit({"tap_mode": "grid+explicit", "taps": [{"name": "clk"}, {"name": "clk_t4"}]}))   # svc_pvso_entry__t1
        self.assertTrue(T.is_explicit({"tap_mode": "explicit"}))
        self.assertTrue(T.is_explicit({"child_root_taps": []}))

    def test_main_refuses_explicit_type_and_writes_nothing(self):
        import json, tempfile
        d = tempfile.mkdtemp(); inp, out = os.path.join(d, "in.json"), os.path.join(d, "out.json")
        plan = {"partition_types": {"X": {"outline_um": [1000.0, 1000.0], "clock": {"tap_mode": "explicit", "taps": [{"name": "clk"}, {"name": "clk_t1"}]}}}}
        json.dump(plan, open(inp, "w"))
        with self.assertRaises(SystemExit) as cm: T.main([inp, out, "X", inp])
        self.assertIn("explicit-table", str(cm.exception)); self.assertFalse(os.path.exists(out))

    def test_main_runs_on_grid_type_y_growth(self):
        import json, tempfile
        d = tempfile.mkdtemp(); base, new, out = (os.path.join(d, n) for n in ("b.json", "n.json", "o.json"))
        mk = lambda H: {"partition_types": {"G": {"outline_um": [800.0, H], "clock": {"tap_pitch_um": 400.0, "x": ["clk_t3", "rst_n_t1"]}}}}
        json.dump(mk(800.0), open(base, "w")); json.dump(mk(1600.0), open(new, "w"))
        T.main([new, out, "G", base, "--anchor-y=high"])     # 2x2 -> 2x4, old rows move to the top
        x = json.load(open(out))["partition_types"]["G"]["clock"]["x"]
        self.assertEqual(x, ["clk_t7", "rst_n_t5"])

    def test_shrink_rejected(self):
        with self.assertRaises(AssertionError): T.row_map(8, 4, 3200.0, 1600.0)

    def test_remap_rewrites_refs(self):
        idx = T.build_idx(3, 8, 3, 15, 2877.12, 5754.24, 0)
        node = {"a": "clk_t3", "b": ["rst_n_t5", "clk"], "landing_contract": {"tap": 6}, "note": "clk_t3"}
        cnt = [0]
        r = T.remap(node, idx, cnt)
        self.assertEqual(r["a"], "clk_t%d" % idx[3]); self.assertEqual(r["b"][0], "rst_n_t%d" % idx[5])
        self.assertEqual(r["landing_contract"]["tap"], idx[6]); self.assertEqual(r["note"], "clk_t3")


if __name__ == "__main__":
    unittest.main()
