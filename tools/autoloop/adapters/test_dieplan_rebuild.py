"""AUTOLOOP rebuild launcher: argv construction, refusals, chain order (no ssh, no systemd)."""
import json
import os
import re
import shutil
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
