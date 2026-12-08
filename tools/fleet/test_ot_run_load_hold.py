"""Exercise actual CLI placement without creating remote jobs or waiters (v6 2026-10-18: no load hold, rebalance)."""
import re
import contextlib
import importlib.machinery
import importlib.util
import io
import os
from pathlib import Path
import unittest
from unittest.mock import Mock, patch


def load(path):
    loader = importlib.machinery.SourceFileLoader('ot_run_fixture', str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    # These cases pin the v6/v11 ORDER and LOAD SPILL rules below the ot-heavy load cap; several rows sit above 1.5 x
    # cores only incidentally (pve 43/28).  The cap-aware placement (QUEUE-BAL-1) is tested in test_ot_run_queue_bal.py.
    module.LOAD_CAP_FACTOR = 0
    module.LOAD_GATE_FACTOR = 0   # LOADGATE_1110: test_ot_run_load_gate.py
    # FLOW-OPS-1300: placement order only; the drain (host_drain, now computed for every host) reads the live hub caps and an
    # earlier suite's leftovers, so it is out of these cases (tested in test_host_drain / test_flowops1300_computed_drain)
    module.drain_hosts = lambda hosts, *a, **k: hosts
    return module


def row(free, load, cores):
    return dict(free_gb=free, load1=load, ncpu=cores, disk_gb=1000, avail_gb=free,
                growth_gb=0, headroom_gb=20, waiting=0, waiting_gb=0, running=1)


class Held(Exception):
    pass


def exercise(module, rows, extra=(), override=False, mem=80):
    run = Mock(return_value=(0, True))
    logs = io.StringIO()
    env = {'OT_RUN_NO_LOAD_HOLD': '1'} if override else {}
    with patch.object(module, 'HOSTS', list(rows)), patch.object(module, 'probe', side_effect=lambda h,d,spill_ok=False: (h,rows[h])), \
         patch.object(module, 'run', run), patch.object(module.sys, 'argv', ['ot-run','--mem',str(mem),'--threads','4',*extra,'--','true']), \
         patch.object(module.time, 'sleep', side_effect=Held), patch.dict(os.environ,env,clear=True), \
         contextlib.redirect_stderr(logs), contextlib.redirect_stdout(io.StringIO()):
        try:
            module.main()
        except Held:
            return dict(held=True, host=None, log=logs.getvalue())
        except SystemExit as ex:
            if ex.code:
                return dict(held=False, host=None, status=ex.code, log=logs.getvalue())
    return dict(held=False, host=run.call_args.args[0] if run.called else None, log=logs.getvalue())


class NoLoadHold(unittest.TestCase):
    """ot-run v6 (owner 2026-10-18): CPU load never holds a job; memory is the only admission limit."""
    def setUp(self):
        self.module = load(Path(__file__).with_name('ot-run'))

    def test_overloaded_memory_fit_host_runs_at_once(self):
        r = exercise(self.module, dict(epyc=row(20,70,128),pve=row(104,43,28)))
        self.assertEqual(r['host'],'pve',r)
        self.assertNotIn('load hold',r['log'])

    def test_every_host_over_any_cpu_line_still_runs(self):
        r = exercise(self.module, dict(epyc=row(100,200,128),pve=row(104,43,28)))
        self.assertFalse(r['held'],r)
        self.assertEqual(r['host'],'epyc',r)          # load only orders the fits: 204/128 < 47/28

    def test_override_env_is_harmless(self):
        r = exercise(self.module, dict(epyc=row(20,70,128),pve=row(104,43,28)),override=True)
        self.assertEqual(r['host'],'pve',r)

    def test_no_memory_fit_uses_memory_queue(self):
        r = exercise(self.module, dict(epyc=row(40,70,128),pve=row(20,10,28)))
        self.assertEqual(r['host'],'epyc',r)
        self.assertIn('will queue',r['log'])

    def test_pick_names_the_overloaded_memory_fit_host(self):
        r = exercise(self.module, dict(epyc=row(20,70,128),pve=row(104,43,28)),extra=('--pick',))
        self.assertFalse(r['held'],r)
        self.assertNotIn('status',r)
        self.assertIn('-> pve',r['log'])

    def test_cpu_load1_key_orders(self):
        rows = dict(a={**row(500,0,128),'cpu_load1':120.0}, b={**row(500,0,128),'cpu_load1':10.0})
        self.assertEqual(exercise(self.module, rows)['host'],'b')


class Rebalance(unittest.TestCase):
    """v6 REBALANCE: an unstarted waiter is re-placed after REQUEUE_S on whichever qualifying host admits it."""
    def test_requeue_moves_to_host_that_freed_memory(self):
        module = load(Path(__file__).with_name('ot-run'))
        seq = [dict(a=row(40,10,128),b=row(10,10,128)), dict(a=row(40,10,128),b=row(200,10,128))]
        calls = []
        def probe(h, d, spill_ok=False):
            return h, seq[min(len(calls), 1)][h]
        def run(host, mem, cmd, d=None, max_wait=None, env="", quiet=False, quiet_notrun=False, disk=None):
            calls.append((host, max_wait))
            return (75, False) if len(calls) == 1 else (0, True)
        with patch.object(module, 'HOSTS', ['a','b']), patch.object(module, 'reload_conf', return_value=[]), patch.object(module, 'probe', side_effect=probe), \
             patch.object(module, 'run', side_effect=run), patch.object(module.sys, 'argv', ['ot-run','--mem','80','--','true']), \
             patch.dict(os.environ, {}, clear=True), contextlib.redirect_stderr(io.StringIO()) as err:
            with self.assertRaises(SystemExit) as ex:
                module.main()
        self.assertEqual(ex.exception.code, 0)
        self.assertEqual(calls, [('a', module.REQUEUE_S), ('b', module.REQUEUE_S)])
        self.assertIn('REBALANCE', err.getvalue())

    def test_single_host_waits_unbounded_and_max_wait_is_kept(self):
        module = load(Path(__file__).with_name('ot-run'))
        calls = []
        def run(host, mem, cmd, d=None, max_wait=None, env="", quiet=False, quiet_notrun=False, disk=None):
            calls.append(max_wait); return (75, False)
        for extra, want in [((), [None]), (('--max-wait','900'), [900])]:
            calls.clear()
            with patch.object(module, 'HOSTS', ['a']), patch.object(module, 'probe', return_value=('a', row(10,0,128))), \
                 patch.object(module, 'run', side_effect=run), patch.object(module.sys, 'argv', ['ot-run','--hosts','a','--mem','80',*extra,'--','true']), \
                 patch.dict(os.environ, {"OT_RUN_REQUEUE": "0"}, clear=True), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    module.main()
            self.assertEqual(ex.exception.code, 78)     # FLOW-1700: a request that never started ends NOT-RUN / 78
            self.assertEqual(calls, want)

    def test_die_like_commands_get_die_priority(self):
        module = load(Path(__file__).with_name('ot-run'))
        self.assertTrue(module.die_like(['bash','run_die_sta.sh'], None))
        self.assertTrue(module.die_like(['bash','x'], '/srv/x/die_gen1'))
        self.assertFalse(module.die_like(['bash','tools/s81_slice/leaf_bench.sh'], '/srv/s81die5/pvrd'))


class PickEligibility(unittest.TestCase):
    def test_status_respects_quarantine_and_explicit_override(self):
        module = load(Path(__file__).with_name('ot-run'))
        rows = dict(epyc=row(500, 40, 128), agi=row(100, 0, 64))
        for override, expected in [(False, 'epyc'), (True, 'agi')]:
            output = io.StringIO()
            env = {'OT_RUN_INCLUDE_HELD': '1'} if override else {}
            with patch.object(module, 'held_hosts', return_value={'agi': 'unstable host'}), \
                 patch.object(module, 'probe', side_effect=lambda h,d,spill_ok=False: (h,rows[h])), \
                 patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(output):
                module.status(list(rows))
            self.assertIn('job -> ' + expected, output.getvalue())
            self.assertEqual('agi HELD (unstable host)' in output.getvalue(), not override)

    def test_status_with_every_host_quarantined_has_no_next_host(self):
        module = load(Path(__file__).with_name('ot-run'))
        output = io.StringIO()
        with patch.object(module, 'held_hosts', return_value={'agi': 'unstable host'}), \
             patch.object(module, 'probe', return_value=('agi', row(100, 0, 64))), \
             patch.dict(os.environ, {}, clear=True), contextlib.redirect_stdout(output):
            module.status(['agi'])
        self.assertIn('no eligible host', output.getvalue())
        self.assertNotIn('job ->', output.getvalue())

    def test_status_advertises_overloaded_memory_fit_host(self):
        module = load(Path(__file__).with_name('ot-run'))
        rows = dict(epyc=row(20, 70, 128), pve=row(104, 43, 28))
        output = io.StringIO()
        with patch.object(module, 'probe', side_effect=lambda h,d,spill_ok=False: (h,rows[h])), \
             patch.dict(os.environ, {}, clear=True), contextlib.redirect_stdout(output):
            module.status(list(rows))
        self.assertIn('-> pve', output.getvalue())
        self.assertNotIn('load held', output.getvalue())

    def test_large_request_never_queues_on_physically_incapable_idle_host(self):
        module = load(Path(__file__).with_name('ot-run'))
        rows = dict(epyc={**row(-40, 90, 128), 'total_gb': 1008, 'floor_gb': 202},
                    agi={**row(28, 10, 64), 'total_gb': 126, 'floor_gb': 25})
        result = exercise(module, rows, mem=168)
        self.assertEqual(result['host'], 'epyc', result)
        self.assertIn('will queue', result['log'])

    def test_incapable_host_never_takes_the_queue_even_when_capable_host_is_loaded(self):
        module = load(Path(__file__).with_name('ot-run'))
        rows = dict(epyc={**row(-40, 200, 128), 'total_gb': 1008, 'floor_gb': 202},
                    agi={**row(28, 10, 64), 'total_gb': 126, 'floor_gb': 25})
        result = exercise(module, rows, mem=168)
        self.assertEqual(result['host'], 'epyc', result)
        self.assertIn('will queue', result['log'])

    def test_no_physically_capable_host_never_creates_waiter(self):
        module = load(Path(__file__).with_name('ot-run'))
        result = exercise(module, dict(agi={**row(28, 10, 64), 'total_gb':126, 'floor_gb':25}), mem=168)
        self.assertIsNone(result['host'], result)
        self.assertEqual(result["status"], 78)
        self.assertIn("no host qualifies", result["log"])

    def test_mandatory_headroom_boundary_and_old_probe_compatibility(self):
        module = load(Path(__file__).with_name('ot-run'))
        self.assertTrue(module.physically_capable(dict(total_gb=126, headroom_gb=24, floor_gb=25),101))
        self.assertFalse(module.physically_capable(dict(total_gb=126, headroom_gb=24, floor_gb=25),102))
        self.assertFalse(module.physically_capable(dict(total_gb=126, headroom_gb=30, floor_gb=25),97))
        self.assertTrue(module.physically_capable({},168))

    def test_pick_and_run_agree_and_count_fresh_launches(self):
        module = load(Path(__file__).with_name('ot-run'))
        rows = dict(epyc={**row(104,180,128), 'fresh':10},pve=row(104,43,28))
        picked = exercise(module,rows,extra=('--pick',))
        actual = exercise(module,rows)
        self.assertIn('-> pve',picked['log'])        # fresh launches count in the ORDER (no hold): 344/128 > 47/28
        self.assertEqual(actual['host'],'pve')

    def test_pick_explicit_override_retains_bypass(self):
        module = load(Path(__file__).with_name('ot-run'))
        result = exercise(module,dict(pve=row(104,43,28)),extra=('--pick',),override=True)
        self.assertFalse(result['held'])
        self.assertNotIn('status',result)
        self.assertIn('-> pve',result['log'])

    def test_actual_admission_is_not_blocked_by_unstarted_large_waiters(self):
        module = load(Path(__file__).with_name('ot-run'))
        # Actual 13:37 probe: two large E1 waiters total900; E4 waiter270.
        # Both EPYCs can admit24, while plannedfree onlyfitsCPU-heldPVE.
        rows = dict(e1={**row(-561,93.07,128),'admit_gb':339},
                    e4={**row(-201,124.17,128),'admit_gb':69},
                    pve={**row(156,62.14,28),'admit_gb':156},
                    agi={**row(11,34.9,64),'admit_gb':11})
        for extra in [(),('--pick',)]:
            result=exercise(module,rows,extra=extra,mem=24)
            self.assertFalse(result['held'],result)
            self.assertNotIn('status',result)
            self.assertIn('-> e1',result['log'])
            self.assertNotIn('will queue',result['log'])

    def test_no_actual_fit_preserves_planned_memory_queue(self):
        module = load(Path(__file__).with_name('ot-run'))
        rows=dict(a={**row(-500,40,128),'admit_gb':60},
                  b={**row(10,50,128),'admit_gb':10})
        result=exercise(module,rows)
        self.assertEqual(result['host'],'b',result)
        self.assertIn('will queue',result['log'])


class LoadSpill(unittest.TestCase):
    """v11 LOAD SPILL (REFILL-0325 2026-10-20): a CPU-heavy job whose only --dir host is past 1.25 x cores spills to a host
    that admits it at <= 0.85 x cores; when it cannot spill it runs on the loaded host (never held)."""
    def go(self, plan, threads='16'):
        import tempfile
        module = load(Path(__file__).with_name('ot-run'))
        rows = dict(e6=row(300, 289, 128))
        run = Mock(return_value=(0, True)); srun = Mock(return_value=0); splan = Mock(return_value=plan)
        neg = tempfile.mkdtemp()
        with patch.object(module, 'HOSTS', ['e6', 'e5']), patch.object(module, 'probe', side_effect=lambda h, d, spill_ok=False: (h, rows[h]) if h in rows else (h, None)), \
             patch.object(module, 'run', run), patch.object(module, 'spill_plan', splan), patch.object(module, 'spill_run', srun), \
             patch.object(module, 'LOAD_SPILL_NEG', neg), patch.object(module, 'trigger_sweep', lambda: None), \
             patch.object(module.sys, 'argv', ['ot-run', '--mem', '32', '--threads', threads, '--dir', '/srv/opentallas-scratch/claude/x/src', '--', 'true']), \
             patch.dict(os.environ, {}, clear=True), contextlib.redirect_stderr(io.StringIO()) as err:
            try:
                module.main()
            except SystemExit:
                pass
        return run, srun, splan, err.getvalue(), os.listdir(neg)

    def test_overloaded_dir_host_spills_to_idle_host(self):
        run, srun, splan, log, _ = self.go((('e5', ['/srv/opentallas-scratch/claude/x'], 1.0), '', False))
        self.assertTrue(srun.called, log)
        self.assertEqual(srun.call_args.args[:2], ('e6', 'e5'))
        # OVERLOAD_1114: the destination may be as loaded as half the source's ratio (all hosts above 0.85 x used to block every spill)
        src_r = float(re.search(r'would run at ([0-9.]+) x cores', log).group(1))
        self.assertAlmostEqual(splan.call_args.kwargs['max_ratio'], load(Path(__file__).with_name('ot-run')).spill_dst_ratio(src_r), places=2)
        self.assertLessEqual(splan.call_args.kwargs['max_ratio'], max(0.85, 0.5 * src_r) + 0.01)
        self.assertFalse(run.called)
        self.assertIn('LOAD SPILL', log)

    def test_unspillable_lane_runs_on_loaded_host_and_is_remembered(self):
        run, srun, splan, log, neg = self.go((None, 'command names /srv/x outside a scratch lane', True))
        self.assertFalse(srun.called)
        self.assertEqual(run.call_args.args[0], 'e6', log)
        self.assertEqual(len(neg), 1)

    def test_few_thread_job_does_not_spill(self):
        run, srun, splan, log, _ = self.go((('e5', [], 1.0), '', False), threads='2')
        self.assertFalse(splan.called)
        self.assertEqual(run.call_args.args[0], 'e6')

if __name__ == '__main__':
    unittest.main()
