#!/usr/bin/env python3
"""svc_arrival_row.py: the stage solver on a two-slice synthetic exchange (no bind, no tree)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_arrival_check as SAC   # noqa: E402
import svc_arrival_row as ROW     # noqa: E402


def model(dn, sg, gd0, gd1):
    # slice 0 = GO entry and a leaf; slice 1 = child of 0 (parent face 2) with one adder: a = own leaf, b = face 2 (slice 0)
    rs = [0] * 16
    sx = [0] * 16
    rs[0] = gd0 << 14
    rs[1] = (gd1 << 14) | (3 << 8)
    sx[0] = 1 << 6                    # towards slice 1: its own leaf
    sx[1] = 1 | (4 << 3)
    lanes = {("dn", 0, 1): dn, ("sg", 0, 1): sg}
    zero = {s: 0 for s in range(16)}
    return lambda off: ROW.Staged(dict(rs=rs, sx=sx), lambda k, a, b: lanes[(k, a, b)], zero, zero, zero, off)


class T(unittest.TestCase):
    def test_base_law_unchanged_without_depths(self):
        mk = model(3, 8, 16, 16)
        m = mk(0)
        base = SAC.Model(dict(rs=m.rs, sx=m.sx), m.lane, m.cut, m.sin, m.sout, 0).nodes()
        self.assertEqual([(n["sid"], n["diff"]) for n in base], [(1, -5)])
        self.assertEqual([(n["sid"], n["a"], n["b"]) for n in m.nodes()], [(1, base[0]["a"], base[0]["b"])])

    def test_early_operand_gets_the_difference(self):
        m, nodes, bad, deep = ROW.solve(model(3, 8, 16, 16), 0, 15)
        self.assertEqual(m.k, {(1, "a"): 5})
        self.assertEqual([n["diff"] for n in nodes], [0])
        self.assertEqual((bad, deep), ([], []))

    def test_other_operand_when_the_sign_flips(self):
        m, nodes, bad, deep = ROW.solve(model(9, 3, 16, 16), 0, 15)
        self.assertEqual(m.k, {(1, "b"): 6})
        self.assertEqual([n["diff"] for n in nodes], [0])

    def test_aligned_needs_no_stage(self):
        m, nodes, bad, deep = ROW.solve(model(3, 8, 11, 16), 0, 15)
        self.assertEqual(m.k, {})

    def test_depth_limit_is_reported(self):
        m, nodes, bad, deep = ROW.solve(model(3, 8, 16, 16), 0, 4)
        self.assertEqual(deep, ["01.a=5"])


if __name__ == "__main__":
    unittest.main()
