#!/usr/bin/env python3
"""tests for stage_balance.py (TOOL-STAGEBAL): grouping, exact max-min translation, blockage snap, chains, stage count"""
import json
import math
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_balance as sb  # noqa: E402


def leg(s0, ex, ey, eref=None, d="in"):
    return {"dir": d, "s0": s0, "ex": ex, "ey": ey, "eref": eref}


class SpanGuard(unittest.TestCase):
    """S81-LINK 12-28: a register is never pushed farther outside the bbox of its sources and loads than it started"""

    def test_span_is_the_far_ends_of_external_legs(self):
        legs = {"a": [leg(0, 10, 20), leg(0, 300, 5, d="out"), leg(0, 999, 999, eref="b")]}
        self.assertEqual(sb.leg_span(["a", "b"], {"a": (0, 0), "b": (999, 999)}, legs, {"a", "b"}), (10, 5, 300, 20))
        self.assertIsNone(sb.leg_span(["b"], {"b": (0, 0)}, {}, {"b"}))

    def test_outside_may_not_grow_beyond_margin(self):
        base = {"a": (500.0, 0.0)}
        span = (0.0, 0.0, 400.0, 0.0)
        self.assertTrue(sb.span_ok(["a"], base, base, 0.0, 0.0, span, 50.0))      # already outside: may stay
        self.assertTrue(sb.span_ok(["a"], base, base, -200.0, 0.0, span, 50.0))   # or come in
        self.assertTrue(sb.span_ok(["a"], base, base, 50.0, 0.0, span, 50.0))
        self.assertFalse(sb.span_ok(["a"], base, base, 51.0, 0.0, span, 50.0))

    def run_blocked(self, margin):
        # the balance point lies under a tall blockage: the only full-size escape is past the load
        insts = {"u.x$_DFF_P_": {"kind": "extra", "x": 0.0, "y": 0.0}}
        legs = {"u.x$_DFF_P_": [leg(1000, 0, 0), leg(200, 400, 0, d="out")]}
        rep, moves, _ = sb.solve((-1000, -1000, 2000, 1000), [(100, -300, 500, 300)], insts, legs, k=1.0,
                                 max_move_auto=800.0, span_margin=margin)
        return moves.get("u.x$_DFF_P_", (0.0, 0.0))

    def test_off_by_default(self):
        self.assertEqual(self.run_blocked(None), self.run_blocked(1e9))
        self.assertEqual(sb.solve.rejected["span"], 0)
        tcl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_balance.tcl")).read()
        self.assertIn('sb_env OT_STAGEBAL_SPAN_UM ""', tcl)
        self.assertIn("{*}$spanarg", tcl)

    def test_solver_refuses_an_escape_beyond_the_span(self):
        x, y = self.run_blocked(1e9)        # control: without the guard the register ends past its load
        self.assertTrue(x > 450 or abs(y) > 50, (x, y))
        x, y = self.run_blocked(50.0)
        self.assertTrue(-50 <= x <= 450 and abs(y) <= 50, (x, y))
        self.assertGreater(sb.solve.rejected["span"], 0)


class Stem(unittest.TestCase):
    def test_bits_and_cell_stripped(self):
        self.assertEqual(sb.stem(r"u_bound.u_ft_ft0_o_1/q\[1000\]$_DFF_P_"), "u_bound.u_ft_ft0_o_1/q")
        self.assertEqual(sb.stem("u.r[0][12]$_DFF_P_"), "u.r")

    def test_source_hash_stripped(self):
        a = sb.stem(r"u_bound.g_u_cst_hi_gd_s_0_u_src_32f014bfad5256c45e48_q\[0\]$_DFF_P_")
        b = sb.stem(r"u_bound.g_u_cst_hi_gd_s_0_u_src_30e44988fe62090d5e67_q$_DFF_PN0_")
        self.assertEqual(a, b)


