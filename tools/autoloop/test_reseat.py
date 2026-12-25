"""AUTOLOOP/ACT-RESEAT: pad-chain re-seat solver, adapter answer, plan row and exact_reseat checks."""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(HERE, 'adapters'), os.path.join(ROOT, 'tools/die_plan')]
import dieplan  # noqa: E402
import dieplan_rebuild as RB  # noqa: E402
import exact_reseat as X  # noqa: E402
import qc  # noqa: E402
import reseat as RS  # noqa: E402
import rows_autoloop_lane as R  # noqa: E402

CORE = {'inst': 'u_t', 'module': 'm', 'origin_um': [300, 100], 'outline_um': [400, 800]}
ROW = os.path.join(ROOT, 'tools/die_plan/rows_autoloop_lane.py')


def plan(detour=True):
    # port on the N face at x=900; q at (100, 500); the core sits between; rank 0 / 1 on opposite sides of it
    rs = {}
    for b in range(4):
        mid = ([(720.0, 950.0 + b), (720.0, 500.0 + b), (270.0, 500.0 + b)] if detour else
               [(700.0, 950.0 + b), (400.0, 950.0 + b), (150.0, 900.0 + b)])
        for k, p in enumerate(mid):
            rs['u_lpad_b_i.r[%d][%d]' % (k, b)] = list(p)
        rs['u_lpad_b_i.q[%d]' % b] = [100.0, 500.0 + b] if detour else [100.0, 700.0 + b]
    t = {'outline_um': [1000, 1000], 'relay_sites': rs, 'hard_cores': [dict(CORE)],
         'buses': [{'name': 'b_i', 'dir': 'in', 'face': 'N', 'window_um': [880, 920]}]}
    return {'partition_types': {'t1': t}, 'partitions': [], 'ports': [], 'lanes': []}


def request(construct='reseat', frm='u_bound.u_lpad_b_i.r', to='u_bound.u_lpad_b_i.r'):
    e = {'wns_ps': -250.0, 'x_data_ps': 1000.0, 'x_wire_ps': 400.0, 'x_buf_ps': 500.0, 'path_um': 1500.0}
    return {'id': 'r001', 'family': 'FF', 'construct': construct, 'ask': {}, 'alternatives': [], 'evidence': e,
            'bundle': {'name': 'x', 'bits': 4, 'from': {'inst': frm, 'pin_or_port': 'QN'}, 'to': {'inst': to, 'pin_or_port': 'D'}}}


class Solve(unittest.TestCase):
    def test_route_goes_round_the_core(self):
        d, _ = RS.route((720, 500), (270, 500), RS.cores(plan()['partition_types']['t1']), [1000, 1000])
        self.assertGreater(d, 1000)                     # manhattan 450

    def test_solve_shortens_and_is_legal(self):
        t = plan()['partition_types']['t1']
        r = RS.solve(t, 'b_i')
        self.assertLess(r['new_max_leg_um'], r['old_max_leg_um'])
        self.assertEqual(r['over_reach_after'], 0)
        rects = RS.cores(t)
        for k, v in r['sites'].items():
            self.assertIn('.r[', k)                     # q never moves
            self.assertTrue(RS.legal(v, rects, t['outline_um']))
        self.assertEqual(len({tuple(v) for v in r['sites'].values()}), len(r['sites']))

    def test_within_reach_moves_nothing(self):
        self.assertEqual(RS.solve(plan(False)['partition_types']['t1'], 'b_i')['sites'], {})

    def test_adapter_answer(self):
        k, info = dieplan.decide(qc.DIE, plan(), 't1', request())
        self.assertEqual((k, info[0]), ('reseat', 'b_i'))
        k, r = dieplan.decide(qc.DIE, plan(False), 't1', request())
        self.assertEqual(k, 'refuse')
        self.assertTrue(r['reason'].startswith('NO-GENERATOR-KNOB'))
        k, r = dieplan.decide(qc.DIE, plan(), 't1', request(frm='u_a.q', to='u_b.d'))
        self.assertIn('only input pad chains', r['reason'])

    def test_stage_ask_needs_opt_in(self):
        old = os.environ.pop('AUTOLOOP_RESEAT', None)
        try:
            self.assertFalse(dieplan.reseat_first(request('stage')))
            os.environ['AUTOLOOP_RESEAT'] = '1'
            self.assertTrue(dieplan.reseat_first(request('stage')))
        finally:
            os.environ.pop('AUTOLOOP_RESEAT', None)
            if old:
                os.environ['AUTOLOOP_RESEAT'] = old


