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
    NAMES = ["a", "b", "c"]

    def m(self, **kw):
        b = G.measure(TAPS, SINKS, 10, 50.0); b.update(kw); return b

    def test_equal_is_clean(self):
        b = self.m(); self.assertEqual(G.verdict(b, b, self.NAMES, self.NAMES), ([], []))

    def test_beyond_rise_over_one_percent_stops_below_it_warns(self):
        b = self.m(total_n=1000, beyond=0, maxd=10.0)
        stops, warns = G.verdict(b, dict(b, beyond=11), self.NAMES, self.NAMES); self.assertTrue(stops)
        stops, warns = G.verdict(b, dict(b, beyond=10), self.NAMES, self.NAMES); self.assertEqual(stops, []); self.assertTrue(warns)   # exactly 1% is not over it

    def test_max_distance_over_one_and_a_half_times_the_base_only_warns(self):             # COORD 12-23 second decision
        b = self.m(total_n=1000, maxd=10.0)
        stops, warns = G.verdict(b, dict(b, maxd=15.5), self.NAMES, self.NAMES); self.assertEqual(stops, []); self.assertTrue(any("max sink-to-tap" in w for w in warns))
        self.assertEqual(G.verdict(b, dict(b, maxd=14.9), self.NAMES, self.NAMES), ([], []))

    def test_over_cap_excess_stops_only_over_one_percent_count_rise_warns(self):
        b = self.m(total_n=1000, over_cap=0)
        self.assertTrue(G.verdict(b, dict(b, over_cap=11), self.NAMES, self.NAMES)[0])
        stops, warns = G.verdict(b, dict(b, over_cap=1), self.NAMES, self.NAMES); self.assertEqual(stops, []); self.assertTrue(warns)

    def test_empty_taps_are_advisory_and_appended_ones_do_not_count(self):
        b = self.m()
        stops, warns = G.verdict(b, dict(b, loads=[0.0, 1.0, 2.0]), self.NAMES, self.NAMES); self.assertEqual(stops, []); self.assertTrue(warns)
        g = dict(b, loads=b["loads"] + [0.0, 0.0])
        self.assertEqual(G.verdict(b, g, self.NAMES, self.NAMES + ["n1", "n2"]), ([], []))


class Far(unittest.TestCase):
    def test_lists_only_sinks_beyond_one_and_a_half_times_the_base_max(self):
        taps = [("a", 0.0, 0.0), ("b", 100.0, 0.0)]
        sinks = [(10.0, 0.0, 1.0), (30.0, 0.0, 2.0), (100.0, 40.0, 1.0), (100.0, 41.0, 1.0)]
        rows = G.far_sinks(taps, sinks, 27.0)                     # limit 40.5
        self.assertEqual([r["index"] for r in rows], [3]); self.assertEqual(rows[0]["nearest"], "b"); self.assertAlmostEqual(rows[0]["dist"], 41.0)

    def test_nothing_without_a_base_maximum_or_taps(self):
        self.assertEqual(G.far_sinks([], [(0.0, 0.0, 1.0)], 10.0), []); self.assertEqual(G.far_sinks([("a", 0.0, 0.0)], [(5.0, 0.0, 1.0)], 0.0), [])


class Majority(unittest.TestCase):
    def test_common_translation_share(self):
        tb = [("t%d" % i, float(i), 0.0) for i in range(10)]
        tg = [(n, x, y + 5.0) for n, x, y in tb]
        self.assertEqual(G.majority_shift(tb, tg), ((0.0, 5.0), 1.0))
        tg2 = [(n, x, y + (5.0 if i < 3 else 0.0)) for i, (n, x, y) in enumerate(tb)]
        d, share = G.majority_shift(tb, tg2); self.assertEqual(d, (0.0, 5.0)); self.assertAlmostEqual(share, 0.3)
        self.assertEqual(G.majority_shift(tb, tb), ((0.0, 0.0), 0.0))

    def test_new_and_missing_names_are_ignored(self):
        tb = [("a", 0.0, 0.0), ("b", 1.0, 0.0)]; tg = [("a", 0.0, 7.0), ("n", 5.0, 5.0)]
        self.assertEqual(G.majority_shift(tb, tg), ((0.0, 7.0), 1.0))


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