class Groups(unittest.TestCase):
    def test_spatial_split(self):
        ins = {"a/q[0]": {"kind": "st1", "x": 10, "y": 10}, "a/q[1]": {"kind": "st1", "x": 10, "y": 30},
               "a/q[2]": {"kind": "st1", "x": 900, "y": 10}}
        g = sb.make_groups(ins, 50.0)
        self.assertEqual(sorted(len(v) for v in g.values()), [1, 2])

    def test_extra_registers_single(self):
        ins = {"u.x_q[0]$_DFF_P_": {"kind": "extra", "x": 10, "y": 10}, "u.x_q[1]$_DFF_P_": {"kind": "extra", "x": 10, "y": 12}}
        self.assertEqual(len(sb.make_groups(ins)), 2)

    def test_kind_split(self):
        ins = {"a/q[0]": {"kind": "st1", "x": 10, "y": 10}, "a/q[1]": {"kind": "st2", "x": 10, "y": 12}}
        self.assertEqual(len(sb.make_groups(ins)), 2)

    def test_chain_of_cells_links(self):
        ins = {"a/q[%d]" % i: {"kind": "st1", "x": 10, "y": 40.0 * i} for i in range(10)}
        self.assertEqual(len(sb.make_groups(ins, 50.0)), 1)


class Translation(unittest.TestCase):
    def test_two_pin_midpoint(self):
        # flop at x=100 between a source at 0 and a sink at 1000, equal fixed parts: balance at 500
        ins = {"f": {"kind": "relay", "x": 100.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0, d="in"), leg(700.0, 1000.0, 0.0, d="out")]}
        rep, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9)
        self.assertAlmostEqual(moves["f"][0], 500.0, delta=0.5)
        self.assertAlmostEqual(rep[0]["after_ps"], 200.0, delta=0.5)
        self.assertAlmostEqual(rep[0]["before_ps"], -200.0, delta=0.5)

    def test_unequal_fixed_parts_shift(self):
        # in leg has 100 ps less fixed slack: optimum moves 50 um toward the source (k = 1)
        ins = {"f": {"kind": "relay", "x": 500.0, "y": 0.0}}
        legs = {"f": [leg(600.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9)
        self.assertAlmostEqual(moves["f"][0], 450.0, delta=0.5)

    def test_k_scales_offset(self):
        ins = {"f": {"kind": "relay", "x": 500.0, "y": 0.0}}
        legs = {"f": [leg(600.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        _, moves, _ = sb.solve(None, [], ins, legs, k=0.5, target=1e9)
        self.assertAlmostEqual(moves["f"][0], 400.0, delta=0.5)

    def test_target_saturates_no_move(self):
        ins = {"f": {"kind": "relay", "x": 400.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=50.0)
        self.assertEqual(moves, {})

    def test_target_moves_only_enough(self):
        ins = {"f": {"kind": "relay", "x": 100.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        rep, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=0.0)
        # needs out slack >= 0: x >= 300; closest to 100 is 300
        self.assertAlmostEqual(moves["f"][0], 300.0, delta=0.5)
        self.assertGreaterEqual(rep[0]["after_ps"], -0.5)

    def test_2d_manhattan(self):
        ins = {"f": {"kind": "relay", "x": 0.0, "y": 0.0}}
        legs = {"f": [leg(500.0, 0.0, 0.0), leg(500.0, 600.0, 400.0, d="out")]}
        rep, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9)
        x, y = moves["f"]
        self.assertAlmostEqual(abs(x) + abs(y), 500.0, delta=1.0)
        self.assertAlmostEqual(rep[0]["after_ps"], 0.0, delta=1.0)

    def test_rigid_group_keeps_shape(self):
        ins = {"s/q[%d]" % i: {"kind": "st1", "x": 100.0, "y": 10.0 * i} for i in range(5)}
        legs = {n: [leg(700.0, 0.0, r["y"]), leg(700.0, 1000.0, r["y"], d="out")] for n, r in ins.items()}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9)
        for n, r in ins.items():
            self.assertAlmostEqual(moves[n][0], 500.0, delta=0.5)
            self.assertAlmostEqual(moves[n][1], r["y"], delta=0.01)

    def test_exact_vs_brute_force(self):
        import random
        rnd = random.Random(7)
        for _ in range(30):
            terms = [(rnd.uniform(-200, 800), rnd.uniform(-1000, 1000), rnd.uniform(-1000, 1000), True) for _ in range(rnd.randint(1, 8))]
            # guard = -inf: the plain max-min, checked against a brute-force grid
            t, dx, dy = sb.best_translation(terms, 0.8, 1e9, guard=-1e18)
            got = sb.worst(terms, 0.8, dx + dy, dx - dy)
            self.assertAlmostEqual(got, t, delta=0.1)
            bf = max(sb.worst(terms, 0.8, gx + gy, gx - gy) for gx in range(-1000, 1001, 25) for gy in range(-1000, 1001, 25))
            self.assertGreaterEqual(t + 0.1, bf)

    def test_guard_protects_healthy_leg(self):
        # in leg +100 at L=0 (far end at the flop), out leg -100 far away; with guard 0 the in leg may only drop to 0
        terms = [(100.0, 0.0, 0.0, True), (200.0, 600.0, 600.0, True)]  # rotated frame; no guard: move 250, t -150
        t, dx, dy = sb.best_translation(terms, 1.0, 1e9, guard=0.0)
        self.assertGreaterEqual(sb.worst(terms[:1], 1.0, dx + dy, dx - dy), -0.01)
        self.assertAlmostEqual(abs(dx) + abs(dy), 100.0, delta=0.5)

    def test_high_fanout_leg_not_counted(self):
        # in leg on a 64-load net with negative s0 (pessimistic, unbuffered): it must not pull the flop toward its driver
        ins = {"f": {"kind": "relay", "x": 500.0, "y": 0.0}}
        legs = {"f": [dict(leg(-300.0, 0.0, 0.0), fo=64), leg(700.0, 1000.0, 0.0, d="out")]}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9)
        self.assertTrue("f" not in moves or moves["f"][0] >= 500.0)


class Blockage(unittest.TestCase):
    def test_legal_shift(self):
        base = {"a": (10.0, 10.0)}
        self.assertFalse(sb.legal_shift(["a"], base, base, 50, 0, [(40, 0, 100, 100)], None))
        self.assertTrue(sb.legal_shift(["a"], base, base, 150, 0, [(40, 0, 100, 100)], None))
        # a seat already inside its own bank may move inside it
        self.assertTrue(sb.legal_shift(["a"], base, base, 5, 0, [(0, 0, 100, 100)], None))
        self.assertFalse(sb.legal_shift(["a"], base, base, 0, 0, [], (20, 0, 100, 100)))

    def test_escape_across_macro(self):
        # xsw2 case: driver right of a macro, its loads just left of it; the straight path is all macro: escape to the far side
        ins = {"x": {"kind": "extra", "x": 770.0, "y": 633.0}}
        legs = {"x": [leg(600.0, 800.0, 633.0)] + [leg(85.0, 400.0, 600.0 + i, d="out") for i in range(20)]}
        _, moves, _ = sb.solve(None, [(408.5, 581.0, 768.9, 749.4)], ins, legs, k=0.62, target=30.0)
        self.assertIn("x", moves)
        x, y = moves["x"]
        self.assertFalse(408.5 < x < 768.9 and 581.0 < y < 749.4)
        self.assertLess(x, 770.0 - 100)

    def test_group_shape_kept_at_blockage(self):
        ins = {"s/q[%d]" % i: {"kind": "st1", "x": 100.0, "y": 10.0 * i} for i in range(5)}
        legs = {n: [leg(700.0, 0.0, r["y"]), leg(700.0, 1000.0, r["y"], d="out")] for n, r in ins.items()}
        _, moves, _ = sb.solve(None, [(420.0, -100.0, 600.0, 100.0)], ins, legs, k=1.0, target=1e9)
        xs = {round(moves[n][0], 3) for n in ins}
        self.assertEqual(len(xs), 1)            # rigid: one x for the whole column
        self.assertLessEqual(xs.pop(), 420.0)

    def test_move_avoids_macro(self):
        ins = {"f": {"kind": "relay", "x": 100.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        blk = [(400.0, -50.0, 600.0, 50.0)]
        _, moves, _ = sb.solve((-100, -100, 1100, 100), blk, ins, legs, k=1.0, target=1e9)
        x, y = moves["f"]
        self.assertFalse(400 < x < 600 and -50 < y < 50)


class Guards(unittest.TestCase):
    def test_cumulative_max_move(self):
        ins = {"f": {"kind": "relay", "x": 0.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 2000.0, 0.0, d="out")]}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9, max_move=300.0, iters=10)
        self.assertLessEqual(moves["f"][0], 300.0 + 1e-6)

    def test_auto_cap(self):
        ins = {"f": {"kind": "extra", "x": 0.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 2000.0, 0.0, d="out")]}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9, max_move_auto=150.0)
        self.assertLessEqual(moves["f"][0], 150.0 + 1e-6)

    def test_density_blocks_pile(self):
        # the destination bin is already full: no move
        ins = {"f": {"kind": "relay", "x": 100.0, "y": 0.0, "a": 1.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        full = {(b, 0): 400.0 for b in range(6, 60)}
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9, util=full, bin_um=20.0)
        self.assertEqual(moves, {})

    def test_neighbour_not_pushed_into_failure(self):
        # b sits between a and a far sink; moving a far toward b's side would starve b's in leg below 0
        ins = {"a/q": {"kind": "st1", "x": 0.0, "y": 0.0}, "b/q": {"kind": "st2", "x": 400.0, "y": 0.0}}
        legs = {"a/q": [leg(100.0, -300.0, 0.0), leg(500.0, 400.0, 0.0, "b/q", "out")],
                "b/q": [leg(500.0, 0.0, 0.0, "a/q"), leg(600.0, 400.0, 0.0, d="out")]}
        rep, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9, iters=1)
        for r in rep:
            self.assertGreaterEqual(r["after_ps"], min(r["before_ps"], 0.0) - 0.5)


class Chain(unittest.TestCase):
    def test_two_stage_chain_equalises(self):
        # port at 0 -> s1 -> s2 -> port at 900, both seated near the source: balance at 300 / 600
        ins = {"a/q": {"kind": "st1", "x": 50.0, "y": 0.0}, "b/q": {"kind": "st2", "x": 100.0, "y": 0.0}}
        legs = {"a/q": [leg(500.0, 0.0, 0.0), leg(500.0, 100.0, 0.0, "b/q", "out")],
                "b/q": [leg(500.0, 50.0, 0.0, "a/q"), leg(500.0, 900.0, 0.0, d="out")]}
        rep, moves, rounds = sb.solve(None, [], ins, legs, k=1.0, target=1e9, iters=40)
        self.assertAlmostEqual(moves["a/q"][0], 300.0, delta=15)
        self.assertAlmostEqual(moves["b/q"][0], 600.0, delta=15)


class Reset(unittest.TestCase):
    def test_reset_group_frozen(self):
        ins = {"f": {"kind": "relay", "x": 100.0, "y": 0.0}}
        legs = {"f": [leg(700.0, 0.0, 0.0), leg(700.0, 1000.0, 0.0, d="out")]}
        rep, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9, rst={"f"})
        self.assertEqual(moves, {})
        self.assertTrue(rep[0]["reset_relay"])
        _, moves, _ = sb.solve(None, [], ins, legs, k=1.0, target=1e9, rst={"f"}, with_reset=True)
        self.assertIn("f", moves)

    def test_parse_r(self):
        self.assertEqual(sb.parse(["R\tf\n"])[4], {"f"})


class Stages(unittest.TestCase):
    def test_need(self):
        ins = {"f": {"kind": "relay", "x": 0.0, "y": 0.0}}
        pos = {"f": (0.0, 0.0)}
        legs = {"f": [leg(658.0, 2000.0, 0.0)]}  # first segment 700 ps of wire, then (2000 - 700) / (760 + 42) -> 2 stages
        self.assertEqual(sb.stages_needed(["f"], pos, legs, {"f"}, 1.0), 2)
        legs = {"f": [leg(-30.0, 300.0, 0.0)]}   # FABLE review B11: a = -30, kL = 300 needs ONE stage, not 24
        self.assertEqual(sb.stages_needed(["f"], pos, legs, {"f"}, 1.0), 1)
        legs = {"f": [leg(-100.0, 10.0, 0.0)]}
        self.assertEqual(sb.stages_needed(["f"], pos, legs, {"f"}, 1.0), "logic")
        legs = {"f": [leg(600.0, 100.0, 0.0)]}
        self.assertEqual(sb.stages_needed(["f"], pos, legs, {"f"}, 1.0), 0)


class Calib(unittest.TestCase):
    def test_fit(self):
        ins = {"f%d" % i: {"kind": "relay", "x": 0.0, "y": 0.0} for i in range(5)}
        legs = {n: [leg(700.0, 200.0 + 100 * i, 0.0)] for i, n in enumerate(sorted(ins))}
        cal = {n: (700.0 - 1.4 * (200.0 + 100 * i), None) for i, n in enumerate(sorted(ins))}
        c = sb.calibrate(ins, legs, cal)
        self.assertEqual(c["n"], 5)
        self.assertAlmostEqual(c["p50"], 1.4, delta=0.001)

    def test_short_legs_ignored(self):
        ins = {"f": {"kind": "relay", "x": 0.0, "y": 0.0}}
        self.assertIsNone(sb.calibrate(ins, {"f": [leg(700.0, 50.0, 0.0)]}, {"f": (600.0, None)}))


class Cli(unittest.TestCase):
    def test_round_trip(self):
        d = tempfile.mkdtemp()
        ex = os.path.join(d, "x.tsv")
        with open(ex, "w") as fh:
            fh.write("CORE\t0\t0\t1000\t100\nBLK\t2000\t2000\t2100\t2100\n")
            fh.write("I\tu.r\\[0\\]$_DFF_P_\trelay\t100\t0\n")
            fh.write("L\tu.r\\[0\\]$_DFF_P_\tin\t700\t0\t0\t-\nL\tu.r\\[0\\]$_DFF_P_\tout\t700\t1000\t0\t-\n")
        mv, rp = os.path.join(d, "m.tsv"), os.path.join(d, "r.json")
        out = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage_balance.py"),
                              ex, "--moves", mv, "--report", rp, "--k", "1"], capture_output=True, text=True, check=True).stdout
        self.assertIn("STAGEBAL", out)
        self.assertIn("groups_fail_after=0", out)
        with open(mv) as fh:
            m = fh.read().split("\t")
        self.assertEqual(m[0], "u.r\\[0\\]$_DFF_P_")
        self.assertAlmostEqual(float(m[1]), 330.0, delta=0.5)  # default target 30 ps: moves only enough
        with open(rp) as fh:
            self.assertEqual(json.load(fh)["groups"][0]["need_stages"], 0)


