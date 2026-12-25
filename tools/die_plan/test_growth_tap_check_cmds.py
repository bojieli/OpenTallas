"""growth_tap_check.cmd_check / cmd_shift: exit codes, the bins-unchanged rule, UNCHECKED, shift directions. Written by PR-REVIEW-4 (#938 review), ported to unittest."""
import io, json, os, sys, tempfile, types, unittest
from contextlib import redirect_stdout
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth_tap_check as G


def fake(base, grown, bf_base="b.json", bf_grown="b.json"):
    plans = {"B": types.SimpleNamespace(types={"T": {"clock": {"sink_bins_file": bf_base, "tap_radius_um": 200.0, "tap_max_sinks": 10}}}),
             "G": types.SimpleNamespace(types={"T": {"clock": {"sink_bins_file": bf_grown, "tap_radius_um": 200.0, "tap_max_sinks": 10}}})}
    return (mock.patch.object(G, "_load", lambda p: (None, plans[p])),
            mock.patch.object(G, "_taps_and_sinks", lambda P, tn: (base if P is plans["B"] else grown)))


def check(base, grown, **kw):
    a, b = fake(base, grown, **kw); buf = io.StringIO()
    with a, b, redirect_stdout(buf): rc = G.cmd_check(["B", "G", "T"])
    return rc, buf.getvalue()


class Check(unittest.TestCase):
    def test_ok_exit0(self):
        taps = [("clk", 0.0, 0.0), ("clk_t1", 100.0, 0.0)]; sinks = [(10.0, 0.0, 1.0), (90.0, 0.0, 1.0)]
        self.assertEqual(check((taps, sinks, ""), (taps, sinks, ""))[0], 0)

    def test_beyond_radius_exit1(self):
        sinks = [(10.0, 0.0, 1.0)]
        rc, out = check(([("clk", 0.0, 0.0)], sinks, ""), ([("clk", 1000.0, 0.0)], sinks, ""), bf_base="x", bf_grown="y")
        self.assertEqual(rc, 1); self.assertIn("FAIL", out)

    def test_bins_unchanged_while_most_taps_moved_together_stops_even_if_numbers_equal(self):
        sinks = [(10.0, 0.0, 1.0)]
        rc, out = check(([("clk", 0.0, 0.0)], sinks, ""), ([("clk", 5.0, 0.0)], sinks, ""))
        self.assertEqual(rc, 1); self.assertIn("bins did not move", out)

    def test_variant_s_only_a_few_taps_moved_passes_with_a_warning(self):         # COORD: individual taps moving is not the bins fault
        taps = [("t%d" % i, 100.0 * i, 0.0) for i in range(10)]; sinks = [(100.0 * i + 50.0, 0.0, 1.0) for i in range(10)]
        grown = [(n, x, y + (5.0 if i == 0 else 0.0)) for i, (n, x, y) in enumerate(taps)]
        rc, out = check((taps, sinks, ""), (grown, sinks, ""))
        self.assertEqual(rc, 0); self.assertIn("WARN", out)

    def test_moved_bins_with_moved_taps_pass(self):
        sinks = [(10.0, 0.0, 1.0)]
        rc, _ = check(([("clk", 0.0, 0.0)], sinks, ""), ([("clk", 5.0, 0.0)], sinks, ""), bf_grown="moved.json")
        self.assertEqual(rc, 0)

    def test_unchecked_is_a_failure(self):
        rc, out = check((None, None, "tap_mode foo"), (None, None, ""))
        self.assertEqual(rc, 1); self.assertIn("UNCHECKED", out)

    def test_manhattan_not_x_only(self):
        self.assertEqual(G.measure([(0.0, 0.0)], [(0.0, 300.0, 1.0)], 10, 200.0)["beyond"], 1)


class Shift(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); d = self.d
        json.dump({"bin_um": 10.8, "bins": [[1.0, 2.0, 5]]}, open(os.path.join(d, "bins.json"), "w"))
        self.plan = lambda W, H, f: {"partition_types": {"T": {"outline_um": [W, H], "clock": ({"sink_bins_file": f} if f else {})}}}
        for n, p in (("base", self.plan(100, 200, "bins.json")), ("grown", self.plan(130, 270, "bins.json")), ("shr", self.plan(90, 200, "bins.json")), ("nob", self.plan(130, 270, None))):
            json.dump(p, open(os.path.join(d, n + ".json"), "w"))

    def run_(self, grown, ax, ay, out="o.json"):
        d = self.d
        with redirect_stdout(io.StringIO()):
            return G.cmd_shift([os.path.join(d, "base.json"), os.path.join(d, grown), "T", os.path.join(d, out)], {"anchor-x": ax, "anchor-y": ay})

    def test_directions(self):
        for ax, ay, exp in (("high", "high", [31.0, 72.0]), ("low", "low", [1.0, 2.0]), ("high", "low", [31.0, 2.0]), ("low", "high", [1.0, 72.0])):
            out = f"o_{ax}_{ay}.json"; self.assertEqual(self.run_("grown.json", ax, ay, out), 0)
            name = json.load(open(os.path.join(self.d, out)))["partition_types"]["T"]["clock"]["sink_bins_file"]
            row = json.load(open(os.path.join(self.d, name)))["bins"][0]
            self.assertEqual(row[:2], exp, (ax, ay)); self.assertEqual(row[2], 5)

    def test_shrink_and_no_bins_file_are_refused(self):
        self.assertEqual(self.run_("shr.json", "low", "low"), 2); self.assertEqual(self.run_("nob.json", "low", "low"), 2)


if __name__ == "__main__":
    unittest.main()
