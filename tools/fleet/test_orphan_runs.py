"""orphan_runs.py: a container whose ot-run unit is inactive and has no driver is an orphan; an active unit, a live driver, or no label is not."""
import os
import stat
import subprocess
import sys
import tempfile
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


class Main(unittest.TestCase):
    def run_main(self, probes, extra=()):
        posted = []
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["OT_ORPHAN_RUNS_STATE"] = os.path.join(tmp, "s.json")
            O.STATE = os.path.join(tmp, "s.json")
            args = ["--hosts", ",".join(probes)] + list(extra)
            import io
            import contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = O.main(args, probe_fn=lambda h: probes[h], post_fn=posted.append)
                if "--post" in extra:
                    O.main(args, probe_fn=lambda h: probes[h], post_fn=posted.append)       # unchanged set: no second post
        return rc, buf.getvalue(), posted

    def test_report_names_unit_host_age_last_write_and_posts_once(self):
        rc, out, posted = self.run_main({"epyc8": row("dpkit-a", "oth-ubuntu-1", "inactive", 0, 120), "epyc7": row("ok", "oth-ubuntu-2", "active", 3)}, ["--post"])
        self.assertEqual(rc, 0)
        self.assertIn("epyc8 unit oth-ubuntu-1 container dpkit-a age 2.0 h last log write 2026-12-16_23:47", out)
        self.assertNotIn("oth-ubuntu-2", out)
        self.assertEqual(len(posted), 1)

    def test_unreadable_host_is_never_clean(self):
        rc, out, _ = self.run_main({"epyc9": None})
        self.assertIn("UNREADABLE hosts (not clean): epyc9", out)

    def test_unlabeled_counted_per_host(self):
        _, out, _ = self.run_main({"intel3": row("a", "", "-", 0) + "\n" + row("b", "", "-", 0)})
        self.assertIn("unlabeled", out)
        self.assertIn("intel3 2", out)
        self.assertIn("0 container(s)", out)


class ProbeScript(unittest.TestCase):
    """the PROBE shell itself, driven with fake docker / systemctl / ps on PATH (both ways)"""

    def run_probe(self, unit_state, driver_line, service_state=None):
        with tempfile.TemporaryDirectory() as tmp:
            def tool(name, body):
                p = os.path.join(tmp, name)
                with open(p, "w") as fh:
                    fh.write("#!/bin/bash\n" + body)
                os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR)
            tool("docker", 'case "$1" in ps) echo c1; echo c2;; inspect) c=${@: -1}; f=$3;'
                 ' case "$f" in *ot.unit*) if [ $c = c1 ]; then echo oth-ubuntu-1; else echo; fi;; *.Name*) echo /name-$c;; *StartedAt*) echo 2026-12-16T12:55:00Z;; *) echo;; esac;; esac\n')
            tool("systemctl", 'case "$*" in *.service) echo %s;; *) echo %s;; esac\n' % (service_state or unit_state, unit_state))
            tool("ps", 'echo "%s"\n' % driver_line)
            env = dict(os.environ, PATH=tmp + os.pathsep + os.environ["PATH"])
            r = subprocess.run(["bash", "-s"], input=O.PROBE, capture_output=True, text=True, env=env)
            return O.parse("h", r.stdout)

    def test_inactive_and_no_driver(self):
        o, u = self.run_probe("inactive", "bash unrelated")
        self.assertEqual([x["container"] for x in o], ["name-c1"])
        self.assertEqual(u, ["name-c2"])

    def test_active_unit(self):
        o, u = self.run_probe("active", "bash unrelated")
        self.assertEqual(o, [])
        self.assertEqual(u, ["name-c2"])

    def test_unit_running_as_a_service_is_not_an_orphan(self):
        o, _u = self.run_probe("inactive", "bash unrelated", service_state="active")
        self.assertEqual(o, [])

    def test_unit_running_as_a_scope_is_not_an_orphan(self):
        o, _u = self.run_probe("active", "bash unrelated", service_state="inactive")
        self.assertEqual(o, [])

    def test_the_containers_own_docker_run_line_is_not_a_driver(self):
        o, _u = self.run_probe("inactive", "/usr/bin/docker run --label=ot.unit=oth-ubuntu-1 --name x\ngrep -F oth-ubuntu-1")
        self.assertEqual([x["container"] for x in o], ["name-c1"])

    def test_driver_process_present(self):
        o, _u = self.run_probe("inactive", "python3 stage2_close.py oth-ubuntu-1 run")
        self.assertEqual(o, [])


if __name__ == "__main__":
    unittest.main()