MUTANTS = [
    ("r = (a - need) / k", "r = (a + need) / k"),
    ("need = max(need, floors[j])", "need = need"),
    ("            if inside(x, y, b) and not inside(bx, by, b):\n                return False", "            if False:\n                return False"),
    ("if abs(ox + ddx) + abs(oy + ddy) > mm + 1e-6:", "if False:"),
    ("return False\n        return True\n\n    def shift", "return True\n        return True\n\n    def shift"),
    ("plo = max(plo, P - r); phi = min(phi, P + r)", "plo = max(plo, P - r); phi = min(phi, P - r)"),
    ("return lo, 0.5 * (p + q), 0.5 * (p - q)", "return lo, 0.5 * (p - q), 0.5 * (p + q)"),
    ("w = min(w, a - k * max(abs(p - P), abs(q - Q)))", "w = min(w, a - k * min(abs(p - P), abs(q - Q)))"),
    ("not (lg.get(\"fo\", 1) > hf and lg[\"s0\"] < 0)", "True"),
    ("if lg[\"eref\"] is not None and lg[\"eref\"] in pos:", "if False:"),
    ("ks.append((g[\"s0\"] - calib[n][0]) / L)", "ks.append((calib[n][0] - g[\"s0\"]) / L)"),
    ("frozen = set() if with_reset else", "frozen = set() if True else"),
    ("need = max(need, int(math.ceil((k * L - (a + margin)) / (t0 + margin) - 1e-9)))", "need = max(need, int(math.ceil(k * L / (a + margin) - 1e-9)) - 1)"),
    ("            if cur >= target:\n                continue", "            if cur >= target - 1e9:\n                continue"),
]


class Mutation(unittest.TestCase):
    """every mutant of the solver core must be killed by the tests above"""
    def test_mutants_killed(self):
        here = os.path.dirname(os.path.abspath(__file__))
        src = open(os.path.join(here, "stage_balance.py")).read()
        tst = open(os.path.abspath(__file__)).read().split("\nMUTANTS = [")[0] + "\nif __name__ == '__main__':\n    unittest.main()\n"
        for old, new in MUTANTS:
            self.assertEqual(src.count(old), 1, old)
            d = tempfile.mkdtemp()
            with open(os.path.join(d, "stage_balance.py"), "w") as fh:
                fh.write(src.replace(old, new))
            with open(os.path.join(d, "t.py"), "w") as fh:
                fh.write(tst)
            r = subprocess.run([sys.executable, "-I", os.path.join(d, "t.py")], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, "mutant survived: %s -> %s" % (old, new))


if __name__ == "__main__":
    unittest.main()
