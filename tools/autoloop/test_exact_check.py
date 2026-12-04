"""AUTOLOOP/EXACT: synthetic netlists for every family, each must-fail mutation, and the ways a check must refuse to pass."""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE]
import exact_check as C  # noqa: E402
import exact_netlist as N  # noqa: E402

FIX = os.path.join(HERE, 'fixtures')
FAMILIES = ('ff_stage', 'port_stage', 'macro_access2', 'reset_stage', 'loop_stage')
import exact_stage as ST  # noqa: E402


def have(fn, err):
    try:
        fn()
        return True
    except err:
        return False


# never a silent skip: a missing tool FAILS these tests unless the runner says so explicitly (OT_EXACT_ALLOW_SKIP=1)
ALLOW_SKIP = os.environ.get('OT_EXACT_ALLOW_SKIP') == '1'
YOSYS = have(C.find_yosys, C.CheckError) or not ALLOW_SKIP
SIM = (have(C.find_yosys, C.CheckError) and have(ST.find_verilator, ST.StageError)) or not ALLOW_SKIP


class Judge(unittest.TestCase):
    def test_exit_codes(self):
        self.assertEqual([C.judge(r, '') for r in (0, 1, 2, 75)], ['PASS', 'FAIL', 'ERROR', 'ERROR'])

    def test_regexes_and_a_run_that_never_finished_is_not_a_fail(self):
        a = dict(pass_re=r'^B PASS', fail_re=r'^B FAIL')
        self.assertEqual(C.judge(0, 'B PASS\n', **a), 'PASS')
        self.assertEqual(C.judge(0, 'B FAIL x\n', **a), 'FAIL')
        self.assertEqual(C.judge(1, 'BUILD_FAILED\n', **a), 'ERROR')

    def test_trace_compare(self):
        lag = {'s': dict(delta_cycles=1, rate=1, access_cycles=1), 'r': dict(delta_cycles=0, rate=2, access_cycles=1)}
        g = {'s': [(0, 1), (1, 2)], 'r': [(0, 5), (1, 6)]}
        ok = {'s': [(1, 1), (2, 2)], 'r': [(0, 5), (2, 6)]}
        self.assertEqual(C.compare_traces(g, ok, lag), [])
        for bad in ({'s': g['s'], 'r': ok['r']}, {'s': ok['s'], 'r': [(0, 5), (2, 6), (4, 6)]},
                    {'s': ok['s'], 'r': [(0, 6), (2, 5)]}, {'s': ok['s']}):
            self.assertTrue(C.compare_traces(g, bad, lag), bad)
        self.assertTrue(C.compare_traces({}, {}, lag))

    def test_json_delta(self):
        off = {'a': {'x': 3, 'y': 4}, 'h': 'p'}
        self.assertEqual(C.json_delta(off, {'a': {'x': 4, 'y': 4}, 'h': 'q'}, 'a/x', 1, 'h')[0], [])
        self.assertTrue(C.json_delta(off, off, 'a/x', 1)[0])
        self.assertTrue(C.json_delta(off, {'a': {'x': 4, 'y': 5}, 'h': 'p'}, 'a/x', 1)[0])
        self.assertTrue(C.json_delta(off, off, 'nothing', 1)[0])


