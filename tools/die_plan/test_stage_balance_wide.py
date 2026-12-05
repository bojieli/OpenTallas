#!/usr/bin/env python3
"""tests for the WIDE-GUARD of stage_balance.py (LEAF-VP 12-05): a wide bank moves for a few failing bits only when that adds no wire"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_balance as sb  # noqa: E402


def leg(s0, ex, ey, d="in"):
    return {"dir": d, "s0": s0, "ex": ex, "ey": ey, "eref": None}


def bank(n, n_fail, sink_fail=(0.0, 0.0), sink_ok=(1000.0, 0.0)):
    """n flops of one bus at x=800, fed from x=1000; the first n_fail drive a far sink with a failing leg, the rest a near
    sink with a healthy one"""
    ins, legs = {}, {}
    for i in range(n):
        name = "u.lpad.q[%d]$_DFF_P_" % i
        ins[name] = {"kind": "st1", "x": 800.0, "y": 100.0 + 0.1 * i}
        bad = i < n_fail
        sx, sy = sink_fail if bad else sink_ok
        legs[name] = [leg(900.0, 1000.0, 100.0, "in"), leg(792.0 if bad else 900.0, sx, sy + 100.0, "out")]
    return ins, legs


class WideGuard(unittest.TestCase):
    def solve(self, ins, legs, **kw):
        return sb.solve(None, [], ins, legs, k=1.0, target=30.0, **dict({"wide": 64}, **kw))[1]

    def test_few_failing_bits_adding_wire_do_not_move(self):
        ins, legs = bank(594, 2)
        self.assertEqual(self.solve(ins, legs), {})
        self.assertGreater(sb.solve.rejected["wide_wire"], 0)

    def test_guard_is_opt_in(self):
        ins, legs = bank(594, 2)
        self.assertEqual(len(sb.solve(None, [], ins, legs, k=1.0, target=30.0)[1]), 594)

    def test_same_bank_moves_without_the_guard(self):
        ins, legs = bank(594, 2)
        self.assertEqual(len(self.solve(ins, legs, wide=0)), 594)

    def test_majority_failing_bank_moves(self):
        ins, legs = bank(594, 450)
        self.assertEqual(len(self.solve(ins, legs)), 594)

    def test_narrow_group_is_not_guarded(self):
        ins, legs = bank(32, 2)
        self.assertEqual(len(self.solve(ins, legs)), 32)

    def test_few_failing_bits_moving_toward_all_loads_move(self):
        # the healthy bits load the same side as the failing ones: the move shortens the summed wire, so it stays allowed
        ins, legs = bank(100, 2, sink_fail=(0.0, 0.0), sink_ok=(600.0, 0.0))
        for n in ins:
            legs[n][0] = leg(900.0, 780.0, 100.0, "in")
        ins2 = {n: dict(r, x=900.0) for n, r in ins.items()}
        self.assertEqual(len(self.solve(ins2, legs)), 100)


if __name__ == "__main__":
    unittest.main()
