#!/usr/bin/env python3
"""Tests for pin_aware_obstruction.py on tiny synthetic LEFs (no OpenROAD)."""
import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pin_aware_obstruction as P

TECH = """LAYER M7
  TYPE ROUTING ;
  WIDTH 0.032 ;
  SPACING 0.032 ;
END M7
LAYER M8
  TYPE ROUTING ;
  SPACING 0.04 ;
  SPACINGTABLE
    PARALLELRUNLENGTH 0.0 0.4
    WIDTH 0.0 0.04 0.04
    WIDTH 0.5 0.04 0.5 ;
END M8
"""
LEF = """MACRO t
  SIZE 10 BY 10 ;
  PIN a
    PORT
      LAYER M7 ;
        RECT  5 5 5.032 5.768 ;
    END
  END a
  PIN b
    PORT
      LAYER M7 ;
        RECT  8 1 8.032 1.768 ;
    END
  END b
  OBS
    LAYER M7 ;
      RECT  4 4 6 6 ;
      RECT  8.1 0 8.2 3 ;
      RECT  0 9 10 9.2 ;
    LAYER M6 ;
      RECT  4 4 6 6 ;
  END
END t
"""

def run(lef=LEF, extra=0.0):
    with tempfile.TemporaryDirectory() as d:
        t = os.path.join(d, 't.lef'); open(t, 'w').write(TECH)
        sp = P.read_spacing(t)
        return sp, P.transform(lef.split('\n'), sp, extra)

class T(unittest.TestCase):
    def test_spacing_read(self):
        sp, _ = run()
        self.assertEqual(sp['M7'], 0.032)
        self.assertEqual(sp['M8'], 0.04)   # table col 0, not the 0.5 wide-wide entry

    def test_pin_under_obstruction_is_cleared_but_interior_kept(self):
        sp, (out, st) = run()
        rects = [l.split()[1:5] for l in out if l.strip().startswith('RECT')]
        obs = [tuple(map(float, r)) for r in rects][2:]
        m7 = obs[:4]   # pieces of the 4 4 6 6 M7 rect: left,right,bottom,top
        # no piece comes within 0.032 of pin a (5..5.032 x 5..5.768)
        for x1, y1, x2, y2 in m7:
            gapx = max(5 - x2, x1 - 5.032, 0); gapy = max(5 - y2, y1 - 5.768, 0)
            self.assertTrue(gapx >= 0.0319 or gapy >= 0.0319, (x1, y1, x2, y2))
        self.assertIn((4.0, 4.0, 4.968, 6.0), m7)       # interior left stays
        self.assertIn((5.064, 4.0, 6.0, 6.0), m7)       # interior right stays
        self.assertEqual(st['M7']['clipped'], 1)
        self.assertEqual(st['M7']['covered_pin'], 1)

    def test_neighbour_net_obstruction_inside_halo_clipped_outside_untouched(self):
        sp, (out, st) = run()
        # b at x 8..8.032: obstruction at 8.1 is 0.068 away > 0.032 -> untouched
        self.assertTrue(any(l.strip() == 'RECT  8.1 0 8.2 3 ;' for l in out))
        sp, (out2, st2) = run(extra=0.05)   # halo 0.082 > 0.068 -> clipped
        self.assertFalse(any(l.strip() == 'RECT  8.1 0 8.2 3 ;' for l in out2))
        self.assertGreaterEqual(st2['M7']['clipped'], 2)

    def test_other_layer_and_pin_section_untouched(self):
        sp, (out, st) = run()
        self.assertIn('      RECT  4 4 6 6 ;', out)           # M6 has no pin, M6 not in tech anyway
        self.assertIn('        RECT  5 5 5.032 5.768 ;', out)  # PIN rect preserved
        self.assertNotIn('M6', st)

    def test_full_cover_is_dropped(self):
        lef = LEF.replace('RECT  4 4 6 6 ;\n      RECT  8.1', 'RECT  5.0 5.0 5.032 5.768 ;\n      RECT  8.1', 1)
        sp, (out, st) = run(lef)
        self.assertEqual(st['M7']['dropped'], 1)

    def test_idempotent_and_deterministic(self):
        sp, (out, _) = run()
        out2, _ = P.transform(out, sp)
        self.assertEqual(out, out2)

    def test_subtract_pieces_disjoint_area(self):
        r = (0, 0, 100, 100); h = (40, 40, 60, 60)
        ps = P.subtract(r, h)
        self.assertEqual(sum((p[2]-p[0])*(p[3]-p[1]) for p in ps), 100*100 - 20*20)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            t = os.path.join(d, 't.lef'); open(t, 'w').write(TECH)
            i = os.path.join(d, 'i.lef'); open(i, 'w').write(LEF)
            o = os.path.join(d, 'o.lef')
            self.assertEqual(P.main(['--in', i, '--out', o, '--tech', t, '--report', o + '.json']), 0)
            self.assertTrue(os.path.getsize(o) > 0)

if __name__ == '__main__':
    unittest.main()
