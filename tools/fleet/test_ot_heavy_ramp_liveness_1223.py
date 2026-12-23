"""FLEET-FIX 12-23 (COORD, owner 12-20 order): PEAK_RAMP_CHARGE liveness.  The 12-19 charge ended only when RSS reached the ceiling or the unit exited, so a
unit whose RSS plateaued far below max(declared, class p90) kept its charge forever: epyc14 12-20/21 held stage-1 route units 256-514 min with
513-713 GB MemAvailable (canary rolled back by COORD).  Now the charge of a running unit also ends PEAK_RAMP_S (default 900 s) after it started, and drops
at once when the unit is no longer a live scope.  Replays: the epyc14 stuck case (must admit) and the epyc7 09:50-10:04Z 12-23 burst (must spread)."""
import os, sys, tempfile, time, unittest, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_ot_heavy_ramp_charge_1219 as T     # Gate harness, R, AL

AL, R, Gate, ok = T.AL, T.R, T.Gate, T.ok
RAMP = 900.0


def age_files(d, units, age_s, now=None):
    """res.<unit> files written age_s ago: what ramp_figures reads as the unit's start"""
    now = time.time() if now is None else now
    for u, dec, *_ in units:
        p = os.path.join(d, "res." + u)
        with open(p, "w") as fh:
            fh.write("%s %d\n" % (u, dec))
        os.utime(p, (now - age_s, now - age_s))


class Bound(unittest.TestCase):
    P90 = lambda self, c: None

    def test_charge_ends_at_the_ramp_bound(self):
        u = lambda age: [("u", 64.0, "x", 5.0, age)]
        self.assertAlmostEqual(AL.ramp_charge(u(0.0), self.P90, ramp_s=RAMP)[0], 59.0)
        self.assertAlmostEqual(AL.ramp_charge(u(RAMP - 1), self.P90, ramp_s=RAMP)[0], 59.0)
        self.assertEqual(AL.ramp_charge(u(RAMP), self.P90, ramp_s=RAMP)[0], 0.0)
        self.assertEqual(AL.ramp_charge(u(30000.0), lambda c: 111.0, ramp_s=RAMP)[0], 0.0)

    def test_charge_shrinks_with_present_use_and_never_negative(self):
        for rss, want in ((0.0, 64.0), (30.0, 34.0), (64.0, 0.0), (90.0, 0.0)):
            self.assertAlmostEqual(AL.ramp_charge([("u", 64.0, "x", rss, 10.0)], self.P90)[0], want)

    def test_class_peak_above_request_is_still_used_while_ramping(self):
        self.assertAlmostEqual(AL.ramp_charge([("u", 62.0, "s2", 10.0, 10.0)], lambda c: 111.0)[0], 101.0)

    def test_a_unit_that_ended_is_not_charged(self):
        units = [("a", 64.0, "x", 5.0, 10.0), ("b", 64.0, "x", 5.0, 10.0)]
        self.assertAlmostEqual(AL.ramp_charge(units, self.P90)[0], 118.0)
        self.assertAlmostEqual(AL.ramp_charge(units[:1], self.P90)[0], 59.0)     # b ended: its scope is gone

    def test_unknown_age_keeps_the_old_rule(self):
        self.assertAlmostEqual(AL.ramp_charge([("u", 64.0, "x", 5.0)], self.P90)[0], 59.0)
        self.assertAlmostEqual(AL.ramp_charge([("u", 64.0, "x", 5.0, None)], self.P90)[0], 59.0)


