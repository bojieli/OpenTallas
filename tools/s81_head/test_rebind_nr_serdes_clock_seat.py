"""CLOCK-SEAT: fwd_only_delta accepts only clock.tap_group and the xy_um of existing reader-START stages."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rebind_nr_serdes as R

BASE = {"cells": 1, "clock": {"tap_um": [1, 2], "tap_group": {"re": "x", "fixed_taps": {"u": "clk_t1"}},
                              "landing_reader_start": {"depth": 1, "branches": {"coll_i0": {"stages": [{"xy_um": [1655.328, 47.52], "raw_reset": "rst_rl_29"}]}}}}}


def stage(t):
    return t["clock"]["landing_reader_start"]["branches"]["coll_i0"]["stages"][0]


class ClockSeat(unittest.TestCase):
    def check(self, mutate, ok):
        new = copy.deepcopy(BASE)
        mutate(new)
        old = copy.deepcopy(BASE)
        if ok:
            R.fwd_only_delta(old, new)
        else:
            with self.assertRaisesRegex(ValueError, "HEAD native reset type changed"):
                R.fwd_only_delta(old, new)
        self.assertEqual(old, BASE, "caller's plan must not be mutated")

    def test_tap_group_removed_or_changed(self):
        self.check(lambda t: t["clock"].pop("tap_group"), True)
        self.check(lambda t: t["clock"]["tap_group"].__setitem__("re", "y"), True)

    def test_stage_seat_moved(self):
        self.check(lambda t: stage(t).__setitem__("xy_um", [1729.88, 77.728]), True)

    def test_stage_netlist_changes_refused(self):
        self.check(lambda t: stage(t).__setitem__("raw_reset", "rst_rl_1"), False)
        self.check(lambda t: t["clock"]["landing_reader_start"].__setitem__("depth", 2), False)
        self.check(lambda t: t["clock"]["landing_reader_start"]["branches"]["coll_i0"]["stages"].append({"xy_um": [1, 2]}), False)
        self.check(lambda t: t["clock"]["landing_reader_start"]["branches"].__setitem__("coll_i1", {"stages": []}), False)
        self.check(lambda t: t["clock"].pop("landing_reader_start"), False)

    def test_share_trunk_seat_move_refused(self):
        old = copy.deepcopy(BASE)
        old["clock"]["landing_reader_start"]["share_trunk"] = True
        new = copy.deepcopy(old)
        stage(new)["xy_um"] = [1729.88, 77.728]
        with self.assertRaisesRegex(ValueError, "HEAD native reset type changed"):
            R.fwd_only_delta(old, new)

    def test_bad_seat_value_refused(self):
        for bad in ([1.0], [1.0, float("nan")], [True, 1.0], "x", None):
            self.check(lambda t, bad=bad: stage(t).__setitem__("xy_um", bad), False)
        self.check(lambda t: stage(t).pop("xy_um"), False)

    def test_other_clock_keys_refused(self):
        self.check(lambda t: t["clock"].__setitem__("tap_um", [3, 4]), False)
        self.check(lambda t: t.__setitem__("cells", 2), False)


if __name__ == "__main__":
    unittest.main()
