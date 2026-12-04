"""AUTOLOOP S81 column adapter: a cut request on the col_h9 u_t0 hop reproduces the committed station-stage plan kit."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools/autoloop')]
import cutreq  # noqa: E402
import s81_col  # noqa: E402

REF = os.path.join(ROOT, 'results/arch/s81_station_stage_1203/col_h9_t0/col_h9_l4_lp_plan_kit_stg.sv')
TYPE = 'col_h9_r0_p4__t1__cl8ef405e8__pv91095415'


def request(reqs):
    return {'schema': cutreq.REQUEST_SCHEMA, 'die': 'S81', 'type': TYPE, 'plan': 'bd45c5abbeb0', 'iter': 0,
            'kit': {'host': 'epyc8', 'dir': '/k', 'stage': 'route', 'db': '/k/6_final.odb', 'db_sha': 'x', 'rt': 'x'},
            'clock': {'period_ps': 833, 'limit_ps': -42, 'propagated': True},
            'summary': {'wns_ps': -148.7, 'tns_ps': -1500.0, 'n_endpoints': 18,
                        'by_family': {'FF': 0, 'PORT': 0, 'MACRO': 18, 'LOOP': 0, 'RESET': 0, 'RESEAT': 0}},
            'requests': reqs}


def bundle(frm, to, bits=283):
    return {'name': frm, 'from': {'inst': frm, 'module': '', 'pin_or_port': ''},
            'to': {'inst': to, 'module': '', 'pin_or_port': ''}, 'bits': bits, 'rtl_hint': ''}


def one(rid, frm, to, family='MACRO'):
    return {'id': rid, 'family': family, 'construct': 'stage', 'bundle': bundle(frm, to),
            'evidence': {'wns_ps': -148.7, 'n_endpoints': 18, 'need_cycles': 2, 'path_um': 0, 'dist_um': 0, 'cells': 0,
                         'loop_k': None, 'loop_true': False, 'worst_path': [frm, to]},
            'ask': {'stages': 1}, 'alternatives': []}


NEEDS = [REF, os.path.join(ROOT, s81_col.PLAN % 'col_h9'), os.path.join(ROOT, 'tools/s81/static_return_calendar.py'),
         os.path.join(ROOT, 'results/arch/s81_dv_1016/frame_l4_cluster/compiler/col_h9_spec.json'),
         os.path.join(ROOT, 'results/rtl/dsrom_qelem_pq_20261006/closed_qs5f/receipt.json'),
         os.path.join(ROOT, 'rtl/dsrom_sys/s81_dv/land/dsfd_cfifo_crs4.sv')]


@unittest.skipUnless(all(os.path.exists(p) for p in NEEDS), 'frame generator inputs are not in this sparse checkout')
class Adapter(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='.autoloop_test_', dir=os.path.join(ROOT, 'results'))
        self.addCleanup(shutil.rmtree, self.d, True)

    def run_apply(self, reqs):
        rq = os.path.join(self.d, 'cut_request.json')
        cutreq.validate(request(reqs), cutreq.REQUEST_SCHEMA)
        json.dump(request(reqs), open(rq, 'w'))
        out = os.path.join(self.d, 'out')
        r = subprocess.run([sys.executable, os.path.join(HERE, 's81_col.py'), 'apply', '--request', rq, '--out', out,
                            '--no-lag-table'], capture_output=True, text=True)
        resp = json.load(open(os.path.join(out, 'cut_response.json'))) if r.returncode in (0, 3) else None
        return r, resp, out

    def test_instance_lookup(self):
        F, ins = s81_col.load_module(ROOT, 'col_h9', 'r0')
        self.assertEqual(s81_col.find_inst(ins, 'u_bound.u_u_r0_u_t0/xa[12]'), 'u_t0')
        self.assertEqual(s81_col.find_inst(ins, 'u_bound.u_u_r0_u_y_xa_1_0.u.o[3]$_DFF_P_'), 'u_y_xa_1_0')
        self.assertEqual(s81_col.station_of(F, ins, bundle('u_bound.u_u_r0_u_y_xa_1_0.u.o[3]', 'x'))[0], 'u_t0')
        self.assertIsNone(s81_col.find_inst(ins, 'u_bound.u_ist_frame_int_o0_0/q[802]'))

    def test_station_request_reproduces_the_committed_stage_file(self):
        r, resp, out = self.run_apply([one('r001', 'u_bound.u_u_r0_u_t0/xa[0]', 'u_bound.u_u_r0_u_y_xa_1_0.u.o[0]')])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(resp['results'][0]['status'], 'WIDENED')
        self.assertEqual(sorted(b['bits'] for b in resp['results'][0]['cut']['bundles']), [15, 266, 283, 536])
        body = lambda p: open(p).read().split('\n', 1)[1]          # first line names the --from path
        got = os.path.join(out, 'col_h9_l4_lp_plan_kit.sv')
        self.assertEqual(hashlib.sha256(body(got).encode()).hexdigest(), hashlib.sha256(body(REF).encode()).hexdigest())
        self.assertEqual([m['expect'] for m in resp['exact']['mutations']], ['FAIL'] * 3)
        self.assertEqual(resp['results'][0]['lag'][0]['delta_cycles'], 1)

    def test_unknown_start_and_other_constructs_are_refused_with_a_code(self):
        q2 = one('r002', 'u_bound.u_u_r0_u_t0/xa[0]', 'x', family='LOOP')
        q2['construct'], q2['ask'] = 'rate', {'rate': 2}
        r, resp, _ = self.run_apply([one('r001', 'u_bound.u_ist_frame_int_o0_0/q[1]', 'u_bound.u_ist_frame_int_o0_1/q[1]',
                                         family='FF'), q2])
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertEqual([x['status'] for x in resp['results']], ['REFUSED', 'REFUSED'])
        self.assertTrue(all(x['reason'].startswith('NO-GENERATOR-KNOB') for x in resp['results']))
        self.assertEqual(resp['outputs'], [])


@unittest.skipUnless(all(os.path.exists(p) for p in NEEDS), 'frame generator inputs are not in this sparse checkout')
class DieConsumerOption(unittest.TestCase):
    """--die-consumer is opt-in: without it the response is the former one; with it it names the die-level consumer and a
    mutant per word member"""
    setUp = Adapter.setUp

    def apply(self, *extra):
        rq = os.path.join(self.d, 'cut_request.json')
        json.dump(request([one('r001', 'u_bound.u_u_r0_u_t0/xa[0]', 'u_bound.u_u_r0_u_y_xa_1_0.u.o[0]')]), open(rq, 'w'))
        out = os.path.join(self.d, 'out')
        env = {k: v for k, v in os.environ.items() if k != 'OT_AUTOLOOP_S81_DIE_CONSUMER'}
        r = subprocess.run([sys.executable, os.path.join(HERE, 's81_col.py'), 'apply', '--request', rq, '--out', out,
                            '--no-lag-table'] + list(extra), capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return json.load(open(os.path.join(out, 'cut_response.json'))), out

    def test_option(self):
        off, _ = self.apply()
        self.assertFalse({'x_die_consumer', 'x_prepare', 'x_bench_out'} & set(off['exact']))
        self.assertEqual(len(off['exact']['mutations']), 3)
        on, out = self.apply('--die-consumer', 'physical/die_plan/s81/bind/asbuilt_b178_coll_pd7d.json')
        members = ['u_t0.cc', 'u_t0.xa', 'u_t0.xb', 'u_t0__payload.o']
        self.assertEqual(on['exact']['x_die_consumer']['members'], members)
        self.assertEqual([m['name'] for m in on['exact']['mutations'][3:]], ['drop-' + m for m in members])
        self.assertIn('MUT_DROP=' + ' '.join(members), on['exact']['x_prep'])
        lag = cutreq.load_lag(os.path.join(out, 'die_lag.json'), 'S81')
        self.assertEqual([(e['scope'], e['delta_cycles']) for e in lag['entries']], [('frame:col_h9:station:u_t0', 1)])
        for k in ('results', 'outputs', 'new_plan', 'rebuild'):
            self.assertEqual(on[k], off[k], k)
        # coverage honesty: the unobserved members are declared not exact, so exact_check cannot answer PASS
        self.assertIs(on['exact']['x_die_consumer']['exact'], False)
        self.assertEqual(on['exact']['x_die_consumer']['not_exact_members'], ['u_t0.cc', 'u_t0__payload.o'])
        self.assertEqual(on['exact']['x_unobserved'], s81_col.not_exact(members))
        text = ' '.join('%s %s' % (c['member'], c['consumer']) for c in on['exact']['x_unobserved'])
        for want in ('u_t0.cc die:element go pins', 'u_t0.cc die:BF f_prog', 'u_t0__payload.o die:as-built'):
            self.assertIn(want, text)


class ConsumerRow(unittest.TestCase):
    def test_row_marks_the_same_cells_not_exact_and_names_the_hand_steps(self):
        row = json.load(open(os.path.join(ROOT, 'physical/die_plan/s81/diecomp/consumer_frame_lag.row.json')))
        self.assertEqual(row['x_exact_status'], 'NOT-EXACT')
        self.assertEqual(row['x_not_exact'], s81_col.not_exact(['u_t0.cc', 'u_t0.xa', 'u_t0.xb', 'u_t0__payload.o']))
        self.assertTrue(os.path.isfile(os.path.join(ROOT, row['x_hand_steps'])), row['x_hand_steps'])

if __name__ == '__main__':
    unittest.main()
