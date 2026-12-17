"""orphan_runs.py: a container whose ot-run unit is inactive and has no driver is an orphan; an active unit, a live driver, or no label is not.
A host that cannot be read is UNREADABLE (exit 2), a failed post is retried (state only after success), one run at a time, hosts probed in parallel."""
import contextlib
import io
import json
import os
import stat
import subprocess
import sys
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orphan_runs as O


def row(name, unit, state, drv, age=60, lw="2026-12-16_23:47", mnt="/srv/opentallas-scratch2/claude/L/x"):
    return "\t".join(["C", name, unit, state, str(drv), str(age), lw, mnt])


class Parse(unittest.TestCase):
    def test_inactive_unit_without_driver_is_an_orphan(self):
        o, u = O.parse("epyc8", row("dpkit-a", "oth-ubuntu-1", "inactive", 0, 867))
        self.assertEqual([x["container"] for x in o], ["dpkit-a"])
        self.assertEqual(o[0]["unit"], "oth-ubuntu-1")
        self.assertEqual(o[0]["age_min"], 867)
        self.assertEqual(u, [])

    def test_active_unit_is_not(self):
        self.assertEqual(O.parse("h", row("c", "oth-ubuntu-1", "active", 0))[0], [])

    def test_a_live_driver_is_not(self):
        self.assertEqual(O.parse("h", row("c", "oth-ubuntu-1", "inactive", 2))[0], [])

    def test_unit_that_does_not_exist_is_an_orphan(self):
        self.assertEqual(len(O.parse("h", row("c", "oth-ubuntu-9", "none", 0))[0]), 1)

    def test_unlabeled_is_listed_apart_never_an_orphan(self):
        o, u = O.parse("intel3", row("happy_bhabha", "", "-", 0) + "\n" + row("vibrant", "", "-", 0))
        self.assertEqual(o, [])
        self.assertEqual(u, ["happy_bhabha", "vibrant"])

    def test_garbage_lines_are_skipped(self):
        self.assertEqual(O.parse("h", "error: no such object: x\nC\tonly\tthree\n"), ([], []))

    def test_empty_last_log_reads_none(self):
        self.assertEqual(O.parse("h", row("c", "u", "inactive", 0, lw=""))[0][0]["last_log"], "none")


class Probe(unittest.TestCase):
    """probe(): an ssh failure, a timeout or any exception is None (UNREADABLE), never an empty clean answer"""

    def fake(self, rc=0, out="C\tx\n", exc=None):
        def run(cmd, **kw):
            if exc:
                raise exc
            self.cmd, self.kw = cmd, kw
            return subprocess.CompletedProcess(cmd, rc, out, "")
        return run

    def test_ok_returns_stdout_and_pipes_the_probe_on_stdin(self):
        self.assertEqual(O.probe("epyc8", run=self.fake(0, "OUT")), "OUT")
        self.assertEqual(self.kw["input"], O.PROBE)
        self.assertIn("epyc8", self.cmd)
        self.assertIn("ConnectTimeout=20", self.cmd)
        self.assertIn("BatchMode=yes", self.cmd)
        self.assertEqual(self.kw["timeout"], O.PROBE_TIMEOUT_S)

    def test_ssh_failure_is_unreadable(self):
        self.assertIsNone(O.probe("h", run=self.fake(255, "")))

    def test_docker_failure_exit_is_unreadable(self):
        self.assertIsNone(O.probe("h", run=self.fake(3, "")))

    def test_timeout_and_exception_are_unreadable(self):
        self.assertIsNone(O.probe("h", run=self.fake(exc=subprocess.TimeoutExpired("ssh", 90))))
        self.assertIsNone(O.probe("h", run=self.fake(exc=OSError("no ssh"))))