class Row(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d)

    def run_row(self, raw, entries):
        p = lambda n: os.path.join(self.d, n)
        open(p('in.json'), 'w').write(json.dumps(raw))
        json.dump({'schema': 'autoloop.lag.v1', 'die': 'QC', 'entries': entries}, open(p('lag.json'), 'w'))
        r = subprocess.run([sys.executable, '-B', ROW, p('in.json'), p('out.json'), p('rep.json'), '--die', 'QC', '--lag', p('lag.json')],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stderr)
        return open(p('in.json'), 'rb').read(), open(p('out.json'), 'rb').read()

    def test_off_is_byte_identical_and_on_moves_seats_only(self):
        a, b = self.run_row(plan(), [])
        self.assertEqual(a, b)
        e = [{'type': 't1', 'scope': 'reseat:t1:b_i', 'delta_cycles': 0, 'rate': 1, 'access_cycles': 1, 'request': 't1/0/r001'}]
        a, b = self.run_row(plan(), e)
        res = X.check_geometry(json.loads(a), json.loads(b), ['t1'])
        self.assertEqual(res['verdict'], 'PASS', res)
        self.assertEqual(sorted(m['name'] for m in res['mutations']),
                         ['seat-in-core-keepout', 'seat-key-deleted', 'seat-outside-outline', 'unrelated-plan-edit'])
        self.assertTrue(all(m['verdict'] == 'FAIL' for m in res['mutations']))
        a, b = self.run_row(plan(False), e)
        self.assertEqual(a, b)                          # nothing over reach: skipped

    def test_row_refuses_cycles(self):
        with self.assertRaises(R.RowError):
            R.apply(plan(), [{'type': 't1', 'scope': 'reseat:t1:b_i', 'delta_cycles': 1, 'rate': 1, 'access_cycles': 1, 'request': 'k'}])


class Hook(unittest.TestCase):
    def layers(self, action, extra_edit):
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d)
        on = plan()
        RS.apply_sites(on, 't1', 'b_i')
        if extra_edit:
            on['clock'] = {'x': 1}
        for n, v in (('off', plan()), ('on', on)):
            open(os.path.join(d, n), 'w').write(json.dumps(v))

        class Ctx:
            resp = {'x_action': action} if action else {}
            exact = {'x_reseat': {'plan_off': 'off', 'plan_on': 'on', 'types': ['t1']}}

            def path(self, s):
                return Path(d) / s
        return {n: r['verdict'] for n, r, _ in X.layers(Ctx())}

    def test_reseat_only_is_pending_until_netlists(self):
        self.assertEqual(self.layers('reseat', False), {'reseat_geometry': 'PASS', 'reseat_netlist': 'PENDING'})
        self.assertEqual(self.layers('reseat', True)['reseat_geometry'], 'FAIL')

    def test_mixed_response_judges_the_seats_alone(self):
        self.assertEqual(self.layers(None, True), {'reseat_geometry': 'PASS'})


class Launcher(unittest.TestCase):
    def test_seat_solver_is_staged_with_the_row(self):
        cfg = {'work_root': '/w', 'dies': {'qwen_compute': {'src': '/s', 'plan': '/s/p.json', 'event': 'e',
                                                            'kit_rtl': {'asbuilt': '/s/a.json'}}}}
        resp = {'die': 'QC', 'type': 'cbn_q00__x', 'iter': 0, 'rebuild': {'types': ['cbn_q00__x']}, 'exact': {'x_reseat': {'types': ['cbn_q00__x']}}}
        ch = RB.make_chain(resp, '/l/lag.json', 'a' * 64, cfg, 'h', '/rt')
        self.assertIn(RB.RESEAT_LIB, ch['stage'][1])
        ch = RB.make_chain(dict(resp, exact={}), '/l/lag.json', 'a' * 64, cfg, 'h', '/rt')
        self.assertIn(RB.RESEAT_LIB, ch['stage'][1])    # accumulated lag tables carry earlier re-seats


class Exact(unittest.TestCase):
    NET = ('module leaf(input a, output y); INVx1 u0 (.A(a), .Y(y)); endmodule\n'
           'module top(input clk, input a, output y); wire n; leaf u1 (.a(a), .y(n)); BUFx2 u2 (.A(n), .Y(y)); endmodule\n')

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d)

    def w(self, name, text):
        p = os.path.join(self.d, name)
        open(p, 'w').write(text)
        return p

    def test_netlist_identity_ignores_comments_and_catches_changes(self):
        a = self.w('a.sv', self.NET)
        b = self.w('b.sv', '// header with another plan sha\n' + self.NET.replace('; ', ';\n   '))
        r = X.check_netlist([a], [b], 'top')
        self.assertEqual(r['verdict'], 'PASS', r)
        self.assertEqual({m['verdict'] for m in r['mutations']}, {'FAIL'})
        self.assertEqual(len(r['mutations']), 2)
        for old, new in (('BUFx2', 'BUFx4'), ('.A(n)', '.A(a)'), ('input clk, ', '')):
            c = self.w('c.sv', self.NET.replace(old, new))
            self.assertEqual(X.check_netlist([a], [c], 'top')['verdict'], 'FAIL', old)

    def test_geometry_rejects_bad_seats(self):
        on = plan()
        RS.apply_sites(on, 't1', 'b_i')
        for bad in ([1200.0, 10.0], [500.0, 500.0]):
            m = copy.deepcopy(on)
            m['partition_types']['t1']['relay_sites']['u_lpad_b_i.r[0][0]'] = bad
            self.assertEqual(X.check_geometry(plan(), m, ['t1'])['verdict'], 'FAIL')
        self.assertEqual(X.check_geometry(plan(), plan(), ['t1'])['verdict'], 'FAIL')    # option ignored


if __name__ == '__main__':
    unittest.main()
