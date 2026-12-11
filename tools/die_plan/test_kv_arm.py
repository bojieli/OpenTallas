"""test_kv_arm.py -- kv_arm_fix (split sidecar rows) and kv_arm_taps (tapname map, density legalizer), synthetic data.  python3 -I test_kv_arm.py"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kv_arm_fix as F
import kv_arm_taps as T


class SplitRows(unittest.TestCase):
    def test_rows_copied_under_the_split_name_in_every_place(self):
        raw = {"partition_types": {"kv3_hroot": {}, "kv3_hroot__i1": {}}, "partitions": [{"type": "kv3_hroot"}, {"type": "kv3_hroot__i1"}]}
        side = {"collector": {"types": {"kv3_hroot": {"mask": [1]}}}, "count_aligned": {"start_pins": {"type_pins": {"kv3_hroot": {"p": 1}}}}}
        rep = F.add_split_rows(raw, side)
        self.assertEqual(side["collector"]["types"]["kv3_hroot__i1"], {"mask": [1]})
        self.assertEqual(side["count_aligned"]["start_pins"]["type_pins"]["kv3_hroot__i1"], {"p": 1})
        self.assertEqual(len(rep["split_rows"]["kv3_hroot__i1"]), 2)
        side["collector"]["types"]["kv3_hroot__i1"]["mask"].append(2)         # a copy, not an alias
        self.assertEqual(side["collector"]["types"]["kv3_hroot"]["mask"], [1])

    def test_existing_row_is_kept_and_missing_base_refuses(self):
        raw = {"partition_types": {"a": {}, "a__i1": {}}, "partitions": [{"type": "a__i1"}]}
        side = {"collector": {"types": {"a": {"x": 1}, "a__i1": {"x": 9}}}}
        F.add_split_rows(raw, side)
        self.assertEqual(side["collector"]["types"]["a__i1"], {"x": 9})
        with self.assertRaises(SystemExit):
            F.add_split_rows(raw, {"collector": {"types": {}}})


class Regions(unittest.TestCase):
    def test_region_follows_grown_partition_and_holes_are_reported(self):
        side = {"regions": [{"tag": "a", "parts": ["a"], "box_um": [0, 0, 10, 10]}, {"tag": "x", "parts": ["a", "q"], "box_um": [0, 0, 99, 99]}]}
        old = {"a": (0, 0, 10, 10)}; new = {"a": (0, 20, 10, 40)}
        rep = F.move_regions(side, old, new)
        self.assertEqual(side["regions"][0]["box_um"], [0, 20, 10, 40]); self.assertEqual(rep["moved"], 1)
        self.assertEqual(rep["kept"], ["x"])                                   # a region that is not a union of known parts is kept, listed
        self.assertEqual(F.holes({"regions": [side["regions"][0]]}, new), [])
        self.assertEqual(F.holes({"regions": [{"tag": "a", "box_um": [0, 0, 10, 10]}]}, new), [("a", 0)])


class TapName(unittest.TestCase):
    def test_map_only_changed_names_and_ren_is_simultaneous(self):
        added = [{"name": "clk_t174"}, {"name": "clk_t175"}, {"name": "clk_t178"}]
        m = T.tapname_map(added, 171)
        self.assertEqual(m, {"clk_t174": "clk_t171", "clk_t175": "clk_t172", "clk_t178": "clk_t173"})
        o = {"clk_t174": ["clk_t175", "clk_t174"], "k": "clk_t178"}
        self.assertEqual(T.ren(o, m), {"clk_t171": ["clk_t172", "clk_t171"], "k": "clk_t173"})   # no chaining 174 -> 171 -> 168
        self.assertEqual(T.tapname_map([{"name": "clk_t171"}], 171), {})


class Flagged(unittest.TestCase):
    def test_types_named_by_the_pre_tap_classes(self):
        f = ["FAIL TAPNAME kv3_pv_v1n: density base gives 171 taps", "FAIL TAPNAME-RETAP kv3_pv_v3: clock references name 1 tap(s)",
             "FAIL TAPOFF-MISSING kv3_pv_v1n: 3 density-mode", "WARN TAPOFF-UNCHECKED kv3_pv_v3n: tap grid not solvable", "PASS something"]
        self.assertEqual(T.flagged_types(f), ["kv3_pv_v1n", "kv3_pv_v3", "kv3_pv_v3n"])


class Legalize(unittest.TestCase):
    def tc(self, x, y, taken):                          # stand-in for schema.tap_clear: step east until clear of every taken tap
        while any(abs(x - a) < 5 and abs(y - b) < 5 for a, b in taken):
            x += 0.54
        return x, y

    def test_legal_tap_untouched_illegal_tap_moved_nothing_else(self):
        added = [{"name": "clk_t10", "xy": [50.0, 50.0]}, {"name": "clk_t11", "xy": [102.0, 40.0]}]
        taken = [(100.0, 40.0)]                           # clk_t11 is 2 um from a tap, rule: 5 um
        out = T.legalize_added(added, 200, 100, 5.0, taken, [], self.tc)
        self.assertEqual(added[0]["xy"], [50.0, 50.0])
        self.assertEqual([r[0] for r in out], ["clk_t11"])
        self.assertGreaterEqual(added[1]["xy"][0] - 100.0, 5.0 - 1e-6)
        self.assertEqual(added[1]["xy"][1], 40.0)

    def test_later_taps_see_the_moved_one(self):
        added = [{"name": "a", "xy": [101.0, 40.0]}, {"name": "b", "xy": [101.0, 40.0]}]
        T.legalize_added(added, 300, 100, 5.0, [(100.0, 40.0)], [], self.tc)
        self.assertGreaterEqual(abs(added[1]["xy"][0] - added[0]["xy"][0]), 5.0 - 1e-6)

    def test_outside_outline_clearance_is_illegal(self):
        added = [{"name": "a", "xy": [2.0, 50.0]}]
        out = T.legalize_added(added, 200, 100, 5.0, [], [], lambda x, y, tk: (5.0, y))
        self.assertEqual(added[0]["xy"], [5.0, 50.0]); self.assertEqual(len(out), 1)


if __name__ == "__main__":
    unittest.main()
