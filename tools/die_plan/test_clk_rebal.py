#!/usr/bin/env python3
"""CLK-REBAL solver tests (stdlib): fixable skew, unfixable pair-sum, same-node pair, bounded latency, pair-skew gate, failing controls."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clk_rebal as c

def run(pairs, amax=150.0, ps=0, ports=True, r=1.0):
    sinks = {}
    return c.solve_level({k: (v[0], v[1], True, True) for k, v in pairs.items()}, sinks, 'inst', amax, -42.0, 0.0, ps, ports=ports, r=r)

class T(unittest.TestCase):
    def test_hold_fix_by_launch_delay(self):
        # A->B hold -57, setup 300: delaying A by 57+ fixes it; margin is bounded by min of both sides
        r = run({('A', 'B'): (300.0, -57.0)})
        self.assertGreaterEqual(r['M'], 59); self.assertGreater(r['x'].get('A', 0), 57)
    def test_pair_sum_unfixable(self):
        # setup -100 and hold -20: sum -120 < gate sum -42, no skew helps
        r = run({('A', 'B'): (-100.0, -20.0)})
        self.assertLess(r['M'], 0)
    def test_same_node_immune(self):
        r = run({('A', 'A'): (300.0, -10.0)})
        self.assertLess(r['M'], 0)
    def test_amax_bound(self):
        r = run({('A', 'B'): (300.0, -200.0)}, amax=100.0)
        self.assertLess(r['M'], 0)
        r2 = run({('A', 'B'): (300.0, -200.0)}, amax=500.0)
        self.assertGreater(r2['M'], 0)
    def test_cycle_conflict(self):
        # A->B wants A later, B->A (same pair reversed) wants B later: a loop with total slack deficit is infeasible
        r = run({('A', 'B'): (300.0, -80.0), ('B', 'A'): (300.0, -90.0)})
        self.assertLess(r['M'], 0)
    def test_ref_pair_never_worsened(self):
        # port -> B hold -30 can only be fixed by an EARLIER B (latencies >= 0): skew never touches it, never worsens it, and the
        # rest of the group is still solved (M* reflects the fixable pairs; the port pair is the reported residual)
        r = run({(None, 'B'): (300.0, -30.0), ('C', 'D'): (300.0, -20.0), ('B', 'D'): (300.0, 50.0)})
        self.assertGreater(r['M'], 0); self.assertEqual(r['x'].get('B', 0.0), 0.0); self.assertGreater(r['x'].get('C', 0.0), 20.0)
        # a healthy port pair (+40) may absorb delay of B only down to its floor
        r2 = run({(None, 'B'): (300.0, 40.0), ('B', 'C'): (300.0, -50.0)})
        self.assertAlmostEqual(r2['M'], -5.0, delta=0.5)
    def test_no_ports_ignores_port_pair(self):
        # a failing port pair caps M when ports are modelled; with ports excluded (boundary pad owns them) the internal pair is solved alone
        pr = {(None, 'B'): (300.0, 40.0), ('B', 'C'): (300.0, -50.0)}
        self.assertLess(run(pr, ports=True)['M'], 0)
        self.assertGreater(run(pr, ports=False)['M'], 0)
    def test_hold_extra_and_pin(self):
        # CR_HOLD_EXTRA demands more hold margin on pairs ending at a macro pin; CR_PIN keeps an instance at zero latency
        sinks = {'M': {'macro': True}}
        pairs = {('A', 'M'): (300.0, -20.0, True, True)}
        base = c.solve_level(pairs, sinks, 'inst', 50.0, -42.0, 0.0, 0)
        c.HOLD_EXTRA = 30.0
        try:
            ex = c.solve_level(pairs, sinks, 'inst', 50.0, -42.0, 0.0, 0)
            c.PIN_RE = '^A$'
            pinned = c.solve_level(pairs, sinks, 'inst', 50.0, -42.0, 0.0, 0)
        finally:
            c.HOLD_EXTRA = 0.0; c.PIN_RE = ''
        self.assertAlmostEqual(base['M'] - ex['M'], 30.0, delta=1.0)
        self.assertLess(pinned['M'], ex['M'])
    def test_async_pair_exempt_from_pair_skew_gate(self):
        # LEAF-GATE 12-05: pair_skew.tcl drops async RESETN pairs from the related-pair gate; the solver must not bound them either
        sinks = {'A': {'TT': (400.0, 400.0), 'FF': (300.0, 300.0)}, 'B': {'TT': (300.0, 300.0), 'FF': (200.0, 200.0)}}
        pairs = {('A', 'B'): (300.0, -100.0, True, True)}
        bound = c.solve_level(pairs, sinks, 'inst', 150.0, -42.0, 0.0, 80)
        c.ASYNC_PAIRS.add(('A', 'B'))
        try: free = c.solve_level(pairs, sinks, 'inst', 150.0, -42.0, 0.0, 80)
        finally: c.ASYNC_PAIRS.clear()
        self.assertGreater(free['M'], bound['M'])
    def test_macro_sinks_get_mode_macro(self):
        # 12-05: mode sinks skips isBlock instances, so a macro-only group raised OT_SINKLAT_EMPTY after a full CTS
        sinks = {'m': {'macro': True}, 'r': {'macro': False}}
        g = c.groups_from_plan(None, sinks, {'m': 60.0, 'r': 60.0})
        self.assertEqual({(x['mode'], x['sinks']) for x in g}, {('macro', '^(m)$'), ('sinks', '^(r)$')})
    def test_ratio(self):
        # TT delay cells slower: setup consumes r*d; A->B setup -10 hold 80 needs d>=-(−10+42+M)/r ... capture later (B), cheaper with r>1
        r1 = run({('A', 'B'): (-60.0, 90.0)}, r=1.0); r2 = run({('A', 'B'): (-60.0, 90.0)}, r=1.5)
        self.assertGreater(r2['M'], r1['M'])
    def test_cppr_credit_from_common_point(self):
        # LEAF-GATE 12-05: arr max-min at the deepest common clock cell is credited to the related-pair skew bound
        sinks = {'A': {'leaf': 'la', 'FF': (140.0, 100.0)}, 'B': {'leaf': 'lb', 'FF': (200.0, 160.0)}}
        c.CHAIN.clear(); c._ANC.clear()
        lo0, hi0 = c.pair_skew_bounds('A', 'B', sinks, 80.0)
        c.CHAIN['FF'] = {'la': ('mid', 41.0), 'lb': ('mid', 41.0), 'mid': ('root', 40.0), 'root': ('PORT', 38.0)}
        try:
            lo1, hi1 = c.pair_skew_bounds('A', 'B', sinks, 80.0)
            self.assertEqual(c.crpr('FF', 'la', 'lb'), 40.0)           # common point is 'mid', never the private leaves
            c.CHAIN['FF']['mid'] = ('root', None); c._ANC.clear()
            self.assertEqual(c.crpr('FF', 'la', 'lb'), 38.0)           # unmeasured common cell: shallower point, smaller credit
        finally:
            c.CHAIN.clear(); c._ANC.clear()
        self.assertEqual(hi0, 0.0); self.assertEqual(hi1, 20.0)         # hold damage 200 - 100 = 100 ps raw (outside 80), 60 credited (20 ps room)
        self.assertEqual(lo1, lo0 - 40.0)

    def test_pair_skew_binds_slack_rich_pair(self):
        # LEAF-GATE 12-05: a pair with rich slack on both sides still carries the pair-skew bound.  A->B (async, no skew bound of its own)
        # needs B 100+M ps later than A, A->C (hold) needs C M ps earlier than A; the slack-rich B->C pair allows only 80 ps between B and C
        sinks = {n: {'FF': (100.0, 100.0)} for n in 'ABC'}
        pairs = {('A', 'B'): (-142.0, 300.0, True, True), ('B', 'C'): (300.0, 300.0, True, True), ('A', 'C'): (300.0, 0.0, True, True)}
        c.ASYNC_PAIRS.clear(); c.ASYNC_PAIRS.add(('A', 'B'))
        try:
            free = c.solve_level(pairs, sinks, 'inst', 150.0, -42.0, 0.0, 0)
            gated = c.solve_level(pairs, sinks, 'inst', 150.0, -42.0, 0.0, 80.0)
        finally:
            c.ASYNC_PAIRS.clear()
        self.assertAlmostEqual(free['M'], 25.0, delta=0.5); self.assertAlmostEqual(gated['M'], -10.0, delta=0.5)

if __name__ == '__main__': unittest.main()