class Epyc14Stuck(unittest.TestCase):
    """12-21: 513-713 GB available, units running 256-514 min with a small RSS, a stage-1 route job waits.  Synthetic rows (the live table is gone):
    30 route units declared 64 GB, class route p90 100 GB, RSS 12 GB, running 300 min; a 64 GB candidate with 600 GB available"""
    HIST = {"route": [80.0, 90.0, 100.0, 100.0, 100.0]}

    def run_gate(self, age_s, ramp="900"):
        units = [("rt%d" % i, 64.0, "route", 12.0) for i in range(30)]
        g = Gate(600, units, hist=self.HIST, conf={"PEAK_RAMP_CHARGE": "1", "PEAK_RAMP_S": ramp})
        age_files(g.d, units, age_s)
        return g.run(64, cls="route")

    def test_old_rule_blocks_forever(self):
        out = self.run_gate(300 * 60.0, ramp="0")        # PEAK_RAMP_S=0: no time bound = the 12-19 behaviour
        self.assertTrue(out.startswith("NO "), out)       # 30 x (100 - 12) = 2640 GB charged

    def test_bounded_rule_admits(self):
        out = self.run_gate(300 * 60.0)
        self.assertTrue(ok(out), out)

    def test_units_inside_the_ramp_are_still_charged(self):
        out = self.run_gate(120.0)
        self.assertTrue(out.startswith("NO "), out)


class Liveness(unittest.TestCase):
    def test_with_no_new_starts_every_fitting_waiter_is_admitted_within_the_ramp_time(self):
        """units started at t=0 and ramp to only 25 % of their request (plateau), nothing else starts; at every probe time t >= PEAK_RAMP_S a waiter whose
        need fits MemAvailable - 48 GB is admitted; before that it may wait"""
        decl, n, plateau = 64.0, 12, 16.0
        for avail in (200.0, 450.0, 700.0):
            for need in (8.0, 40.0, 64.0, 150.0):
                if need > avail - 48.0:
                    continue
                units = [("w%d" % i, decl, "x", plateau) for i in range(n)]
                g = Gate(avail, units, hist={}, conf={"PEAK_RAMP_CHARGE": "1", "PEAK_RAMP_S": "900"})
                age_files(g.d, units, RAMP + 1.0)
                out = g.run(int(need), cls="x")
                self.assertTrue(ok(out), (avail, need, out))


class Epyc7Burst(unittest.TestCase):
    """epyc7 12-23 09:52-10:03Z (admit.log): 42 admissions, 1,146 GB requested, every gate saw 231-311 GB available and charged ~0 for the units still
    ramping.  Replay with the ramp charge, worst case peak = request reached in 600 s, MemAvailable 300 GB at the first row, 48 GB headroom,
    refused rows are dropped.  Spread: far fewer than 42 are admitted and the admitted requests never exceed MemAvailable - headroom."""
    BURST = [(0, 4), (12, 8), (16, 24), (22, 8), (30, 8), (33, 64), (37, 64), (41, 44), (48, 10), (49, 16), (58, 24), (64, 8), (67, 10), (73, 16),
             (78, 10), (79, 24), (84, 24), (94, 8), (97, 24), (99, 24), (142, 200), (390, 40), (394, 48), (444, 8), (448, 16), (451, 16),
             (454, 20), (457, 40), (469, 24), (476, 28), (480, 10), (508, 24), (521, 24), (530, 24), (538, 24), (540, 20), (544, 48), (558, 24),
             (564, 40), (587, 14), (589, 16), (603, 16)]

    def replay(self, avail0=300.0, ramp_s=RAMP, bound=True):
        adm = []                                     # (t_start, request)
        rss = lambda t, ta, m: m * min(1.0, (t - ta) / 600.0)
        for t, m in self.BURST:
            avail = avail0 - sum(rss(t, ta, mm) for ta, mm in adm)
            units = [("u%d" % i, float(mm), "x", rss(t, ta, mm), (t - ta) if bound else None) for i, (ta, mm) in enumerate(adm)]
            charged, _ = AL.ramp_charge(units, lambda c: None, ramp_s=ramp_s)
            good, _free = AL.ramp_decision(avail, charged, 48.0, float(m))
            if good:
                adm.append((t, m))
        return adm

    def test_burst_spreads(self):
        adm = self.replay()
        self.assertGreaterEqual(len(adm), 5)
        self.assertLess(len(adm), 42)
        self.assertLessEqual(sum(m for _t, m in adm), 300.0 - 48.0)

    def test_fixture_is_the_logged_burst(self):
        self.assertEqual(len(self.BURST), 42)
        self.assertEqual(sum(m for _t, m in self.BURST), 1146)      # admit.log 09:50-10:04Z: 42 admissions, 1,146 GB


if __name__ == "__main__":
    unittest.main()