@unittest.skipUnless(YOSYS, 'no yosys')
class Families(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='exact_test_')
        self.addCleanup(shutil.rmtree, self.d, True)

    def resp(self, fam):
        return json.load(open(os.path.join(FIX, fam, 'cut_response.json')))

    def run_check(self, resp, tag='x', only=None):
        p = os.path.join(self.d, tag + '.json')
        json.dump(resp, open(p, 'w'))
        return C.check(C.Ctx(p, os.path.join(self.d, tag), ROOT, 'local'), only)

    def test_every_family_passes_and_every_mutation_fails(self):
        for fam in FAMILIES:
            with self.subTest(fam):
                r = self.run_check(self.resp(fam), fam)
                self.assertEqual(r['verdict'], 'PASS', json.dumps(r['layers'], indent=1)[:3000])
                self.assertEqual({m['verdict'] for m in r['mutations']}, {'FAIL'})
                self.assertEqual({m['layer'] for m in r['mutations']}, {'structural', 'consumers', 'bench'})
        names = lambda f: ' '.join(m['name'] for m in self.run_check(self.resp(f), f + 'n')['mutations'])
        self.assertIn('flip-multicycle-hold', names('macro_access2'))
        self.assertIn('drop-cotravelling-stream', names('ff_stage'))

    def test_partial_netlist_is_refused_by_structure_alone(self):
        for fam in FAMILIES:
            with self.subTest(fam):
                r = self.resp(fam)
                r['exact']['x_structural']['netlist_on'] = dict(yosys=dict(files=['tools/autoloop/fixtures/%s/bad.sv' % fam], top='t'))
                res = self.run_check(r, fam, ['structural'])
                self.assertEqual(res['layers']['structural']['verdict'], 'FAIL')

    def test_lag_without_consumer_identity_or_table(self):
        base = self.resp('ff_stage')
        r = copy.deepcopy(base); r['exact']['x_consumers'] = []
        res = self.run_check(r, 'c')
        self.assertEqual(res['verdict'], 'FAIL')
        self.assertIn('NO-CONSUMER', str(res['layers']['consumers']))
        r = copy.deepcopy(base); del r['exact']['x_identity']
        self.assertIn('NO-OFF-IDENTITY', str(self.run_check(r, 'i')['layers']['off_identity']))
        r = copy.deepcopy(base); r['results'][0]['lag'][0]['delta_cycles'] = 2
        res = self.run_check(r, 't')
        self.assertEqual(res['layers']['lag_table']['verdict'], 'FAIL')
        self.assertEqual(res['verdict'], 'FAIL')
        r = copy.deepcopy(base); del r['exact']['x_structural']
        self.assertEqual(self.run_check(r, 's')['verdict'], 'FAIL')

    def test_blind_mutation_is_check_blind_and_broken_mutation_is_not_a_fail(self):
        base = self.resp('port_stage')
        r = copy.deepcopy(base)
        r['exact']['mutations'].append(dict(name='harmless', argv=r['exact']['bench_on'], expect='FAIL'))
        self.assertEqual(self.run_check(r, 'b')['verdict'], 'CHECK-BLIND')
        r = copy.deepcopy(base)
        r['exact']['mutations'].append(dict(name='crash', argv=['{python}', '-c', 'import sys; sys.exit(3)'], expect='FAIL'))
        res = self.run_check(r, 'e')
        self.assertEqual((res['verdict'], res['mutation_errors']), ('FAIL', ['crash']))
        r = copy.deepcopy(base); r['exact']['mutations'] = []
        self.assertEqual(self.run_check(r, 'n')['verdict'], 'FAIL')

    def test_declared_unobserved_cells_are_never_pass(self):
        sys.path.insert(0, os.path.join(HERE, 'adapters'))
        import s81_col
        r = self.resp('ff_stage')
        r['exact']['x_unobserved'] = s81_col.not_exact(['u_t0.cc', 'u_t0.xa', 'u_t0__payload.o'])
        out = self.run_check(r, 'u')
        self.assertEqual({v['verdict'] for v in out['layers'].values()}, {'PASS'})      # everything that ran passes
        self.assertEqual(out['verdict'], 'CHECK-BLIND')                                # and still it is not a PASS
        self.assertEqual(len(out['unobserved']), 4)
        self.assertFalse([u for u in out['unobserved'] if 'u_t0.xa' in u])

    def test_verdicts_are_never_overwritten_and_cli(self):
        p = os.path.join(FIX, 'ff_stage', 'cut_response.json')
        out = os.path.join(self.d, 'o')
        for _ in range(2):
            r = subprocess.run([sys.executable, os.path.join(HERE, 'exact_check.py'), '--response', p, '--out', out,
                                '--runner', 'local'], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(json.load(open(os.path.join(out, 'exact.1.json')))['verdict'], 'PASS')


class Evidence(unittest.TestCase):
    """adopted runs: refused unless the inputs equal ours and the run finished; never judged from a partial log"""

    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='exact_ev_')
        self.addCleanup(shutil.rmtree, self.d, True)
        def p(n, t):
            f = os.path.join(self.d, n)
            with open(f, 'w') as h:
                h.write(t)
            if not n.endswith('.log'):
                os.utime(f, (1000, 1000))                    # inputs older than the log that read them
            return f
        self.p = p
        resp = dict(schema='autoloop.cut_response.v1', die='SYN', type='t', iter=0, results=[], exact={})
        self.resp = p('r.json', json.dumps(resp))
        self.mine = p('mine.sv', 'module a; endmodule\n')
        self.theirs = p('theirs.sv', 'module a; endmodule\n')
        self.log = p('b.log', 'B PASS\nDONE exit 0\n')

    def ctx(self, **over):
        ev = dict(response_sha=C.sha(self.resp), inputs=[dict(theirs=self.theirs, mine=self.mine)],
                  runs={'off': dict(log=self.log, done_re='^DONE')})
        ev.update(over)
        e = self.p('e.json', json.dumps(ev))
        return C.Ctx(self.resp, os.path.join(self.d, 'o'), self.d, None, evidence=e)

    def verdict(self, **over):
        return C.run_bench(self.ctx(**over), 'off', [], r'^B PASS', r'^B FAIL')['verdict']

    def test_adopt_and_refuse(self):
        self.assertEqual(self.verdict(), 'PASS')
        self.assertEqual(self.verdict(runs={}), 'ERROR')
        self.assertEqual(self.verdict(inputs=[]), 'ERROR')
        self.assertEqual(self.verdict(runs={'off': dict(log=self.log, done_re='^NEVER')}), 'ERROR')
        self.p('theirs.sv', 'module b; endmodule\n')
        os.utime(self.theirs, (1, 1))
        self.assertEqual(self.verdict(), 'ERROR')

    def test_input_newer_than_log_and_other_response(self):
        os.utime(self.log, (1, 1))
        self.assertEqual(self.verdict(), 'ERROR')
        with self.assertRaises(C.CheckError):
            self.ctx(response_sha='0')

    def test_path_map_rewrites_directories_only(self):
        a = self.p('a.args', '+DIR=/their/vec +T=1')
        b = self.p('b.args', '+DIR=/mine/vec +T=1')
        c = self.p('c.args', '+DIR=/mine/vec +T=2')
        pm = [['/their/vec', '/mine/vec']]
        self.assertEqual(self.verdict(inputs=[dict(theirs=a, mine=b)], path_map=pm), 'PASS')
        self.assertEqual(self.verdict(inputs=[dict(theirs=a, mine=c)], path_map=pm), 'ERROR')

    def test_blind_adopted_mutant_is_check_blind_even_without_a_netlist_proof(self):
        lag = dict(scope='t|s', delta_cycles=1, rate=1, access_cycles=1)
        self.p('lag.json', json.dumps(dict(schema='autoloop.lag.v1', entries=[dict(lag, type='t')])))
        resp = dict(schema='autoloop.cut_response.v1', die='SYN', type='t', iter=0, x_asbuilt=dict(leaf_internal='synthetic: no die'),
                    results=[dict(id='r1', status='APPLIED', lag=[lag], cut=dict(bundles=[dict(name='u_s.dv')]))],
                    exact=dict(bench_off=['x'], bench_on=['x'], lag_table='lag.json',
                               mutations=[dict(name='skew', argv=['x'], expect='FAIL', x_covers=[dict(member=r'dv$', consumer='.')])],
                               x_verdict=dict(pass_re=r'^B PASS', fail_re=r'^B FAIL')))
        self.resp = self.p('r.json', json.dumps(resp))
        run = dict(log=self.log, done_re='^DONE')
        out = C.check(self.ctx(runs={'off': run, 'on': run, 'skew': run}))
        self.assertEqual(out['verdict'], 'CHECK-BLIND', out['layers'])
        self.assertEqual(out['layers']['structural']['verdict'], 'FAIL')
        self.assertEqual([(c['member'], c['status']) for c in out['coverage']], [('u_s.dv', 'UNOBSERVED')])

    def test_json_inputs_ignore_only_the_named_keys(self):
        a = self.p('a.json', json.dumps(dict(x=1, spec='/p/a')))
        b = self.p('b.json', json.dumps(dict(x=1, spec='/q/b')))
        c = self.p('c.json', json.dumps(dict(x=2, spec='/p/a')))
        self.assertEqual(self.verdict(inputs=[dict(theirs=a, mine=b, json_ignore='^spec')]), 'PASS')
        self.assertEqual(self.verdict(inputs=[dict(theirs=a, mine=c, json_ignore='^spec')]), 'ERROR')


