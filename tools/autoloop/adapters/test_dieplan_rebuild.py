"""AUTOLOOP rebuild launcher: argv construction, refusals, chain order (no ssh, no systemd)."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import types
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dieplan_rebuild as B  # noqa: E402

SRC = '/s/snap'
CFG = {'work_root': '/w/default', 'dies': {'qwen_compute': {'src': SRC, 'event': 'ev1', 'work_root': '/w/qc',
       'plan': SRC + '/physical/die_plan/qwen_compute/plan_of_record/p.json', 'kit_rtl': {'asbuilt': SRC + '/a/asbuilt.json'}}}}
RESP = {'die': 'QC', 'type': 'cbx_q10__cl89936551_h', 'iter': 0, 'outputs': [{}], 'rebuild': {'types': ['cbx_q10__cl89936551_h']}}


def chain(resp=RESP, state='/a'):
    return B.make_chain(resp, state + '/rebuild_lag/lag.json', 'ab' * 32, CFG, 'epyc13', '/rt/abc', '/root')


class Rebuild(unittest.TestCase):
    def test_argv(self):
        c = chain()
        self.assertEqual(c['kit_dir'], '/w/qc/qwen_compute/ev1/private/AUTOLOOP/'
                         'cbx_q10__cl89936551_h_i0_abababab/gen/cbx_q10__cl89936551_h')
        self.assertEqual(c['gate'][c['gate'].index('--hosts') + 1], 'epyc13')
        remote = c['gate'][-1]
        for want in ('--base physical/die_plan/qwen_compute/plan_of_record/p.json', '--asbuilt a/asbuilt.json',
                     '--types cbx_q10__cl89936551_h', '--keep-fork', 'rows_autoloop_lane.py::{in} {out} {report} --die QC --lag'):
            self.assertIn(want, remote)
        self.assertTrue(os.path.isfile(B.ROW))
        spec = c['specs'][0]['argv']
        self.assertEqual(spec[3:6], ['private-spec', 'qwen_compute', 'cbx_q10__cl89936551_h'])
        self.assertEqual(spec[spec.index('--goal') + 1], 'route')
        self.assertEqual(spec[spec.index('--lane') + 1], 'AUTOLOOP')
        self.assertNotIn('--hosts', spec)
        self.assertEqual(c, chain())                                       # deterministic = idempotent names

    def test_gate_job_declares_every_path_it_names(self):
        """ot-run's isolation rule: every host path in the command words lies under --dir or a --stage path"""
        g = chain()['gate']
        i = g.index('--')
        roots = [g[j + 1] for j, w in enumerate(g[:i]) if w in ('--dir', '--stage')]
        words = []
        for w in g[i + 1:]:
            words += [w] + w.split()
        named = [p for w in words for p in re.findall(r"(?<![\w$}])/(?:s|rt|root|w)/[\w./-]*[\w]", w)]
        self.assertTrue(named)
        self.assertEqual([p for p in named if not any(p == r or p.startswith(r + '/') for r in roots)], [])

    def test_lockup_construct_composes_powered_views_and_rechecks_the_bound_rtl(self):
        d = tempfile.mkdtemp(prefix='alrb_')
        self.addCleanup(shutil.rmtree, d, True)
        resp = dict(RESP, results=[{'lag': [{'scope': 'latch:cbx_q10__cl89936551_h'}]}])
        c = chain(resp, d)
        remote = c['gate'][-1]
        self.assertLess(remote.index('rows_qc_pgtop_views.py'), remote.index('rows_autoloop_lane.py'))
        self.assertIn('exact_lockup.py', ' '.join(c['rebound'][-1]))
        staged = [c['gate'][i + 1] for i, a in enumerate(c['gate']) if a == '--stage']
        self.assertIn('/srv/opentallas-scratch2/claude/qc-views-pgtop-1203', staged)      # ot-run isolation: declared
        self.assertIn('--no-spill', c['gate'])                                            # tree and kit stay on one host
        self.assertIn('/gate/bind/rtl/cbx_q10__cl89936551_h.sv', ' '.join(c['rebound'][-1]))
        self.assertEqual(chain(state=d)['rebound'], [])
        seen, posts = [], []

        def run(argv, **kw):
            seen.append(argv)
            if argv[0] == 'ssh' and argv[-1].startswith('cat '):
                return types.SimpleNamespace(returncode=0, stdout=json.dumps({'verdict': 'READY', 'plan': {'path': '/g/p.json'}}))
            return types.SimpleNamespace(returncode=1 if 'exact_lockup.py' in ' '.join(argv) and 'rebound' in argv else 0, stdout='')
        c['state'] = d
        self.assertEqual(B.run_chain(c, run, lambda *a: posts.append(a)), 1)
        self.assertFalse([a for a in seen if 'private-spec' in a])
        self.assertIn('rebound', open(os.path.join(d, 'FAILED')).read())

    def test_later_iterations_keep_the_earlier_stages(self):
        d = tempfile.mkdtemp(prefix='alrb_')
        self.addCleanup(shutil.rmtree, d, True)
        e = lambda i: {'type': 't', 'scope': 'lane:t:b', 'request': 't/%d/r' % i}
        cur, tab = os.path.join(d, 'lag.json'), os.path.join(d, 'tab.json')
        json.dump({'entries': [e(1)]}, open(cur, 'w'))
        json.dump({'entries': [e(0), e(1), dict(e(0), type='u')]}, open(tab, 'w'))
        self.assertEqual(B.accumulated(cur, tab, 't')['entries'], [e(0), e(1)])
        self.assertEqual(B.accumulated(cur, os.path.join(d, 'none'), 't')['entries'], [e(1)])

    def test_place_follows_the_fork_disk_floor(self):
        s2 = lambda avail: ('/srv/opentallas-scratch2', 7393.0, float(avail))
        small = ('/srv/opentallas-scratch3', 457.0, 260.0)
        self.assertEqual(B.pick_place({'a': [s2(217)], 'b': [s2(232), small]}), ('b', '/srv/opentallas-scratch3'))
        self.assertIsNone(B.pick_place({'a': [s2(369)]}))                          # 369 - 70 < 300
        self.assertEqual(B.pick_place({'a': [s2(500)], 'b': [small]}), ('a', '/srv/opentallas-scratch2'))

    def test_widened_types_each_get_a_kit(self):
        r = dict(RESP, rebuild={'types': ['other']})
        c = chain(r)
        self.assertEqual(c['types'], ['cbx_q10__cl89936551_h', 'other'])
        self.assertEqual(len({s['work'] for s in c['specs']}), 2)

    def test_cb16_cut_runs_its_consumer_in_the_row(self):
        d = {'qwen_compute': dict(CFG['dies']['qwen_compute'], kit_rtl={'asbuilt': SRC + '/a/asbuilt.json', 'bind_out': '/s/bind'})}
        r = dict(RESP, x_cb16={'bind': '/s/bind', 'repair_base': False})
        c = B.make_chain(r, '/a/rebuild_lag/lag.json', 'ab' * 32, dict(CFG, dies=d), 'epyc13', '/rt/abc', '/root')
        remote = c['gate'][-1]
        self.assertIn('--cb16-bind /s/bind --cb16-asbuilt a/asbuilt.json', remote)
        self.assertNotIn('--cb16-repair-base', remote)
        self.assertIn('/s/bind', c['gate'][:c['gate'].index('--')])
        self.assertTrue(any(w.endswith('qc_cb16_resolve.py') and os.path.isfile(w) for w in c['stage'][1]))
        self.assertNotIn('cb16', chain()['gate'][-1])                      # default unchanged
        with self.assertRaises(B.Refuse):
            B.make_chain(dict(RESP, x_cb16={'bind': '/s/old', 'repair_base': False}), '/a/lag.json', 'ab' * 32,
                         dict(CFG, dies=d), 'h', '/rt')

    def test_refusals(self):
        with self.assertRaises(B.Refuse):
            B.make_chain(dict(RESP, die='HEAD'), '/a/lag.json', 'ab' * 32, CFG, 'h', '/rt')
        row = 'QC\tcbx_q10__cl89936551_h\ttype\tRUNNING\tlive: intel1 5_1_grt (KIT-WAVE)'
        self.assertTrue(B.live_job(row, 'QC', 'cbx_q10__cl89936551_h').startswith('LIVE-JOB'))
        self.assertEqual(B.live_job(row, 'QC', 'cbx_q10__cl89936551'), '')
        self.assertTrue(B.hold_row('QC\tt\tread FF hold\n', 'QC', 't').startswith('HOLD'))

    def test_private_netpipe_probes_do_not_hold_the_rebuild_and_nothing_else_is_exempt(self):
        row = lambda e: 'QC\tt\ttype\tSETUP\t%s' % e
        arm = dict(paths=['/srv/s2/claude/NETPIPE/PROOF/run_arm.sh', '/srv/s2/claude/NETPIPE/PROOF/t/base'], goals=['grt'])
        np = dict(paths=['/srv/s2/claude/NETPIPE/FLOW/t/kit/run_kit_netpipe.sh', '/srv/s2/claude/NETPIPE/FLOW/t/kit'], goals=['cts'])
        ok = dict(runs=[arm, np], mounts=['/srv/s2/claude/NETPIPE/PROOF/t/base/kit'])
        entry = row('live: epyc10 loop (NETPIPE); epyc10 cts (NETPIPE)')
        self.assertEqual(B.live_job(entry, 'QC', 't', lambda h, t: ok), '')
        self.assertTrue(B.live_job(entry, 'QC', 't'))                                       # no probe: held
        route = dict(ok, runs=[dict(np, goals=['route'])])
        outside = dict(ok, runs=[arm, dict(paths=['/srv/s2/claude/OTHER/k/run_kit.sh', '/srv/s2/claude/OTHER/k'], goals=['grt'])])
        wave = dict(ok, mounts=['/srv/s2/claude/kw43/kit-wave/t'])
        unknown = dict(ok, runs=[dict(arm, goals=[])])
        for bad in (route, outside, wave, unknown, dict(runs=[], mounts=[]), None):
            self.assertTrue(B.live_job(entry, 'QC', 't', lambda h, t: bad).startswith('LIVE-JOB'), bad)
        for e in ('live: epyc10 loop (NETPIPE) +2', 'live: epyc9 5_1_grt (KIT-WAVE)', 'live: epyc10 loop (NETPIPE); epyc9 cts (KIT-WAVE)', 'RUNNING'):
            self.assertTrue(B.live_job(row(e), 'QC', 't', lambda h, t: ok), e)
        # the loop's own ledger row is not another job; another lane's autoloop-like text is
        self.assertEqual(B.live_job(row('live: autoloop LAUNCHING iter 0 rebuild (intel2 al-x) (AUTOLOOP)'), 'QC', 't'), '')
        self.assertTrue(B.live_job(row('live: epyc9 cts (AUTOLOOP)'), 'QC', 't'))

    def test_probe_reads_runs_and_goals(self):
        d = tempfile.mkdtemp(prefix='alrbp_')
        self.addCleanup(shutil.rmtree, d, True)
        arm = os.path.join(d, 'run_arm.sh')
        open(arm, 'w').write('bash $A/run_kit.sh $K grt $MEM $CPUS > $A/run_kit.out 2>&1\n')
        for name, text in (('ps', "#!/bin/sh\necho 'ARGS'\necho 'bash %s %s/t/base 48 8'\necho '/bin/bash /x/run_kit_netpipe.sh /x/t/kit cts 32 8'\n"
                                  "echo 'python3 table.py t'\n" % (arm, d)), ('docker', '#!/bin/sh\nexit 0\n')):
            open(os.path.join(d, name), 'w').write(text)
            os.chmod(os.path.join(d, name), 0o755)
        env = dict(os.environ, PATH=d + ':' + os.environ['PATH'])
        r = subprocess.run([sys.executable, '-', 't'], input=B.PROBE, capture_output=True, text=True, env=env, check=True)
        self.assertEqual([x['goals'] for x in json.loads(r.stdout)['runs']], [['grt'], ['cts']])

    def test_chain_order_and_gate_failure(self):
        d = tempfile.mkdtemp(prefix='alrb_')
        self.addCleanup(shutil.rmtree, d, True)
        c = chain(state=d)
        c['state'] = d
        seen = []

        def run(argv, **kw):
            seen.append(argv)
            ready = argv[0] == 'ssh' and argv[-1].startswith('cat ')
            return types.SimpleNamespace(returncode=0, stdout=json.dumps({'plan': {'path': '/g/plan.json'}}) if ready else '')
        self.assertEqual(B.run_chain(c, run, lambda *a: None), 0)
        flat = [' '.join(a) for a in seen]
        self.assertIn('--plan /g/plan.json', flat[-2])
        self.assertIn('run-item', flat[-1])
        bad = lambda argv, **kw: types.SimpleNamespace(returncode=1 if argv[-1].startswith('cat ') else 0, stdout='')
        self.assertEqual(B.run_chain(c, bad, lambda *a: None), 1)
        self.assertIn('ROW-READY', open(os.path.join(d, 'FAILED')).read())


if __name__ == '__main__':
    unittest.main()
