"""AUTOLOOP RESEAT: slack-aware netlist-preserving mover (model core)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import place_move as P  # noqa: E402


def graph(cells, edges, **kw):
    lines = ['O\t2000\t2000'] + ['I\t%s\t%f\t%f\t%s\t%d' % c for c in cells] + ['E\t%s\t%s\t%f' % e for e in edges]
    return P.Graph(**kw).read(lines).prepare()


class Move(unittest.TestCase):
    def test_flop_moves_partly_and_keeps_both_sides(self):
        # a -> f -> b on a line: out side fails, in side has little to give
        g = graph([('a', 0, 0, 'fixed', 0), ('f', 100, 0, 'seq', 1), ('b', 600, 0, 'fixed', 0)],
                  [('a', 'f', 150.0), ('f', 'b', -120.0)])
        g.solve()
        x = g.pos['f'][0]
        s = g.slacks()
        self.assertGreater(x, 110)                       # towards the failing side
        self.assertLess(x, 600)                          # not all the way
        self.assertGreaterEqual(s[1], -5.0)
        self.assertGreaterEqual(s[0], -5.0)              # the incoming side is not broken

    def test_no_move_when_nothing_fails(self):
        g = graph([('a', 0, 0, 'fixed', 0), ('f', 100, 0, 'seq', 1), ('b', 600, 0, 'fixed', 0)],
                  [('a', 'f', 50.0), ('f', 'b', 40.0)])
        self.assertEqual(g.solve().moves(), {})

    def test_two_sided_conflict_does_not_just_pull(self):
        g = graph([('a', 0, 0, 'fixed', 0), ('f', 300, 0, 'seq', 1), ('b', 600, 0, 'fixed', 0)],
                  [('a', 'f', -80.0), ('f', 'b', -80.0)])
        g.solve()
        self.assertAlmostEqual(g.pos['f'][0], 300, delta=10)

    def test_comb_chain_propagates_through_the_cone(self):
        # launch flop far from a chain that detours up and back: the chain comes back to the line
        g = graph([('a', 0, 0, 'seq', 0), ('g1', 150, 300, 'comb', 1), ('g2', 300, 300, 'comb', 1), ('b', 450, 0, 'seq', 0)],
                  [('a', 'g1', -300.0), ('g1', 'g2', -300.0), ('g2', 'b', -300.0)], max_move=800.0)
        w0 = g.summary()['wns']
        g.solve()
        self.assertGreater(g.summary()['wns'], w0 + 150)
        self.assertLessEqual(g.pos['g1'][1], 150)
        self.assertLess(g.pos['g2'][1], 300)

    def test_noncritical_input_gap_is_respected(self):
        g = graph([('a', 0, 0, 'seq', 0), ('c', 0, 500, 'seq', 0), ('g', 200, 0, 'comb', 1), ('b', 600, 0, 'seq', 0)],
                  [('a', 'g', -100.0), ('c', 'g', 400.0), ('g', 'b', -100.0)])
        da, dr = g.sta()
        self.assertEqual(da['g'], 0.0)
        self.assertEqual(dr['g'], 0.0)

    def test_macro_and_range_are_respected(self):
        g = graph([('a', 0, 0, 'fixed', 0), ('f', 100, 0, 'seq', 1), ('b', 900, 0, 'fixed', 0)],
                  [('a', 'f', 900.0), ('f', 'b', -500.0)], max_move=120.0)
        g.macros.append((150.0, -1.0, 800.0, 1.0))
        g.solve()
        x, y = g.pos['f']
        self.assertLessEqual(abs(x - 100) + abs(y), 120.0)
        self.assertFalse(150 < x < 800 and -1 < y < 1)

    def test_fixed_never_moves(self):
        g = graph([('a', 0, 0, 'fixed', 1), ('b', 900, 0, 'seq', 0)], [('a', 'b', -500.0)])
        self.assertEqual(g.solve().moves(), {})


class Purpose(unittest.TestCase):
    def test_hold_and_repeater_cells_stay(self):
        self.assertTrue(P.PURPOSE.match('hold123'))
        self.assertTrue(P.PURPOSE.match('place55'))
        self.assertFalse(P.PURPOSE.match('_01507_'))


if __name__ == '__main__':
    unittest.main()