CORE = '''module score(input wire ck, input wire rst_n, input wire v, input wire [3:0] a, input wire [3:0] b,
             output reg y_v, output reg [3:0] y, output wire busy);
    reg v1; reg [3:0] acc;
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin v1 <= 1'b0; y_v <= 1'b0; acc <= 4'd0; y <= 4'd0; end
        else begin v1 <= v; y_v <= v1; y <= acc; if (v) acc <= acc + (a ^ b) + %s; end
    assign busy = y_v;
endmodule
'''
CORE_BB = '''(* blackbox *) module score(input wire ck, input wire rst_n, input wire v, input wire [3:0] a, input wire [3:0] b,
             output wire y_v, output wire [3:0] y, output wire busy); endmodule
'''
LEAF = '''module sleaf #(parameter integer IN_STAGES = 2) (input wire ck, input wire rst_n, input wire v, input wire [3:0] a,
        input wire [3:0] b, output wire y_v, output wire [3:0] y, output wire rd_v, output wire busy);
    reg [8:0] ir [0:IN_STAGES-1]; reg [IN_STAGES-1:0] rdq; reg rv; integer j;
    always @(posedge ck) begin ir[0] <= {v, a, b}; for (j = 1; j < IN_STAGES; j = j + 1) ir[j] <= ir[j-1]; end
    always @(posedge ck or negedge rst_n) if (!rst_n) begin rv <= 1'b0; rdq <= {IN_STAGES{1'b0}}; end
        else begin rv <= v; rdq <= {rdq, rv}; end
    wire [8:0] ic = ir[IN_STAGES-1];
    wire c_busy;
    score u_core (.ck(ck), .rst_n(rst_n), .v(ic[8]), .a(ic[7:4]), .b(%s), .y_v(y_v), .y(y), .busy(c_busy));
    assign rd_v = rv;
    assign busy = rv | (|rdq) | c_busy;
endmodule
'''
PART = '''module part(input wire clk, input wire rst_n, input wire v, input wire [3:0] a, input wire [3:0] b, input wire st,
            output wire [5:0] o);
    wire w_y_v; wire [3:0] w_y; wire w_rd_v; wire w_busy;
    sleaf %su_red (.ck(clk), .rst_n(rst_n), .v(v), .a(a), .b(b), .y_v(w_y_v), .y(w_y), .rd_v(w_rd_v), .busy(w_busy));
    ot_dp_st #(.W(5)) u_ist (.clk(clk), .d({%s}), .q(o));
    su u_su (.ck(clk), .red_v(w_rd_v), .red_busy(w_busy));
endmodule
'''
WORD = 'w_y_v, w_y[3:0]'


