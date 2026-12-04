#!/usr/bin/env python3
"""synthetic checks of demand.py: wirelength conservation, macro OBS capacity, measured-map parsing"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demand  # noqa: E402

CASE = """DIE 0 0 114 114
TRK M2 H 3000
TRK M3 V 3000
MAS 0 ram 28.5 28.5 1
OBS ram M2 812.25
INS 0 0 0 28.5 28.5 1
NET S p1,60 p101,60 *10
"""


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.p = Path(self.d.name) / "c.txt"
        self.p.write_text(CASE)
        self.case = demand.Case(str(self.p))

    def tearDown(self):
        self.d.cleanup()

    def test_straight_net_demand(self):
        G = demand.Grid(self.case, dict(demand.P))
        D = demand.Demand(G)
        D.spread((1.0, 60.0), (101.0, 60.0), 10)
        D.finish()
        self.assertAlmostEqual(sum(D.h), 100.0 * 10 / demand.P["gcell_um"], places=3)
        self.assertAlmostEqual(sum(D.v), 0.0, places=6)

    def test_obs_removes_only_that_direction(self):
        G = demand.Grid(self.case, dict(demand.P))
        inside, outside = 0, G.nx * G.ny - 1
        self.assertAlmostEqual(G.cap["H"][inside], 0.0, places=3)
        self.assertGreater(G.cap["H"][outside], 0.0)
        self.assertAlmostEqual(G.cap["V"][inside], G.cap["V"][outside], places=6)

    def test_run_and_measured(self):
        rpt = Path(self.d.name) / "congestion.rpt"
        rpt.write_text("violation type: Horizontal congestion\n\tcomment: capacity:6 usage:9 congestion:3\n"
                       "\tbbox = (60.0, 60.0) - (60.57, 60.57) on Layer -\n")
        res = demand.run(self.case, dict(demand.P), "db", str(rpt))
        self.assertEqual(res["wirelength_um"], 1000)
        self.assertEqual(res["rebal"]["overflow"], 0)
        self.assertEqual(res["rebal"]["vs_measured"]["measured_listed"], 3)


if __name__ == "__main__":
    unittest.main()
