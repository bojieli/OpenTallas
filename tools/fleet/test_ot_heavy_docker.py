"""ot-heavy-docker shim: every docker run under an ot-heavy unit is capped at the declared memory."""
import os, stat, subprocess, tempfile, unittest
from pathlib import Path
SHIM = Path(__file__).resolve().parent / 'ot-heavy-docker'


class Shim(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        fake = self.d / 'fake'; fake.write_text('#!/bin/bash\nprintf "%s\\n" "$@"\n'); fake.chmod(0o755)
        sh = self.d / 'docker'; sh.write_text(SHIM.read_text().replace('REAL=/usr/bin/docker', f'REAL={fake}')); sh.chmod(0o755)
        self.sh = sh

    def run_(self, *a, mem='12'):
        env = dict(os.environ, OT_HEAVY_DOCKER_TRAP='0'); env.pop('OT_HEAVY_MEM_GB', None)   # these cases pin the exec'd argument vector
        if mem: env['OT_HEAVY_MEM_GB'] = mem
        return subprocess.run([str(self.sh), *a], capture_output=True, text=True, env=env).stdout.split('\n')[:-1]

    def test_default_cap(self):
        self.assertEqual(self.run_('run', '--rm', '-v', 'a:b', 'img', 'python', '-m', 'x'),
                         ['run', '--memory-swap=12g', '--oom-score-adj=0', '--memory=12g', '--rm', '-v', 'a:b', 'img', 'python', '-m', 'x'])

    def test_larger_lowered_smaller_kept(self):
        self.assertIn('12g', self.run_('run', '-e', 'A=1', '-m', '200g', 'img'))
        out = self.run_('run', '--memory=4g', 'img')
        self.assertIn('--memory=4g', out); self.assertIn('--memory-swap=4g', out)

    def test_passthrough(self):
        self.assertEqual(self.run_('ps', '-a'), ['ps', '-a'])
        self.assertEqual(self.run_('run', 'img', mem=''), ['run', 'img'])


class ThreadCap(unittest.TestCase):
    """THREADCAP_1206 (opt-in): --cpus=min(declared, max(4, ceil(cores x 1.5 / (running + 1)))) for a type-level container; die / crit / explicit --cpus untouched"""
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.fake = self.d / 'fake'
        self.fake.write_text('#!/bin/bash\nif [ "$1" = ps ]; then for i in $(seq ${FAKE_RUNNING:-0}); do echo c$i; done; exit 0; fi\nprintf "%s\\n" "$@"\n'); self.fake.chmod(0o755)
        self.sh = self.d / 'docker'; self.sh.write_text(SHIM.read_text().replace('REAL=/usr/bin/docker', f'REAL={self.fake}')); self.sh.chmod(0o755)

    def run_(self, *a, running=40, threads='16', **env):
        e = dict(os.environ, OT_HEAVY_DOCKER_TRAP='0', OT_HEAVY_MEM_GB='12', OT_HEAVY_NPROC='96', FAKE_RUNNING=str(running), **dict({'OT_HEAVY_THREAD_CAP': '1'}, **env))
        e.pop('OT_HEAVY_THREADS', None)
        if threads: e['OT_HEAVY_THREADS'] = threads
        return subprocess.run([str(self.sh), *a], capture_output=True, text=True, env=e).stdout.split('\n')[:-1]

    def test_off_by_default(self):
        self.assertFalse([x for x in self.run_('run', 'img', OT_HEAVY_THREAD_CAP='') if x.startswith('--cpus')])
    def test_busy_host_caps_to_four(self):
        self.assertIn('--cpus=4', self.run_('run', 'img'))                     # 96 x 1.5 / 41 = 3.5 -> floor of 4
    def test_quiet_host_keeps_the_declared_threads(self):
        self.assertIn('--cpus=16', self.run_('run', 'img', running=3))        # 144 / 4 = 36 -> min(declared 16)
    def test_middle(self):
        self.assertIn('--cpus=8', self.run_('run', 'img', running=17))        # 144 / 18 = 8
    def test_not_applied(self):
        self.assertFalse([x for x in self.run_('run', 'img', threads='') if x.startswith('--cpus')])                 # no declared threads
        self.assertFalse([x for x in self.run_('run', 'img', OT_HEAVY_PRIO='die') if x.startswith('--cpus')])       # die class
        self.assertFalse([x for x in self.run_('run', 'img', OT_HEAVY_CPU='crit') if x.startswith('--cpus')])       # crit
        self.assertFalse([x for x in self.run_('run', 'img', OT_HEAVY_THREAD_CAP='0') if x.startswith('--cpus')])   # switched off
        out = self.run_('run', '--cpus', '2', 'img'); self.assertEqual([x for x in out if x.startswith('--cpus') or x == '2'], ['--cpus', '2'])   # explicit kept


class StageShares(unittest.TestCase):
    """STAGESHARES_1206: stage-2/3 containers start with a low CPU weight; stage 1 is untouched"""
    setUp = ThreadCap.setUp
    run_ = ThreadCap.run_

    def shares(self, *a, **env):
        base = {'OT_HEAVY_THREAD_CAP': '', 'OT_HEAVY_STAGE': '', 'OT_STAGE': ''}
        return [x for x in self.run_(*a, **dict(base, **env)) if x.startswith('--cpu-shares')]

    def test_single_purpose_commands(self):
        low = ['--cpu-shares=1024']
        for a in (('run', 'img', 'openroad', '-exit', '/tools/eco2_session.tcl'),
                  ('run', '--name', 'so_12_ff_345', 'img', 'openroad', '-exit', '/out/session.tcl'),
                  ('run', '-v', '/a:/out', '-v', '/t:/tool:ro', 'img', 'bash', '/out/run.sh'),
                  ('run', '-v', '/o:/lecout', 'img', 'bash', '-lc', 'python3 -I /lec.py /work')):
            self.assertEqual(self.shares(*a), low, a)

    def test_stage1_untouched(self):
        for a in (('run', '--name', 'so_12_short_ab', 'img', 'openroad', '-python', '/short_scan.py'),
                  ('run', 'img', 'bash', '-lc', "make DESIGN_CONFIG=/work/config.mk; python3 -I /work/lec.py /work "),
                  ('run', '-v', '/a:/work', 'img', 'bash', '/work/resume_inner.sh')):
            self.assertEqual(self.shares(*a), [], a)

    def test_stage_env_die_crit_and_explicit(self):
        a = ('run', 'img', 'bash', '/work/x.sh')
        self.assertEqual(self.shares(*a, OT_STAGE='2'), ['--cpu-shares=1024'])
        self.assertEqual(self.shares(*a, OT_HEAVY_STAGE='3', OT_HEAVY_PRIO='die'), ['--cpu-shares=1024'])
        self.assertEqual(self.shares(*a, OT_HEAVY_STAGE='3', OT_HEAVY_CPU='crit'), ['--cpu-shares=1024'])
        self.assertEqual(self.shares('run', 'img', 'openroad', '/tools/eco2_session.tcl', OT_HEAVY_STAGE='1'), [])
        self.assertEqual(self.shares('run', '--cpu-shares=2048', 'img', OT_STAGE='2'), ['--cpu-shares=2048'])


class Trap(unittest.TestCase):
    """ORPHANSTOP_1114: TERM to the shim stops the named container; normal exit passes the client's status through"""
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.log = self.d / 'calls'
        fake = self.d / 'fake'
        fake.write_text('#!/bin/bash\necho "$*" >> %s\nif [ "$1" = run ]; then case "$*" in *exit7*) exit 7;; esac; sleep 30; fi\n' % self.log)
        fake.chmod(0o755)
        self.sh = self.d / 'docker'
        self.sh.write_text(SHIM.read_text().replace('REAL=/usr/bin/docker', f'REAL={fake}')); self.sh.chmod(0o755)
        self.env = dict(os.environ, OT_HEAVY_MEM_GB='12'); self.env.pop('OT_HEAVY_DOCKER_TRAP', None)

    def test_exit_status_is_passed_through_and_a_name_is_added(self):
        r = subprocess.run([str(self.sh), 'run', '--rm', 'img', 'exit7'], capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual(r.returncode, 7)
        self.assertRegex(self.log.read_text(), r'run .*--name=otc-\d+-\d+')

    def test_term_stops_the_named_container(self):
        import signal, time
        p = subprocess.Popen([str(self.sh), 'run', '--rm', '--name', 'mine', 'img'], env=self.env)
        for _ in range(50):
            if self.log.exists() and 'run' in self.log.read_text(): break
            time.sleep(0.1)
        p.send_signal(signal.SIGTERM)
        p.wait(timeout=20)
        self.assertEqual(p.returncode, 143)
        self.assertIn('stop -t 20 mine', self.log.read_text())

    def test_detached_and_interactive_runs_are_exec_d_untouched(self):
        for flag in ('-d', '-i'):
            self.log.write_text('')
            subprocess.run([str(self.sh), 'run', flag, 'img', 'exit7'], capture_output=True, env=self.env, timeout=20)
            self.assertNotIn('--name=otc-', self.log.read_text())


if __name__ == '__main__':
    unittest.main()