@unittest.skipUnless(SIM, 'OT_EXACT_ALLOW_SKIP=1 and no yosys / verilator')
class InStage(unittest.TestCase):
    """an in-partition register stage set by a leaf parameter: structure (core black-boxed), bound netlist, lock-step"""

    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='exact_is_')
        self.addCleanup(shutil.rmtree, self.d, True)

    def put(self, name, text):
        p = os.path.join(self.d, name)
        with open(p, 'w') as f:
            f.write(text)
        return p

    def run_check(self, tag='x', core='4\'d0', leaf_b='ic[3:0]', word=WORD, on_word=None, delta=1, consumer=True,
                  covers=('u_ist', 'u_su'), local=True, cal_delta=1, ignores_b=False):
        sim = CORE % core
        if ignores_b:
            sim = sim.replace('(a ^ b)', 'a')
        lag = dict(scope='syn:red', delta_cycles=delta, rate=1, access_cycles=1)
        cfg = dict(top='sleaf', files=[self.put('leaf.sv', LEAF % leaf_b)], core_bb=[self.put('bb.v', CORE_BB)],
                   core_sim=[self.put('core.sv', sim)], param='IN_STAGES', off=2, on=3, instances=['u_red'],
                   outputs=dict(y_v='syn:red', y='syn:red', rd_v=0, busy=dict(cover='syn:red')),
                   bound_off=self.put('off.sv', PART % ('', word)),
                   bound_on=self.put('on.sv', PART % ('#(.IN_STAGES(3)) ', on_word or word)),
                   local_consumers={'u_su': 'idle term only'} if local else {},
                   stim=dict(cycles=600, warm=40))
        ex = dict(x_instage=cfg, lag_table=self.put('lag.json', json.dumps(dict(schema='autoloop.lag.v1',
                  entries=[dict(lag, type='syn')]))))
        if consumer:
            self.put('cal_off.json', json.dumps(dict(red=10, other=3)))
            self.put('cal_on.json', json.dumps(dict(red=10 + cal_delta, other=3)))
            ex['x_consumers'] = [dict(scope='.*', type='json_delta', off=os.path.join(self.d, 'cal_off.json'),
                                      on=os.path.join(self.d, 'cal_on.json'), keys='red', covers=list(covers))]
        resp = dict(schema='autoloop.cut_response.v1', die='SYN', type='syn', iter=0, x_asbuilt=dict(leaf_internal='synthetic: stage inside the leaf'),
                    results=[dict(id='r1', status='APPLIED', lag=[lag], cut=dict(bundles=[]))], exact=ex)
        p = self.put(tag + '.json', json.dumps(resp))
        return C.check(C.Ctx(p, os.path.join(self.d, 'out_' + tag), self.d, 'local'))

    def why(self, r):
        return json.dumps(dict(errors=r['errors'], layers=r['layers'], un=r['unobserved'],
                               muts=[(m['name'], m['verdict'], m.get('tail')) for m in r['mutations']]))[:4000]

    def test_pass_needs_every_cell_observed(self):
        r = self.run_check()
        self.assertEqual(r['verdict'], 'PASS', self.why(r))
        names = {m['name'] for m in r['mutations'] if m['layer'] == 'bench'}
        self.assertTrue({'member-not-staged:u_core.v', 'member-not-staged:u_core.a', 'member-not-staged:u_core.b',
                         'stage-count-off-by-one', 'stale-lag-table'} <= names, names)
        self.assertTrue(any(n.startswith('cover-not-extended:rdq') for n in names), names)
        self.assertEqual({m['verdict'] for m in r['mutations']}, {'FAIL'}, self.why(r))
        self.assertEqual({c['status'] for c in r['coverage']}, {'OBSERVED'})
        self.assertTrue(any(c['consumer'] == 'die:u_ist' for c in r['coverage']))

    def test_member_not_staged_in_the_candidate(self):
        r = self.run_check(leaf_b='b')                       # b bypasses the added stage
        self.assertEqual(r['verdict'], 'FAIL', self.why(r))
        self.assertEqual(r['layers']['structural']['verdict'], 'FAIL')

    def test_stale_lag_entry_and_consumer_not_updated(self):
        r = self.run_check('l', delta=2)
        self.assertEqual(r['verdict'], 'FAIL')
        self.assertIn('stale lag table', str(r['errors']))
        r = self.run_check('c', cal_delta=0)
        self.assertEqual(r['verdict'], 'FAIL', self.why(r))
        self.assertEqual(r['layers']['consumers']['verdict'], 'FAIL')
        self.assertTrue(any(u.endswith('die:u_ist') for u in r['unobserved']))

    def test_no_consumer_or_uncovering_consumer(self):
        r = self.run_check('n', consumer=False)
        self.assertEqual(r['verdict'], 'FAIL', self.why(r))
        self.assertIn('NO-CONSUMER', str(r['layers']['consumers']))
        r = self.run_check('u', covers=('u_ist',))
        self.assertEqual(r['verdict'], 'CHECK-BLIND', self.why(r))
        self.assertTrue(all(u.endswith('die:u_su') for u in r['unobserved']), r['unobserved'])

    def test_partial_word_mixed_lag_and_other_bound_edits(self):
        r = self.run_check('p', word='st, w_y_v, w_y[2:0]')
        self.assertIn('PARTIAL-WORD', str(r['layers']['boundary']), self.why(r))
        self.assertEqual(r['verdict'], 'FAIL')
        self.assertIn('MIXED-LAG', str(self.run_check('m', local=False)['layers']['boundary']))
        self.assertIn('BOUND-DIFF', str(self.run_check('d', on_word='w_y[3:0], w_y_v')['layers']['boundary']))

    def test_member_the_core_cannot_show_is_check_blind(self):
        r = self.run_check('i', ignores_b=True)
        self.assertEqual(r['verdict'], 'CHECK-BLIND', self.why(r))
        self.assertIn('member-not-staged:u_core.b', r['blind'])
        self.assertTrue(any('u_core.b' in u and 'lock-step' in u for u in r['unobserved']), r['unobserved'])


