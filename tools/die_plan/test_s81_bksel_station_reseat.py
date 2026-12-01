"""S81-OWN-BKSEL: the reseat moves bk_sel__t2 station sites out of the hard cores and keeps the other sites."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from s81_bksel_station_reseat import core_boxes, reseat

T = {"hard_cores": [
    {"inst": "u_bk_sel.u_sel.g_q[2].u_q", "origin_um": [993.6, 388.8], "track_offset_um": [0.108, -0.012], "outline_um": [648.0, 648.0]},
    {"inst": "u_bk_sel.u_sel.u_c", "origin_um": [1710.72, 250.56], "track_offset_um": [0.108, 0.012], "outline_um": [388.8, 129.6]},
    {"inst": "u_bk_sel.u_sel.u_g", "origin_um": [2185.92, 207.36], "track_offset_um": [0.108, 0.012], "outline_um": [216.0, 172.8]},
]}
MV = "u_bk_sel.u_sel.u_c:1710.72:207.36,u_bk_sel.u_sel.u_g:2185.92:164.16"
OUT = [4389.12, 1226.88]


class Reseat(unittest.TestCase):
    def test_corner_site_leaves_the_corner(self):
        b = core_boxes(T, MV)
        x, y = reseat("u_core.u_sel.u_stn_s.g_r.r[3][2000]", 1630.0, 400.0, b, OUT)
        self.assertLess(y, 340.0)

    def test_no_site_inside_a_core(self):
        b = core_boxes(T, MV)
        for xi in range(1000, 2500, 37):
            for yi in range(130, 470, 11):
                x, y = reseat("u_core.u_sel.u_stn_l.q[1]", float(xi), float(yi), b, OUT)
                self.assertFalse(any(a < x < c and d < y < e for a, d, c, e in b.values()), (xi, yi, x, y))

    def test_unrelated_site_unchanged(self):
        b = core_boxes(T, MV)
        self.assertEqual(reseat("u_core.lp_q[3]", 2024.0, 1085.0, b, OUT), (2024.0, 1085.0))

    def test_unknown_move_refused(self):
        with self.assertRaises(ValueError):
            core_boxes(T, "u_nope:1:2")


if __name__ == "__main__":
    unittest.main()
