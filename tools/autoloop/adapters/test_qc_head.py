"""AUTOLOOP QC / HEAD adapters on a two-instance miniature die plan."""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools/autoloop'), os.path.join(ROOT, 'tools/die_plan')]
import cutreq  # noqa: E402
import dieplan  # noqa: E402
import head  # noqa: E402
import qc  # noqa: E402
import rows_autoloop_lane as R  # noqa: E402


def bus(name, d):
    return {'name': name, 'dir': d, 'width': 17, 'kind': 'data', 'face': 'N', 'layers': ['M5'], 'window_um': [1, 2]}


def plan():
    rs = {'u_lpad_b_i.r[%d][%d]' % (r, b): [10.0 * r, 1.0 * b] for r in (0, 1, 2) for b in (0, 1)}
    rs.update({'u_lpad_b_i.q[%d]' % b: [40.0, 1.0 * b] for b in (0, 1)})
    o = [100, 100]
    types = {'src': {'outline_um': o, 'buses': [bus('y_o', 'out')], 'ft_slots': []},
             'slx': {'outline_um': o, 'buses': [bus('b_i', 'in')], 'ft_slots': [], 'relay_sites': rs},
             'cbn_q00__x': {'outline_um': o, 'buses': [bus('b_i', 'in')], 'ft_slots': [], 'relay_sites': {}}}
    parts = [{'name': n, 'type': t, 'origin_um': [0, 0]} for n, t in (('s0', 'src'), ('s1', 'src'), ('d0', 'slx'), ('d1', 'slx'), ('c0', 'cbn_q00__x'))]
    ports, lanes = [], []
    for i, (s, d) in enumerate((('s0', 'd0'), ('s1', 'd1'), ('s0', 'c0'))):
        lid = 'l%d' % i
        ports.append({'id': lid + '__0', 'src': {'part': s, 'bus': 'y_o'}, 'dst': {'part': d, 'bus': 'b_i'}, 'width': 17, 'kind': 'data'})
        lanes.append({'id': lid, 'ports': [lid + '__0'], 'fixed_cycles': 4 + (i == 1)})
    p = {'name': 'mini', 'partition_types': types, 'partitions': parts, 'ports': ports, 'lanes': lanes,
         'clock': {'core_input_lockup': {'no_latch': [], 'latch_except_hb4': {'m': {'n_a': 2}},
                                         'latch_except_hb4_by_type': {'cbn_q00__x': {'m': {'n_b': 3}}}}},
         'latency': {}, 'die': {'name': 'mini', 'outline_um': [2000, 2000], 'reach_um': 405, 'period_ps': 833}}
    import gen as G
    import schema as S
    p['latency']['lanes'] = G.latency_table(S.Plan(p))
    return p


def request(die, tn, reqs):
    fam = {f: sum(r['family'] == f for r in reqs) for f in cutreq.FAMILIES}
    return {'schema': cutreq.REQUEST_SCHEMA, 'die': die, 'type': tn, 'plan': 'x', 'iter': 0,
            'kit': {'host': 'h', 'dir': '/k', 'stage': 'cts', 'db': '/k/x.odb', 'db_sha': 'x', 'rt': 'x'},
            'clock': {'period_ps': 833, 'limit_ps': -42, 'propagated': True},
            'summary': {'wns_ps': -300.0, 'tns_ps': -900.0, 'n_endpoints': len(reqs), 'by_family': fam}, 'requests': reqs}


def one(rid, frm, to, family='FF', construct='stage', ask=None, loop=False):
    end = lambda s: {'inst': s, 'module': '', 'pin_or_port': ''}
    return {'id': rid, 'family': family, 'construct': construct,
            'bundle': {'name': rid, 'from': end(frm), 'to': end(to), 'bits': 17, 'rtl_hint': ''},
            'evidence': {'wns_ps': -300.0, 'n_endpoints': 1, 'need_cycles': 2, 'path_um': 0, 'dist_um': 0, 'cells': 0,
                         'loop_k': None, 'loop_true': loop, 'worst_path': [frm, to]},
            'ask': ask or {'stages': 1}, 'alternatives': []}


PADHOP = ('u_bound.u_lpad_b_i.r[1][0]$_DFF_P_', 'u_bound.u_lpad_b_i.r[2][0]$_DFF_P_')


