#!/usr/bin/env python3
"""MCP action: adapter answer, plan row, one SDC emitter, sdc_lint accepts exactly the plan's commands, exact_check layer."""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
for p in (HERE, os.path.join(HERE, 'adapters'), os.path.join(ROOT, 'tools/die_plan'), os.path.join(ROOT, 'tools/diecomp/constructs')):
    sys.path.insert(0, p)
import dieplan  # noqa: E402
import emit  # noqa: E402
import rows_autoloop_lane as R  # noqa: E402

DIE = dieplan.Die('QC', 'qc')


def request(construct='multicycle', ask=None, zw=1200.0):
    ev = {'wns_ps': -300, 'worst_path': ['u_bound.u_x.a[3]$_DFF_P_/CLK', 'u_bound.u_m/wd[7]']}
    if zw is not None:
        ev['x_zero_wire_ps'] = zw
    return {'id': 'r001', 'family': 'MACRO', 'construct': construct, 'ask': ask or {'access_cycles': 2}, 'evidence': ev,
            'bundle': {'name': 'u_bound.u_m.wd', 'bits': 8}, 'alternatives': []}


class Adapter(unittest.TestCase):
    def test_applied_form_a(self):
        r = dieplan.mcp_result(DIE, 't', request(), None, 833)
        self.assertEqual((r['status'], r['x_action']), ('APPLIED', 'mcp'))
        self.assertEqual(r['x_mcp']['from'], ['u_bound.u_x.a*'])
        self.assertEqual(r['x_mcp']['to'], ['u_bound.u_m/wd*'])
        self.assertEqual(r['lag'][0], {'scope': 'mcp:t:u_bound_u_m_wd', 'delta_cycles': 0, 'rate': 1, 'access_cycles': 2})

    def test_under_one_period_is_replacement_not_mcp(self):
        r = dieplan.mcp_result(DIE, 't', request(zw=439), None, 833)
        self.assertEqual(r['status'], 'REFUSED')
        self.assertIn('REPLACE-NOT-MCP', r['reason'])

    def test_zero_wire_from_records_and_unmeasured(self):
        rec = [{'start': 'u_bound.u_x.a[9]$_DFF_P_/QN', 'end': 'u_bound.u_m/wd[1]', 'data': 700.0, 'wire': 300.0}]
        self.assertEqual(dieplan.zero_wire_ps(request(zw=None), rec), 400.0)
        r = dieplan.mcp_result(DIE, 't', request(zw=None), None, 833)
        self.assertIn('ZERO-WIRE-UNMEASURED', r['reason'])


class RowAndSdc(unittest.TestCase):
    ENTRY = {'type': 't', 'scope': 'mcp:t:wd', 'delta_cycles': 0, 'rate': 1, 'access_cycles': 3, 'request': 't/0/r001',
             'generator_args': ['--die', 'QC', '--from', 'a*', '--to', 'b* u_m/wd*']}

    def test_row_adds_one_plan_key_and_is_idempotent(self):
        raw = {'partition_types': {'t': {}}}
        rep = R.apply(raw, [self.ENTRY])
        self.assertEqual(rep['types'], ['t'])
        self.assertEqual(raw['partition_types']['t']['mcp'], [{'name': 'wd', 'c': 3, 'from': ['a*'], 'to': ['b*', 'u_m/wd*']}])
        self.assertEqual(R.apply(raw, [self.ENTRY])['types'], [])

    def test_gen_phys_default_off(self):
        import gen_phys

        class P:
            types = {'t': {}}
        self.assertEqual(gen_phys.mcp_sdc_lines(P, 't'), [])
        P.types = {'t': {'mcp': [{'name': 'wd', 'c': 3, 'from': ['a*'], 'to': ['b*', 'u_m/wd*']}]}}
        self.assertEqual(gen_phys.mcp_sdc_lines(P, 't'), [
            'set_multicycle_path -setup 3 -from [get_cells {a*}] -to [get_cells {b*}]',
            'set_multicycle_path -hold 2 -from [get_cells {a*}] -to [get_cells {b*}]',
            'set_multicycle_path -setup 3 -from [get_cells {a*}] -to [get_pins {u_m/wd*}]',
            'set_multicycle_path -hold 2 -from [get_cells {a*}] -to [get_pins {u_m/wd*}]'])

    def test_whole_design_globs_refused(self):
        for bad in ('*', 'a b', 'a[0]'):
            with self.assertRaises(SystemExit):
                emit.mcp_path_lines({'c': 2, 'from': [bad], 'to': ['b*']})

    def test_sdc_lint_accepts_only_the_declared_lines(self):
        import sdc_lint
        lines = emit.mcp_path_lines({'c': 2, 'from': ['a*'], 'to': ['b*']})
        kw = dict(period_ps=833, insertion_ps=0, insertion_tol_ps=0, clock_ports=['clk'], inputs=[], outputs=[])

        def mcp_errors(text, decl):
            return [e for e in sdc_lint.lint(text, mcp_lines=decl, **kw) if 'mcp' in e or 'multicycle' in e]
        self.assertEqual(mcp_errors('\n'.join(lines), lines), [])
        self.assertTrue(mcp_errors('\n'.join(lines), None))                         # undeclared
        self.assertTrue(mcp_errors(lines[0], lines))                                # hold line missing
        self.assertTrue(mcp_errors('\n'.join(lines).replace('-setup 2', '-setup 3'), lines))   # hand edit

    def test_schema_key(self):
        import schema
        s = schema.SCHEMA['properties']['partition_types']['additionalProperties']['properties']['mcp']
        self.assertEqual(s['items']['required'], ['name', 'c', 'from', 'to'])


class ExactLayer(unittest.TestCase):
    def check(self, lint_verdict):
        import exact_check as X
        d = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__('shutil').rmtree(d, ignore_errors=True))
        stub = os.path.join(d, 'stub.py')
        old = X.run_bench

        def fake(ctx, name, argv, pass_re=None, fail_re=None, res=None):
            out = argv[argv.index('--out') + 1]
            os.makedirs(out, exist_ok=True)
            if lint_verdict:
                json.dump({'verdict': lint_verdict, 'reasons': [], 'coverage': [{'member': 'a', 'mutation': 'free:a',
                           'status': 'OBSERVED'}], 'mutations': [{'name': 'free:a', 'verdict': 'FAIL', 'log': stub}]},
                          open(os.path.join(out, 'mcp.json'), 'w'))
            return dict(name=name, verdict='PASS')
        X.run_bench = fake
        self.addCleanup(lambda: setattr(X, 'run_bench', old))

        class Ctx:
            exact = {'x_mcp': [{'name': 'wd', 'spec': 'x.json'}]}
            out = __import__('pathlib').Path(d)
        return X.mcp_layer(Ctx())

    def test_verdict_mapping(self):
        self.assertEqual(self.check('PASS')[0]['verdict'], 'PASS')
        self.assertEqual(self.check('REFUSED')[0]['verdict'], 'FAIL')
        self.assertEqual(self.check('CHECK-BLIND')[0]['verdict'], 'CHECK-BLIND')
        self.assertEqual(self.check(None)[0]['verdict'], 'CHECK-BLIND')


if __name__ == '__main__':
    unittest.main()
