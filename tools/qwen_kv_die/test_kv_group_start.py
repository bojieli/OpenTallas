"""kv_group_start: start shift, H0 and windows of the 32 PC groups.  Each limit is broken by one step and must stop with the group's name."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.qwen_kv_die import kv_group_start as GS

RUN, PV, SS = 639, 1359, dict(WS=131, WN=70, ES=126, EN=66)
CHAIN = (7, 6, 3, 2, 1, 0, 5, 4)                # order in which the start word visits the groups of a stack
# lane table n30t4 (2026-12-25): shift and V request minus shift per group, traced by hand before the tool existed
SHIFT = dict(WS=[26, 29, 35, 31, -38, -37, 7, 5], WN=[-33, -38, -38, -38, -98, -93, -56, -59],
             ES=[17, 23, 23, 17, -44, -43, -1, -4], EN=[-36, -41, -41, -41, -101, -95, -59, -62])
V_LESS_SHIFT = dict(WS=[95, 115, 145, 163, 108, 143, 202, 221], WN=[178, 196, 225, 239, 180, 209, 273, 296],
                    ES=[106, 140, 153, 188, 134, 159, 196, 228], EN=[183, 214, 233, 261, 203, 225, 276, 307])


def vals():
    """lane values that give the traced table (go 0)"""
    out = {}
    for st in GS.STACKS:
        for i in range(8):
            s = SHIFT[st][i]
            v = V_LESS_SHIFT[st][i] + s - (16 if st[0] == 'E' else 0) - i % 2
            out[f'{st}_{i}'] = dict(go=0, k=s + 429 + 314 - RUN - 3 - SS[st], v=v, vport='x')
    return out


def doc(**kw):
    return dict(dict(kgo=429, vgo=1827, stack_start=dict(SS), pc_stages={g: [3, 3] for g in GS.GROUPS}), **kw)


def bus(chain=CHAIN, vreq=(9, 9)):
    """a lane table with one lane length per port: hroot 5, chain hop 2, qi 40, kreq 9, vreq as given"""
    land = []

    def add(sink, port, src, n):
        land.append(dict(sink=sink, members=[dict(sink_port=port, source=src, landed_stages=n)]))
    for st in GS.STACKS:
        add(f'kvs_hroot_{st}', 'i_ctl', 'kvs_attn.o', 5)
        for n, i in enumerate(chain):
            add(f'slg_{st}_{i}', 'i_ctl', f'slg_{st}_{chain[n - 1]}.o_dn' if n else f'kvs_hroot_{st}.o', 2)
            add(f'astk_{st}__u_strip_u_strip_g_ep_{i}__u_ep', 'qi', 'q', 40)
            add(f'slg_{st}_{i}', 'kreq', 'k', 9)
            add(f'slg_{st}_{i}', 'vreq', f'vport_{st}_{i // 2}.o_valid', vreq[0])
            add(f'slg_{st}_{i}', 'vreq', f'vport_{st}_{i // 2}.o_row', vreq[1])
    return dict(landing=land)


AGES = dict(vport={f'vport_{s}_{k}': dict(WP=80, DQ=20) for s in GS.STACKS for k in range(4)})


class Rebase(unittest.TestCase):
    """a longer QC layer moves the attention run in the layer: the roots follow, shifts and windows stay"""
    def later(self, by):
        return {g: dict(x) for g, x in vals().items()}, RUN + by

    def test_same_run_changes_nothing(self):
        d = doc(run=RUN)
        self.assertIs(GS.rebase(d, RUN), d)

    def test_roots_follow_the_run(self):
        v, run = self.later(2806)
        d = GS.rebase(doc(run=RUN), run)
        self.assertEqual((d['kgo'], d['vgo'], d['moved']), (429 + 2806, 1827 + 2806, 2806))
        self.assertEqual(GS.solve(d, v, run, 335, {8192: PV}), GS.solve(doc(), vals(), RUN, 335, {8192: PV}))

    def test_propose_writes_the_run(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as td:
            b, a, o = (Path(td) / x for x in ('b.json', 'a.json', 'o.json'))
            b.write_text('{}')
            a.write_text('{}')
            argv = ['x', 'propose', str(b), str(a), '--run', str(RUN), '--stack-start', ','.join(f'{k}={v}' for k, v in SS.items()), '--from', 'test',
                    '--pv-start', str(PV), '--vgo', '1827', '--out', str(o)]
            with mock.patch('sys.argv', argv), mock.patch.object(GS, 'lane_values', lambda *_: vals()), mock.patch('builtins.print'):
                GS.main()
            self.assertEqual(json.loads(o.read_text())['run'], RUN)

    def test_without_its_run_the_file_is_not_moved_and_stops(self):
        v, run = self.later(2806)
        with self.assertRaises(ValueError):
            GS.solve(GS.rebase(doc(), run), v, run, 335, {8192: PV})


class Windows(unittest.TestCase):
    def stops(self, text, d=None, v=None, lead=335, pv=None):
        with self.assertRaises(ValueError) as e:
            GS.solve(d or doc(), v or vals(), RUN, lead, pv or {8192: PV})
        self.assertIn(text, str(e.exception))
        return str(e.exception)

    def test_traced_table(self):
        r = GS.solve(doc(), vals(), RUN, 335, {T: PV for T in (1, 8192)})
        for g in GS.GROUPS:
            s = SHIFT[g[:2]][int(g[3])]
            self.assertEqual((r[g]['shift'], r[g]['h0_front'], r[g]['h0_landing'], r[g]['ld'], r[g]['rc']), (s, 211 + s, 214 + s, 10, 4))
            self.assertEqual(r[g]['v_request'], [V_LESS_SHIFT[g[:2]][int(g[3])] + 169] * 2)
        self.assertEqual(min(x['v_spare'][0] for x in r.values()), 21)
        self.assertEqual(min(x['v_spare'][1] for x in r.values()), 15)

    def test_v_window_both_ends(self):
        GS.solve(doc(vgo=1827 + 11), vals(), RUN, 335, {8192: PV})
        self.assertIn('WS_0', self.stops('first V request', doc(vgo=1827 + 12)))
        GS.solve(doc(vgo=1827 - 5), vals(), RUN, 335, {8192: PV})
        self.assertIn('EN_7', self.stops('first V request', doc(vgo=1827 - 6)))

    def test_context_decides_pv_start(self):
        # without a fixed start a short context asks up to 495 cycles earlier
        m = self.stops('contexts fail (1..1)', pv={1: PV - 495, 8192: PV})
        self.assertIn('first V request -231..264', m)

    def test_k_window(self):
        s = {g: SHIFT[g[:2]][int(g[3])] for g in GS.GROUPS}
        GS.solve(doc(shift=dict(s, WN_3=s['WN_3'] + 4)), vals(), RUN, 335, {8192: PV})
        self.assertIn('WN_3', self.stops('first K request 309', doc(shift=dict(s, WN_3=s['WN_3'] + 5))))
        GS.solve(doc(shift=dict(s, WN_3=s['WN_3'] - 3)), vals(), RUN, 335, {8192: PV})
        self.stops('first K request 318', doc(shift=dict(s, WN_3=s['WN_3'] - 4)))
        self.stops('32 groups', doc(shift=dict(WN_3=0)))

    def test_kgo_to_vgo(self):
        for gap, stop in ((GS.KV_GAP_MIN - 1, True), (GS.KV_GAP_MIN, False)):
            with self.assertRaises(ValueError) as e:              # so early a vgo misses the V windows as well
                GS.solve(doc(vgo=429 + gap), vals(), RUN, 335, {8192: PV})
            self.assertEqual('benched from 1000' in str(e.exception), stop)

    def test_shift_top_and_lead(self):
        self.assertIn('WS_2', self.stops('shift 36 above 35', doc(kgo=428)))
        GS.solve(doc(), vals(), RUN, 333, {8192: PV})
        self.assertIn('EN_4', self.stops('needs ctrl_go 333 before kgo, compiled 332', lead=332))

    def test_pc_stages(self):
        p = {g: [3, 3] for g in GS.GROUPS}
        self.stops('ES_5: PC bus stages [3, 4]', doc(pc_stages=dict(p, ES_5=[3, 4])))
        self.stops('ES_5: PC bus stages None', doc(pc_stages={g: x for g, x in p.items() if g != 'ES_5'}))

    def test_propose(self):
        self.assertEqual(GS.propose(vals(), SS, RUN, PV), (429, 1830))
        v = vals()
        v['EN_7']['v'] += 17
        with self.assertRaises(ValueError):
            GS.propose(v, SS, RUN, PV)


class Compiler(unittest.TestCase):
    def test_pc_number_follows_group_order(self):
        # strip order 4 5 0 1 2 3 6 7: PC 0..3 belong to group 4, not to group 0
        from tools.qwen_kv_die import kv_static_programme as C
        m = C.pc_start_shift(GS.solve(doc(), vals(), RUN, 335, {8192: PV}))
        for s, st in enumerate(GS.STACKS):
            self.assertEqual([m[32 * s + p] for p in range(32)], [SHIFT[st][g] for g in (4, 5, 0, 1, 2, 3, 6, 7) for _ in range(4)])
        self.assertEqual(set(C.pc_start_shift(None).values()), {0})


class Lanes(unittest.TestCase):
    def test_chain_position(self):
        r = GS.lane_values(bus(), AGES)
        for n, i in enumerate(CHAIN):
            self.assertEqual(r[f'ES_{i}'], dict(go=5 + 2 * (n + 1), vport=f'vport_ES_{i // 2}', v=109, k=49))

    def test_refused_tables(self):
        with self.assertRaisesRegex(ValueError, 'different length'):
            GS.lane_values(bus(vreq=(9, 10)), AGES)
        for sink, port in (('astk_ES__u_strip_u_strip_g_ep_3__u_ep', 'qi'), ('slg_ES_3', 'kreq')):      # one bit range on another lane
            b = bus()
            b['landing'].append(dict(sink=sink, members=[dict(sink_port=port, source='other', landed_stages=41)]))
            with self.assertRaisesRegex(ValueError, f'{sink}.{port}: lanes of different length'):
                GS.lane_values(b, AGES)
        b = bus()
        b['landing'] = [x for x in b['landing'] if x['sink'] != 'slg_WN_4' or x['members'][0]['sink_port'] != 'kreq']
        with self.assertRaisesRegex(ValueError, 'slg_WN_4.kreq'):
            GS.lane_values(b, AGES)

    def test_file_belongs_to_table(self):
        with tempfile.TemporaryDirectory() as t:
            b, f = Path(t) / 'b.json', Path(t) / 'f.json'
            b.write_text(json.dumps(bus()))
            d = doc(schema=GS.SCHEMA, stack_start_from='bench', bus_groups_sha256=hashlib.sha256(b.read_bytes()).hexdigest())
            f.write_text(json.dumps(d))
            GS.load(f, b)
            for k in ('schema', 'stack_start_from', 'bus_groups_sha256', 'vgo'):
                f.write_text(json.dumps({x: y for x, y in d.items() if x != k}))
                with self.assertRaises(ValueError):
                    GS.load(f, b)
            f.write_text(json.dumps(d))
            b.write_text(json.dumps(bus(vreq=(8, 8))))
            with self.assertRaisesRegex(ValueError, 'made for bus groups'):
                GS.load(f, b)


class HbmRound(unittest.TestCase):
    """read command PC -> PHY -> data at the core pins, over the landed lanes"""
    def lanes(self, there=6, back=5, slow=10, drop=None):
        L = []
        for st in GS.STACKS:
            for i in range(32):
                pc, phy = f'kvpc_{st}_{i}', f'phy_{st}.u_sub.u_s{i // 4}'
                L.append(dict(sink=phy, members=[dict(source=pc + '.pc__po', sink_port=f'po{i % 4}', landed_stages=there)]))
                if pc != drop:
                    L.append(dict(sink=pc, members=[dict(source=f'{phy}.pi{i % 4}', sink_port='pc__pi', landed_stages=slow if i == 9 else back)]))
        return dict(landing=L)

    def test_slow_channels_need_early_reads(self):
        with self.assertRaisesRegex(ValueError, r'128 PCs: kvpc_WS_0: HBM data 40\.\.40 .* allowed 32\.\.39'):
            GS.hbm_round(self.lanes())
        r = GS.hbm_round(self.lanes(), early=10)
        self.assertEqual((len(r), r['kvpc_EN_9'], r['kvpc_EN_8']), (128, 45, 40))

    def test_limits(self):
        GS.hbm_round(self.lanes(slow=14), early=10)                      # 49 = 42 + 10 - 3
        GS.hbm_round(self.lanes(there=1, back=2, slow=2), early=10)      # 32 = 29 + 3
        for bad in (dict(slow=15), dict(there=1, back=2, slow=1), dict(drop='kvpc_ES_3')):
            with self.assertRaisesRegex(ValueError, 'HBM round trip, '):
                GS.hbm_round(self.lanes(**bad), early=10)
        with self.assertRaisesRegex(ValueError, 'HBM round trip, 4 PCs'):
            GS.hbm_round(self.lanes(slow=14), early=10, phy_regs=1)

    def test_lead_has_to_grow(self):
        from tools.qwen_kv_die import kv_static_programme as P
        self.assertEqual((P.hbm_early('', 335), P.hbm_early('10', 345), P.hbm_early('10', P.CTRL_LEAD_MIN + 10)), (0, 10, 10))
        for raw, lead in (('10', P.CTRL_LEAD_MIN + 9), ('-1', 345)):
            with self.assertRaisesRegex(ValueError, 'OT_KV_HBM_EARLY'):
                P.hbm_early(raw, lead)

    def test_compile_uses_its_early_reads(self):
        from unittest import mock
        from tools.qwen_kv_die import kv_static_programme as P
        slow = self.lanes(slow=14)                                       # 49: only with reads 10 early
        with mock.patch.multiple(P, HBM_EARLY=10, HBM_PHY_REGS=0):
            self.assertEqual(P.group_lead(dict(kgo=429, ctrl_go=84)), 335)
            self.assertEqual(max(P.hbm_rounds(slow).values()), 49)
        for early, regs in ((9, 0), (10, 1)):
            with mock.patch.multiple(P, HBM_EARLY=early, HBM_PHY_REGS=regs), self.assertRaisesRegex(ValueError, 'HBM data'):
                P.hbm_rounds(slow)
        with mock.patch.object(P, 'HBM_EARLY', 0):
            self.assertEqual(P.group_lead(dict(kgo=429, ctrl_go=94)), 335)


if __name__ == '__main__':
    unittest.main()