class QcHead(unittest.TestCase):
    def setUp(self):
        prev = os.environ.get('AUTOLOOP_CB16')              # no CB16 consumer: a fleet host's wave config is not an input
        os.environ['AUTOLOOP_CB16'] = 'off'
        self.addCleanup(lambda: os.environ.pop('AUTOLOOP_CB16') if prev is None else os.environ.__setitem__('AUTOLOOP_CB16', prev))
        self.d = tempfile.mkdtemp(prefix='alqh_')
        self.addCleanup(shutil.rmtree, self.d, True)
        self.pp = os.path.join(self.d, 'plan.json')
        json.dump(plan(), open(self.pp, 'w'), indent=1)

    def apply(self, die, tn, reqs):
        r = request(die.name, tn, reqs)
        cutreq.validate(r, cutreq.REQUEST_SCHEMA)
        return dieplan.run_apply(die, r, json.load(open(self.pp)), self.pp, os.path.join(self.d, 'out'), ROOT, False)

    def test_lane_stage_all_instances_and_seat_shift(self):
        for die in (qc.DIE, head.DIE):
            resp = self.apply(die, 'slx', [one('r001', *PADHOP)])
            self.assertEqual(resp['results'][0]['status'], 'WIDENED')
            self.assertEqual(resp['results'][0]['x_lanes'], ['l0', 'l1'])
            new = json.load(open(resp['new_plan']))
            old = json.load(open(self.pp))
            for i, d in (('l0', 1), ('l1', 1), ('l2', 0)):
                self.assertEqual(new['latency']['lanes'][i]['cycles'] - old['latency']['lanes'][i]['cycles'], d, i)
            rs = new['partition_types']['slx']['relay_sites']
            self.assertNotIn('u_lpad_b_i.r[2][0]', rs)
            self.assertEqual(rs['u_lpad_b_i.r[3][0]'], [20.0, 0.0])
            self.assertEqual(rs['u_lpad_b_i.r[1][0]'], [10.0, 0.0])
            self.assertEqual(sorted(resp['results'][0]['x_abs']['lane_min_cycles']), ['l0', 'l1'])
            again = copy.deepcopy(new)
            rep = R.apply(again, json.load(open(resp['exact']['lag_table']))['entries'])
            self.assertEqual(again, new)
            self.assertTrue(rep['skipped'])

    def test_paths_that_leave_or_precede_the_pad_are_not_lane_stages(self):
        leave = one('r1', 'u_bound.u_lpad_b_i.q[0]$_DFF_P_', 'u_bound.u_u_core_rank.q')             # pad -> internal rank
        land = one('r2', '', 'u_bound.u_cland_b_i/u_ring.sd_c', family='PORT', ask={'stages': 1, 'side': 'in'})
        land['bundle']['from']['pin_or_port'] = 'b_i'                                             # port -> landing ring
        binp = one('r3', 'u_bound.u_bin_b_i/q[0]', 'u_bound.u_ist_x_0/q')                          # boundary flop -> station
        for q in (leave, land, binp):
            self.assertIsNone(dieplan.find_pad(q), q['id'])
        got = self.apply(qc.DIE, 'slx', [leave, land, binp])['results']
        self.assertEqual({x['status'] for x in got}, {'REFUSED'})
        self.assertTrue(all(x['reason'].startswith('NO-GENERATOR-KNOB') for x in got))
        self.assertEqual(dieplan.find_pad(one('r4', 'u_bound.u_bin_b_i/q[0]', 'u_bound.u_lpad_b_i.r[0][0]')), ('b_i', -1))

    def test_in_partition_paths_get_the_leaf_consumer_or_closure_answer(self):
        bound = ('module slx (input wire clk);\n    wire [7:0] b_i_q;\n'
                 '    ot_dp_dly #(.W(8), .D(3)) u_lpad_b_i (.clk(clk), .d(b_i), .q(b_i_q));\n'
                 '    qfd_dv_s5_red2p1_leaf u_u_red (\n        .ck(clk), .l_out(b_i_q[3:0]));\n'
                 '    vrd u_u_crl (.ck(clk), .d(b_i_q));\n    assign z = ~b_i_q;\nendmodule\n')
        raw = json.load(open(self.pp))
        ir = one('r1', 'u_bound.u_u_red.ir', 'u_bound.u_u_red.ic')
        os.environ['AUTOLOOP_LEAF_BIND'] = os.path.join(self.d, 'nobind')
        self.addCleanup(os.environ.pop, 'AUTOLOOP_LEAF_BIND', None)
        got = dieplan.in_partition(qc.DIE, raw, 'slx', ir, bound)
        self.assertEqual(got['status'], 'REFUSED')
        self.assertIn('IN_STAGES 2 -> 3', got['reason'])
        self.assertTrue(got['reason'].startswith('NO-CONSUMER'))
        pad = one('r2', 'u_bound.u_lpad_b_i.q[0]', 'u_bound.u_u_crl.q')
        got = dieplan.in_partition(qc.DIE, raw, 'slx', pad, bound)
        self.assertTrue(got['reason'].startswith('INEXACT-AS-ASKED'), got)
        self.assertIn('b_i', got['widen_to'])
        self.assertIsNone(dieplan.in_partition(qc.DIE, raw, 'slx', one('r3', *PADHOP), bound))

    def test_whole_array_bundle_takes_the_rank_of_the_worst_path(self):
        q = one('r1', 'u_bound.u_lpad_b_i.r', 'u_bound.u_lpad_b_i.r')
        q['bundle']['from']['pin_or_port'], q['bundle']['to']['pin_or_port'] = 'QN', 'D'
        q['evidence']['worst_path'] = ['u_bound.u_lpad_b_i.r[1][443]$_DFF_P_/CLK']
        self.assertEqual(dieplan.find_pad(q), ('b_i', 1))

    def test_lock_file_is_written_with_the_lag_table(self):
        root = os.path.join(self.d, 'root')
        os.makedirs(root)
        r = request('QC', 'slx', [one('r1', *PADHOP)])
        dieplan.run_apply(qc.DIE, r, json.load(open(self.pp)), self.pp, os.path.join(self.d, 'o2'), root, True)
        base = os.path.join(root, 'physical/die_plan/qwen_compute')
        self.assertEqual(sorted(os.listdir(base)), ['autoloop_lag.json', 'die_lock.json'])

    def test_refusals(self):
        resp = self.apply(qc.DIE, 'cbn_q00__x', [one('r1', *PADHOP)])
        self.assertTrue(resp['results'][0]['reason'].startswith('NO-CONSUMER'))
        resp = self.apply(qc.DIE, 'slx', [one('r1', 'u_bound.u_core.a', 'u_bound.u_core.b'),
                                          one('r2', *PADHOP, family='LOOP', loop=True),
                                          one('r3', 'u_bound.u_rrl_1', 'u_bound.u_x', family='RESET', construct='reset',
                                              ask={'reset_stages': 1})])
        self.assertEqual([x['reason'].split(':')[0] for x in resp['results']],
                         ['NO-GENERATOR-KNOB', 'LOOP-NEEDS-RATE', 'NO-GENERATOR-KNOB'])
        self.assertEqual(resp['outputs'], [])
        q = one('r4', *PADHOP, ask={'stages': 1, 'x_outside_loop': True})
        self.assertTrue(self.apply(qc.DIE, 'slx', [q])['results'][0]['reason'].startswith('NO-GENERATOR-KNOB'))

    def test_latch_form_is_zero_cycles(self):
        resp = self.apply(qc.DIE, 'cbn_q00__x', [one('r1', 'u_bound.u_lk_nk_u_t_0_0_n_b/q[1]$_DLATCH_N_', 'u_bound.u_t00', family='MACRO')])
        self.assertEqual(resp['results'][0]['lag'][0]['delta_cycles'], 0)
        new = json.load(open(resp['new_plan']))
        c = new['clock']['core_input_lockup']
        self.assertEqual(c['no_latch'], ['cbn_q00__x'])
        self.assertEqual(sorted(c['latch_except_hb4_by_type']['cbn_q00__x']['m']), ['n_a', 'n_b'])
        self.assertTrue(all(v == 0 for m in c['latch_except_hb4_by_type']['cbn_q00__x'].values() for v in m.values()))
        self.assertEqual(new['latency'], json.load(open(self.pp))['latency'])

    def test_empty_table_is_byte_identical(self):
        out = os.path.join(self.d, 'o.json')
        R.main([self.pp, out, os.path.join(self.d, 'r.json'), '--die', 'QC', '--lag', os.path.join(self.d, 'none.json')])
        self.assertEqual(open(self.pp, 'rb').read(), open(out, 'rb').read())

    @unittest.skipUnless(shutil.which('iverilog'), 'no iverilog')
    def test_generated_benches_pass_and_mutations_fail(self):
        for die, tn, req in ((qc.DIE, 'slx', one('r1', *PADHOP)),
                             (qc.DIE, 'cbn_q00__x', one('r1', 'u_bound.u_lk_nk_u_t_0_0_n_b/q', 'u_bound.u_t00', family='MACRO'))):
            ex = self.apply(die, tn, [req])['exact']
            run = lambda argv: subprocess.run([sys.executable] + argv[1:], cwd=ROOT, capture_output=True, text=True)
            for k in ('bench_off', 'bench_on'):
                r = run(ex[k])
                self.assertEqual(r.returncode, 0, k + r.stdout + r.stderr)
            for m in ex['mutations']:
                r = run(m['argv'])
                self.assertEqual(r.returncode, 1, m['name'] + r.stdout + r.stderr)


if __name__ == '__main__':
    unittest.main()