BB = '''(* blackbox *) module elem(input wire clk, input wire [3:0] x, input wire [3:0] p, output wire [3:0] r); endmodule
'''
TOP = '''module t(input wire clk, input wire [3:0] x, input wire [3:0] p, output wire [3:0] r);
    reg [3:0] a, b%s;
    always @(posedge clk) begin a <= x; b <= p; %s end
    elem u_e(.clk(clk), .x(%s), .p(%s), .r(r));
endmodule
'''


@unittest.skipUnless(YOSYS, 'no yosys')
class HardBlock(unittest.TestCase):
    """the S81 column in small: a word and its payload twin travel to one hard element; its return moves with it"""

    @classmethod
    def setUpClass(cls):
        cls.d = tempfile.mkdtemp(prefix='exact_bb_')
        cls.nl = {}
        open(os.path.join(cls.d, 'bb.v'), 'w').write(BB)
        for k, v in dict(off=('', '', 'a', 'b'), full=(', as, bs', 'as <= a; bs <= b;', 'as', 'bs'),
                         word_only=(', as', 'as <= a;', 'as', 'b')).items():
            f = os.path.join(cls.d, k + '.sv')
            open(f, 'w').write(TOP % v)
            ctx = type('X', (), {'path': lambda self, s: __import__('pathlib').Path(s)})()
            outj = os.path.join(cls.d, k + '.json')
            s = C.yosys_script(ctx, dict(files=[f], lib=[os.path.join(cls.d, 'bb.v')], top='t'), outj, None)
            subprocess.run([C.find_yosys(), '-q', '-p', '; '.join(s.strip().split('\n'))], check=True)
            cls.nl[k] = outj

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.d, True)

    def prove(self, on, nodes, k=1):
        lags = {'t|elem': dict(delta_cycles=k, rate=1, access_cycles=1)}
        return C.prove_structural(self.nl['off'], self.nl[on], dict(nodes=nodes), lags)

    def test_full_cut(self):
        res, muts = self.prove('full', [dict(scope='t|elem', match=r'^u_e$|^r\[')])
        self.assertEqual(res['verdict'], 'PASS', res['errors'])
        self.assertTrue(muts and all(m['verdict'] == 'FAIL' for m in muts), muts)
        self.assertTrue(any('drop-cotravelling-stream' in m['name'] for m in muts))

    def test_coverage_matrix_and_an_unobserved_cell(self):
        lags = {'t|elem': dict(delta_cycles=1, rate=1, access_cycles=1)}
        spec = dict(nodes=[dict(scope='t|elem', match=r'^u_e$|^r\[')])
        resp = dict(results=[dict(id='r1', status='APPLIED', lag=[dict(scope='t|elem')], cut=dict(bundles=[dict(name='as'), dict(name='bs')]))])
        resp['results'][0]['cut']['bundles'] = [dict(name='as'), dict(name='bs'), dict(name='ghost')]
        cover = {}
        res, _ = C.prove_structural(self.nl['off'], self.nl['full'], spec, lags, resp, cover)
        self.assertEqual(res['verdict'], 'PASS', res['errors'])
        cells = C.COV.finish(cover['cells'], cover['members'], lags, [], [], [], [], {})
        st = {(c['member'], c['consumer']): c['status'] for c in cells}
        self.assertEqual(st[('as', 'block:elem')], 'OBSERVED')
        self.assertEqual(st[('bs', 'block:elem')], 'OBSERVED')
        self.assertEqual(st[('ghost', '*')], 'UNOBSERVED')

    def test_payload_left_behind(self):
        res, _ = self.prove('word_only', [dict(scope='t|elem', match=r'^u_e$|^r\[')])
        self.assertEqual(res['verdict'], 'FAIL')

    def test_block_or_return_not_declared(self):
        self.assertEqual(self.prove('full', [dict(scope='t|elem', match=r'^u_e$')])[0]['verdict'], 'FAIL')
        self.assertEqual(self.prove('full', [dict(scope='t|elem', match=r'^r\[')])[0]['verdict'], 'FAIL')
        self.assertEqual(self.prove('full', [dict(scope='t|elem', match=r'^u_e$|^r\[')], k=2)[0]['verdict'], 'FAIL')


class DSU(unittest.TestCase):
    def test_offsets(self):
        d = N.DSU()
        self.assertIsNone(d.eq('a', 'b', 1))
        self.assertIsNone(d.eq('b', 'c', 2))
        self.assertIsNone(d.eq('a', 'c', 3))
        self.assertEqual(d.eq('c', 'a', 0), -3)


if __name__ == '__main__':
    unittest.main()
