#!/usr/bin/env python3
"""die_pg_domains_check: two-island fixture passes; every injected defect fails."""
import unittest

import die_pg_domains_check as C


def die(x0):
    """one island: M12 stripe, a via stack down to M7 at x0+100, one die terminal on the stripe"""
    shapes = [((12,), (x0, 1000, x0 + 1000, 1100))]
    shapes += [((a, a + 1), (x0 + 100, 1020, x0 + 140, 1060)) for a in range(7, 12)]
    shapes += [((a,), (x0 + 90, 1000, x0 + 200, 1100)) for a in range(8, 12)]
    return shapes, [(12, (x0, 1000, x0 + 1000, 1100))]


def fixture():
    s1, t1 = die(0)
    s2, t2 = die(100000)
    pins = [("a", (100, 0, 180, 5000)), ("b", (100100, 0, 100180, 5000))]
    regions = [("r1", (0, 0, 2000, 6000)), ("r2", (100000, 0, 102000, 6000))]
    return s1 + s2, pins, t1 + t2, regions


class T(unittest.TestCase):
    def test_two_islands_pass(self):
        r = C.check(*fixture())
        self.assertEqual(r["verdict"], "PASS", r["reasons"])
        self.assertEqual(r["counts"]["fed_components"], 2)

    def test_island_without_terminal_fails(self):
        s, p, t, g = fixture()
        r = C.check(s, p, t[:1], g)
        self.assertEqual(r["verdict"], "FAIL")
        self.assertTrue(any("without any fed pin rect" in x for x in r["reasons"]))

    def test_missing_via_fails(self):
        s, p, t, g = fixture()
        s = [x for x in s if not (x[0] == (9, 10) and x[1][0] < 1000)]
        self.assertEqual(C.check(s, p, t, g)["verdict"], "FAIL")

    def test_abutting_pieces_connect_corner_does_not(self):
        s, p, t, g = fixture()
        self.assertEqual(C.check(s, p + [("a", (180, 0, 186, 5000))], t, g)["verdict"], "PASS")
        self.assertEqual(C.check(s, p + [("a", (180, 5000, 200, 5100))], t, g)["verdict"], "FAIL")

    def test_loose_pin_rect_needs_block_proof(self):
        s, p, t, g = fixture()
        p = p + [("a", (500, 4000, 580, 4500))]
        self.assertEqual(C.check(s, p, t, g)["verdict"], "FAIL")
        self.assertEqual(C.check(s, p, t, g, {"a"})["verdict"], "PASS")

    def test_block_proof_does_not_feed_a_dead_instance(self):
        s, p, t, g = fixture()
        p = [p[0], ("b", (150000, 0, 150080, 500))]
        self.assertEqual(C.check(s, p, t, g[:1], {"b"})["verdict"], "FAIL")

    def test_region_without_pin_fails(self):
        s, p, t, g = fixture()
        r = C.check(s, p[:1], t, g)
        self.assertEqual(r["counts"]["regions_without_pin"], 1)
        self.assertEqual(r["verdict"], "FAIL")

    def test_empty_fails(self):
        self.assertEqual(C.check([], [], [], [])["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