class Main(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        O.STATE = os.path.join(self.tmp.name, "s.json")
        O.LOCK = os.path.join(self.tmp.name, "l.lock")

    def run_main(self, probes, extra=(), post_fn=None, times=1):
        posted = []

        def default(t):
            posted.append(t)
            return True
        args = ["--hosts", ",".join(probes)] + list(extra)
        buf = io.StringIO()
        rcs = []
        with contextlib.redirect_stdout(buf):
            for _ in range(times):
                rcs.append(O.main(args, probe_fn=lambda h: probes[h], post_fn=post_fn or default))
        return rcs, buf.getvalue(), posted

    def test_report_names_unit_host_age_last_write_and_posts_once(self):
        rcs, out, posted = self.run_main({"epyc8": row("dpkit-a", "oth-ubuntu-1", "inactive", 0, 120), "epyc7": row("ok", "oth-ubuntu-2", "active", 3)}, ["--post"], times=2)
        self.assertEqual(rcs, [0, 0])
        self.assertIn("epyc8 unit oth-ubuntu-1 container dpkit-a age 2.0 h last log write 2026-12-16_23:47", out)
        self.assertNotIn("oth-ubuntu-2", out)
        self.assertEqual(len(posted), 1)

    def test_unreadable_host_is_never_clean_and_exits_2(self):
        rcs, out, _ = self.run_main({"epyc9": None, "epyc7": ""})
        self.assertIn("UNREADABLE hosts (not clean): epyc9", out)
        self.assertEqual(rcs, [2])

    def test_a_probe_that_raises_is_unreadable(self):
        def boom(h):
            raise RuntimeError("x")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = O.main(["--hosts", "epyc9"], probe_fn=boom)
        self.assertEqual(rc, 2)
        self.assertIn("UNREADABLE hosts (not clean): epyc9", buf.getvalue())

    def test_unlabeled_counted_per_host_and_no_dangling_line_when_none(self):
        _, out, _ = self.run_main({"intel3": row("a", "", "-", 0) + "\n" + row("b", "", "-", 0)})
        self.assertIn("unlabeled (no ot.unit, docker-run directly, outside admission): intel3 2", out)
        _, out2, _ = self.run_main({"epyc7": ""})
        self.assertNotIn("unlabeled", out2)
        self.assertEqual(out2.strip().splitlines()[0][:12], "ORPHAN-RUNS ")

    def test_failed_post_is_not_recorded_and_is_retried(self):
        probes = {"epyc8": row("dpkit-a", "oth-ubuntu-1", "inactive", 0)}
        rcs, out, _ = self.run_main(probes, ["--post"], post_fn=lambda t: False)
        self.assertEqual(rcs, [3])
        self.assertIn("post FAILED", out)
        self.assertFalse(os.path.exists(O.STATE))
        rcs2, _, posted = self.run_main(probes, ["--post"])
        self.assertEqual(rcs2, [0])
        self.assertEqual(len(posted), 1)                       # the next run posts again
        self.assertEqual(json.load(open(O.STATE)), ["epyc8:dpkit-a"])

    def test_default_post_failure_with_a_failing_post_sh(self):
        O.POST_SH = "/bin/false"
        probes = {"epyc8": row("dpkit-a", "oth-ubuntu-1", "inactive", 0)}
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = O.main(["--hosts", "epyc8", "--post"], probe_fn=lambda h: probes[h])
        self.assertEqual(rc, 3)
        self.assertFalse(os.path.exists(O.STATE))

    def test_post_when_the_set_clears(self):
        bad = {"epyc8": row("dpkit-a", "oth-ubuntu-1", "inactive", 0)}
        self.run_main(bad, ["--post"])
        rcs, out, posted = self.run_main({"epyc8": ""}, ["--post"])
        self.assertEqual(len(posted), 1)
        self.assertIn("0 container(s)", posted[0])
        self.assertEqual(json.load(open(O.STATE)), [])
        _, _, again = self.run_main({"epyc8": ""}, ["--post"])
        self.assertEqual(again, [])                            # clean and unchanged: silent

    def test_a_second_run_while_one_holds_the_lock_does_nothing(self):
        import fcntl
        held = open(O.LOCK, "w")
        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        called = []
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = O.main(["--hosts", "epyc8"], probe_fn=lambda h: called.append(h) or "")
        held.close()
        self.assertEqual(rc, 0)
        self.assertEqual(called, [])
        self.assertIn("lock", buf.getvalue())

    def test_hosts_are_probed_in_parallel(self):
        barrier = threading.Barrier(4, timeout=10)

        def probe_fn(h):
            barrier.wait()                                     # returns only when all four are inside at once
            return ""
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = O.main(["--hosts", "a,b,c,d"], probe_fn=probe_fn)
        self.assertEqual(rc, 0)


class ProbeScript(unittest.TestCase):
    """the PROBE shell itself, driven with fake docker / systemctl / ps on PATH (both ways)"""

    def run_probe(self, unit_state, driver_line, service_state=None, ps_rc=0, mounts=None, with_labels=True):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        tmp = tmp.name

        def tool(name, body):
            p = os.path.join(tmp, name)
            with open(p, "w") as fh:
                fh.write("#!/bin/bash\n" + body)
            os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR)
        mnt = "\n".join(mounts or [])
        mntfile = os.path.join(tmp, "mnts")
        open(mntfile, "w").write(mnt + ("\n" if mnt else ""))
        tool("docker", 'case "$1" in ps) [ %d -ne 0 ] && { echo "Cannot connect to the Docker daemon" >&2; exit %d; }; echo c1; echo c2;;'
             ' inspect) c=${@: -1}; f=$3;'
             ' case "$f" in *ot.unit*) if [ $c = c1 ] && [ %d = 1 ]; then echo oth-ubuntu-1; else echo; fi;;'
             ' *.Name*) echo /name-$c;; *StartedAt*) echo 2026-12-16T12:55:00Z;;'
             ' *Mounts*) [ $c = c1 ] && cat %s;; *) echo;; esac;; esac\n' % (ps_rc, ps_rc, 1 if with_labels else 0, mntfile))
        tool("systemctl", 'case "$*" in *.service) echo %s;; *) echo %s;; esac\n' % (service_state or unit_state, unit_state))
        tool("ps", 'echo "%s"\n' % driver_line)
        env = dict(os.environ, PATH=tmp + os.pathsep + os.environ["PATH"])
        r = subprocess.run(["bash", "-s"], input=O.PROBE, capture_output=True, text=True, env=env)
        return r

    def probe(self, *a, **k):
        r = self.run_probe(*a, **k)
        return O.parse("h", r.stdout)

    def test_inactive_and_no_driver(self):
        o, u = self.probe("inactive", "bash unrelated")
        self.assertEqual([x["container"] for x in o], ["name-c1"])
        self.assertEqual(u, ["name-c2"])

    def test_active_unit(self):
        o, u = self.probe("active", "bash unrelated")
        self.assertEqual(o, [])
        self.assertEqual(u, ["name-c2"])

    def test_unit_running_as_a_service_is_not_an_orphan(self):
        self.assertEqual(self.probe("inactive", "bash unrelated", service_state="active")[0], [])

    def test_unit_running_as_a_scope_is_not_an_orphan(self):
        self.assertEqual(self.probe("active", "bash unrelated", service_state="inactive")[0], [])

    def test_a_unit_with_no_state_reads_none_and_is_an_orphan(self):
        r = self.run_probe("", "bash unrelated")
        self.assertIn("\tnone\t", r.stdout)
        self.assertEqual(len(O.parse("h", r.stdout)[0]), 1)

    def test_the_containers_own_docker_run_line_is_not_a_driver(self):
        o, _u = self.probe("inactive", "/usr/bin/docker run --label=ot.unit=oth-ubuntu-1 --name x\ngrep -F oth-ubuntu-1")
        self.assertEqual([x["container"] for x in o], ["name-c1"])

    def test_driver_process_present(self):
        self.assertEqual(self.probe("inactive", "python3 stage2_close.py oth-ubuntu-1 run")[0], [])

    def test_docker_ps_failure_exits_nonzero_and_prints_no_rows(self):
        r = self.run_probe("inactive", "bash unrelated", ps_rc=1)
        self.assertEqual(r.returncode, 3)
        self.assertEqual(r.stdout, "")
        self.assertIsNone(O.probe("h", run=lambda cmd, **kw: subprocess.run(["bash", "-s"], input=O.PROBE, capture_output=True, text=True,
                                                                           env=dict(os.environ, PATH=self._path_with_failing_docker()))))

    def _path_with_failing_docker(self):
        d = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__("shutil").rmtree(d, ignore_errors=True))
        p = os.path.join(d, "docker")
        open(p, "w").write("#!/bin/bash\nexit 1\n")
        os.chmod(p, 0o755)
        return d + os.pathsep + os.environ["PATH"]

    def test_last_log_is_the_newest_log_within_two_levels_across_all_mounts_and_paths_with_spaces(self):
        base = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__("shutil").rmtree(base, ignore_errors=True))
        m1, m2 = os.path.join(base, "run dir one "), os.path.join(base, "two")
        os.makedirs(os.path.join(m1, "a", "deep"))
        os.makedirs(m2)

        def mk(path, ts):
            open(path, "w").write("x")
            os.utime(path, (ts, ts))
        import calendar
        t = lambda d: calendar.timegm((2026, 12, d, 10, 0, 0))
        mk(os.path.join(m1, "old.log"), t(1))                    # oldest, in a mount with a space
        mk(os.path.join(m1, "a", "mid.log"), t(12))              # depth 2: counts, and is the newest counted
        mk(os.path.join(m1, "a", "deep", "toodeep.log"), t(20))  # depth 3: must not count
        mk(os.path.join(m1, "newer.txt"), t(25))                 # not *.log: must not count
        mk(os.path.join(m2, "newest.log"), t(9))                 # second mount: counts
        o, _ = self.probe("inactive", "bash unrelated", mounts=[m1, m2])
        import time
        self.assertEqual(o[0]["last_log"], time.strftime("%Y-%m-%d_%H:%M", time.localtime(t(12))))
        self.assertEqual(o[0]["mount"], "%s,%s" % (m1, m2))
        o2, _ = self.probe("inactive", "bash unrelated", mounts=[])
        self.assertEqual(o2[0]["last_log"], "none")


if __name__ == "__main__":
    unittest.main()
