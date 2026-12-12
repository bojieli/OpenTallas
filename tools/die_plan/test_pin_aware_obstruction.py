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

LEF_SPINE = '''MACRO s
  SIZE 40 BY 400 ;
  PIN o_cc_out[11]
    PORT
      LAYER M4 ;
        RECT  0 336.396 0.192 336.42 ;
    END
  END o_cc_out[11]
  OBS
    LAYER M3 ;
      RECT  0 0 20.596 400 ;
    LAYER M4 ;
      RECT  0 100 0.192 200 ;
    LAYER M5 ;
      RECT  0 0 20.5 400 ;
    LAYER M6 ;
      RECT  0 0 20.5 400 ;
  END
END s
'''
TECH2 = '''LAYER M3
  TYPE ROUTING ;
  SPACING 0.018 ;
END M3
LAYER M4
  TYPE ROUTING ;
  SPACING 0.024 ;
END M4
LAYER M5
  TYPE ROUTING ;
  SPACING 0.024 ;
END M5
LAYER M6
  TYPE ROUTING ;
  SPACING 0.032 ;
END M6
'''

class TVia(unittest.TestCase):
    def go(self, via):
        with tempfile.TemporaryDirectory() as d:
            t = os.path.join(d, 't.lef'); open(t, 'w').write(TECH2)
            sp = P.read_spacing(t)
            return P.transform(LEF_SPINE.split('\n'), sp, 0.0, 0.044 if via else None)

    def test_without_via_mode_m3_m5_stay_full_height(self):
        out, st = self.go(False)
        self.assertNotIn('M3', st); self.assertNotIn('M5', st)

    def test_via_mode_opens_landing_on_m3_m5_only(self):
        out, st = self.go(True)
        self.assertEqual(st['M3']['clipped'], 1); self.assertEqual(st['M5']['clipped'], 1)
        self.assertNotIn('M6', st)                       # not adjacent to M4
        m3 = [tuple(map(float, l.split()[1:5])) for l in out if l.strip().startswith('RECT')]
        m3 = [r for r in m3 if r not in ((0.0, 336.396, 0.192, 336.42), (0.0, 0.0, 20.5, 400.0))]   # PIN rect, untouched M6
        # footprint = pin bbox + 0.024 (M4 spacing) + 0.044 (via enclosure): x -0.068..0.26, y 336.328..336.488
        for x1, y1, x2, y2 in m3:
            self.assertFalse(x1 < 0.26 and x2 > -0.068 and y1 < 336.488 and y2 > 336.328 and x2 - x1 > 1, (x1, y1, x2, y2))
        self.assertIn((0.26, 0.0, 20.596, 400.0), m3)             # M3 beyond the footprint stays, full height
        self.assertIn((0.0, 0.0, 0.26, 336.328), m3)               # and the strip below / above the window
        self.assertIn((0.0, 336.488, 0.26, 400.0), m3)
        self.assertIn((0.0, 100.0, 0.192, 200.0), m3)             # own-layer M4 away from the pin untouched

    def test_via_mode_idempotent(self):
        out, _ = self.go(True)
        with tempfile.TemporaryDirectory() as d:
            t = os.path.join(d, 't.lef'); open(t, 'w').write(TECH2)
            sp = P.read_spacing(t)
        out2, _ = P.transform(out, sp, 0.0, 0.044)
        self.assertEqual(out, out2)

if __name__ == '__main__':
    unittest.main()
