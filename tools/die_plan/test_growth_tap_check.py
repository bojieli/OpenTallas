"""growth_tap_check: radius / cap / empty verdict and the bins shift (KV pv_v1n: taps moved, bins stayed)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth_tap_check as G

TAPS = [(100.0, 100.0), (300.0, 100.0), (500.0, 100.0)]
SINKS = [(110.0, 100.0, 1.0), (310.0, 110.0, 1.0), (505.0, 95.0, 2.0)]


class Measure(unittest.TestCase):
    def test_clean(self):
        m = G.measure(TAPS, SINKS, 10, 50.0)
        self.assertEqual((m["beyond"], m["over_cap"], m["empty"]), (0, 0, 0)); self.assertEqual(m["loads"], [1.0, 1.0, 2.0])

    def test_taps_moved_but_sinks_not_gives_beyond_and_empty(self):          # the pv_v1n fault, scaled down
        moved = [(x + 760.32, y) for x, y in TAPS]
        m = G.measure(moved, SINKS, 10, 50.0)
        self.assertEqual(m["beyond"], 3); self.assertEqual(m["empty"], 2)

    def test_sinks_shifted_with_the_taps_restores_the_result(self):
        moved = [(x + 760.32, y) for x, y in TAPS]
        sh = [(r[0], r[1], r[2]) for r in G.shift_rows([list(s) for s in SINKS], 760.32, 0.0)]
        m = G.measure(moved, sh, 10, 50.0)
        self.assertEqual((m["beyond"], m["empty"]), (0, 0))

    def test_radius_boundary_is_the_radius(self):
        m = G.measure([(0.0, 0.0)], [(40.0, 0.0, 1.0), (60.0, 0.0, 1.0), (101.0, 0.0, 1.0)], 10, 50.0)
        self.assertEqual(m["beyond"], 2)

    def test_over_cap(self):
        self.assertEqual(G.measure(TAPS, SINKS, 1.5, 50.0)["over_cap"], 1)

    def test_no_taps_everything_beyond(self):
        self.assertEqual(G.measure([], SINKS, 10, 50.0)["beyond"], 3)


class Verdict(unittest.TestCase):
    def test_equal_is_ok_worse_fails_each_number(self):
        b = G.measure(TAPS, SINKS, 10, 50.0)
        self.assertEqual(G.verdict(b, b, ["a", "b", "c"], ["a", "b", "c"]), [])
        w = dict(b, beyond=1); self.assertTrue(G.verdict(b, w, ["a", "b", "c"], ["a", "b", "c"]))
        w = dict(b, over_cap=1); self.assertTrue(G.verdict(b, w, ["a", "b", "c"], ["a", "b", "c"]))
        w = dict(b, loads=[0.0, 1.0, 2.0]); self.assertTrue(G.verdict(b, w, ["a", "b", "c"], ["a", "b", "c"]))

    def test_appended_empty_taps_do_not_count(self):
        b = G.measure(TAPS, SINKS, 10, 50.0)
        g = dict(b, loads=b["loads"] + [0.0, 0.0])
        self.assertEqual(G.verdict(b, g, ["a", "b", "c"], ["a", "b", "c", "n1", "n2"]), [])


class Shift(unittest.TestCase):
    def test_rows_translate_and_keep_counts(self):
        self.assertEqual(G.shift_rows([[1.0, 2.0, 5], [3.0, 4.0]], 10.0, -1.0), [[11.0, 1.0, 5], [13.0, 3.0]])

    def test_bins_file_keeps_other_fields(self):
        d = G.shift_bins_file({"bin_um": 8.64, "bins": [[0.0, 0.0, 3]]}, 2.0, 3.0)
        self.assertEqual(d, {"bin_um": 8.64, "bins": [[2.0, 3.0, 3]]})

    def test_cli_requires_anchors(self):
        self.assertEqual(G.main(["shift-bins", "a", "b", "T", "o"]), 2)


if __name__ == "__main__":
    unittest.main()
