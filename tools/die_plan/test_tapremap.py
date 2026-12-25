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
        idx = T.build_idx(nx0, ny0, nx1, ny1, 2877.12, 5754.24, 2, "low")
        old = [idx[k] for k in range(nx0 * ny0)]
        self.assertEqual(len(set(old)), len(old)); self.assertLess(max(old), nx1 * ny1)
        self.assertEqual(idx[nx0 * ny0], nx1 * ny1)                      # added taps move behind the new grid
        self.assertEqual(len(set(range(nx1 * ny1)) - set(old)), nx1 * ny1 - nx0 * ny0)

    def test_high_anchor_index_map_keeps_old_rows_at_the_top(self):
        idx = T.build_idx(3, 8, 3, 15, 2877.12, 5754.24, 0, "high")
        self.assertEqual(sorted({idx[k] // 3 for k in range(24)}), list(range(7, 15)))   # old rows occupy the top 8 of 15
        self.assertEqual(idx[0] // 3, 7); self.assertEqual(idx[23] // 3, 14)

    def test_mode_allow_list(self):
        for ok in ("grid", "grid+sinks", "sinks", "grid+explicit"):
            T.check_mode({"tap_mode": ok}, "X")
        T.check_mode({}, "X")                                            # taps.py reads a missing tap_mode as "sinks"
        for bad in ("explicit", "density", "none", "grid+density"):
            with self.assertRaises(T.TapRemapError): T.check_mode({"tap_mode": bad}, "X")
        with self.assertRaises(T.TapRemapError): T.check_mode({"tap_mode": "grid", "child_root_taps": []}, "X")

    def _plans(self, new_mode, base_mode, H0=800.0, H1=1600.0, W1=800.0):
        import json, tempfile
        d = tempfile.mkdtemp(); p = lambda n: os.path.join(d, n)
        mk = lambda mode, H, W: {"partition_types": {"G": {"outline_um": [W, H], "clock": {"tap_mode": mode, "tap_pitch_um": 400.0, "x": ["clk_t3"]}}}}
        json.dump(mk(base_mode, H0, 800.0), open(p("b.json"), "w")); json.dump(mk(new_mode, H1, W1), open(p("n.json"), "w"))
        return p("n.json"), p("o.json"), p("b.json")

    def _main(self, new_mode, base_mode, *extra, **kw):
        n, o, b = self._plans(new_mode, base_mode, **kw)
        try:
            T.main([n, o, "G", b, *extra]); return o
        except T.TapRemapError:
            self.assertFalse(os.path.exists(o)); raise

    def test_density_type_is_refused_even_with_y_growth(self):
        with self.assertRaises(T.TapRemapError): self._main("density", "density", "--anchor-y=low")

    def test_base_in_a_refused_mode_is_refused_too(self):
        with self.assertRaises(T.TapRemapError): self._main("grid", "explicit", "--anchor-y=low")     # new type looks like grid, base was explicit
        self._main("grid", "grid", "--anchor-y=low")

    def test_changed_rows_need_an_anchor_but_x_only_does_not(self):
        with self.assertRaises(T.TapRemapError): self._main("grid", "grid")                          # ny 2 -> 4, no anchor given
        with self.assertRaises(T.TapRemapError): self._main("grid", "grid", "--anchor-y=middle")
        self._main("grid", "grid", H1=800.0, W1=1600.0)                                              # x-only: no anchor needed

    def test_refusals_are_errors_with_an_exit_code_even_under_python_O(self):
        import subprocess
        n, o, b = self._plans("density", "density")
        r = subprocess.run([sys.executable, "-O", "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "tapremap.py"), n, o, "G", b],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0); self.assertIn("tapremap:", r.stderr); self.assertFalse(os.path.exists(o))

    def test_row_distance_uses_the_old_pitch(self):                    # H0/ny0 = 400, H1/ny1 = 334: old rows 3 and 4 land one row further than identity
        self.assertEqual(T.row_map(5, 6, 2000.0, 2005.0, "low"), [0, 1, 2, 4, 5])
        hi = T.row_map(5, 6, 2000.0, 2005.0, "high")
        self.assertEqual(hi, [5 - r for r in reversed(T.row_map(5, 6, 2000.0, 2005.0, "low"))])

    def test_column_shrink_is_an_error(self):
        with self.assertRaises(T.TapRemapError): T.build_idx(4, 2, 3, 2, 800.0, 800.0, 0)

    def test_main_runs_on_grid_type_y_growth(self):
        import json, tempfile
        d = tempfile.mkdtemp(); base, new, out = (os.path.join(d, n) for n in ("b.json", "n.json", "o.json"))
        mk = lambda H: {"partition_types": {"G": {"outline_um": [800.0, H], "clock": {"tap_pitch_um": 400.0, "x": ["clk_t3", "rst_n_t1"]}}}}
        json.dump(mk(800.0), open(base, "w")); json.dump(mk(1600.0), open(new, "w"))
        T.main([new, out, "G", base, "--anchor-y=high"])     # 2x2 -> 2x4, old rows move to the top
        x = json.load(open(out))["partition_types"]["G"]["clock"]["x"]
        self.assertEqual(x, ["clk_t7", "rst_n_t5"])

    def test_main_passes_anchor_x_widths_and_mode_to_the_x_map(self):
        import json, tempfile
        d = tempfile.mkdtemp(); base, new = os.path.join(d, "b.json"), os.path.join(d, "n.json")
        mk = lambda W: {"partition_types": {"G": {"outline_um": [W, 400.0], "clock": {"tap_pitch_um": 400.0, "x": ["clk", "clk_t1"]}}}}
        json.dump(mk(800.0), open(base, "w")); json.dump(mk(1500.0), open(new, "w"))       # 2 -> 4 columns, old pitch 400, new 375
        def run(*opts):
            out = os.path.join(d, "o%d.json" % len(os.listdir(d))); T.main([new, out, "G", base, *opts])
            return json.load(open(out))["partition_types"]["G"]["clock"]["x"]
        self.assertEqual(run("--x-mode=distance", "--anchor-x=high"), ["clk_t2", "clk_t3"])      # col_map(2, 4, 800, 1500, high) = [2, 3]; swapped widths give [0, 2]
        self.assertEqual(run("--x-mode=distance", "--anchor-x=low"), ["clk", "clk_t1"])
        self.assertEqual(run(), ["clk", "clk_t2"])                                                 # default: the legacy proportional map

    def test_x_distance_mode_keeps_old_columns_at_the_anchored_edge(self):
        lo = T.col_map(4, 8, 1600.0, 3200.0, "low"); hi = T.col_map(4, 8, 1600.0, 3200.0, "high")
        self.assertEqual(lo, [0, 1, 2, 3]); self.assertEqual(hi, [4, 5, 6, 7])
        idx = T.build_idx(4, 2, 8, 2, 800.0, 800.0, 0, None, "distance", 1600.0, 3200.0, "low")
        self.assertEqual([idx[k] for k in range(8)], [0, 1, 2, 3, 8, 9, 10, 11])      # row 1 starts at 8 in the 8-wide grid

    def test_x_default_is_the_legacy_proportional_map(self):
        self.assertEqual(T.build_idx(4, 2, 8, 2, 800.0, 800.0, 3), legacy_x_only(4, 2, 8, 3))
        self.assertEqual(T.build_idx(4, 2, 8, 2, 800.0, 800.0, 3, None, "proportional"), legacy_x_only(4, 2, 8, 3))
        self.assertNotEqual(T.build_idx(4, 2, 8, 2, 800.0, 800.0, 3, None, "distance", 1600.0, 3200.0, "low"), legacy_x_only(4, 2, 8, 3))

    def test_x_distance_needs_an_anchor_and_a_known_mode(self):
        with self.assertRaises(T.TapRemapError): T.build_idx(4, 2, 8, 2, 800.0, 800.0, 0, None, "distance", 1600.0, 3200.0, None)
        with self.assertRaises(T.TapRemapError): T.build_idx(4, 2, 8, 2, 800.0, 800.0, 0, None, "nearest")
        self.assertEqual(T.build_idx(4, 2, 4, 2, 800.0, 800.0, 0, None, "distance", 1600.0, 1600.0, None)[3], 3)     # unchanged columns need no anchor

    def test_shrink_rejected(self):
        with self.assertRaises(T.TapRemapError): T.row_map(8, 4, 3200.0, 1600.0, "low")

    def test_remap_rewrites_refs(self):
        idx = T.build_idx(3, 8, 3, 15, 2877.12, 5754.24, 0, "low")
        node = {"a": "clk_t3", "b": ["rst_n_t5", "clk"], "landing_contract": {"tap": 6}, "note": "clk_t3"}
        cnt = [0]
        r = T.remap(node, idx, cnt)
        self.assertEqual(r["a"], "clk_t%d" % idx[3]); self.assertEqual(r["b"][0], "rst_n_t%d" % idx[5])
        self.assertEqual(r["landing_contract"]["tap"], idx[6]); self.assertEqual(r["note"], "clk_t3")


if __name__ == "__main__":
    unittest.main()
