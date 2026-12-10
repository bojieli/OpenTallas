"""ot-run SPILL copy paths (OTRUN-SPILL 2026-10-19).

Bug (MU-SLICE-GATE 10-19 ~04:05): two jobs of one lane spilled ot-epyc5 -> ot-epyc6 at the same moment; the two concurrent
`tar --keep-newer-files -x` into the same tree failed ('Unexpected inconsistency when making directory'), ot-run said
"SPILL copy FAILED; NOT RUN there", but v8 wrote the spill marker only AFTER a successful copy, so the copy on ot-epyc6 was
UNMARKED: the next 120 s re-place ran the job there as a normal job and nothing copied its outputs back.

The tests run the real copy commands with a fake `ssh` that maps each host to its own directory tree."""
import importlib.machinery
import importlib.util
import json
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import patch

HERE = pathlib.Path(__file__).resolve().parent

FAKE_SSH = r'''#!/usr/bin/env python3
import os, subprocess, sys
a = sys.argv[1:]
while a and a[0] == "-o":
    a = a[2:]
host, cmd = a[0], " ".join(a[1:])
if host == "ot-garbage" and "tar " in cmd:   # a source whose stream breaks mid-copy (its manifest is src's)
    sys.stdout.buffer.write(b"\x28\xb5\x2f\xfd garbage" * 1000)
    sys.exit(0)
if host == "ot-garbage":
    host = "src"
hr = os.environ["OTST_BASE"] + "/h-" + host            # this host's "/"
tok = os.environ["OTST_TOKEN"]
cmd = cmd.replace(" -C / ", " -C %s " % hr).replace("cd / ", "cd %s " % hr).replace(tok, hr + tok)
sys.exit(subprocess.run(["bash", "-c", cmd]).returncode)
'''


FAKE_TAR = r'''#!/bin/bash
# GNU tar 1.35 with --keep-newer-files: every pre-existing directory member is an error (exit 2) though files extract fine
"${OTST_REAL_TAR:?missing system tar for spill fixture}" "$@"; rc=$?
if [ -n "$OTST_TAR135" ] && [[ " $* " == *" -xf "* ]]; then
  for p in $OTST_TAR135; do echo "tar: $p: Unexpected inconsistency when making directory" >&2; done
  echo "tar: Exiting with failure status due to previous errors" >&2; exit 2
fi
exit $rc
'''


def load():
    loader = importlib.machinery.SourceFileLoader("ot_run_mod", str(HERE / "ot-run"))
    spec = importlib.util.spec_from_loader("ot_run_mod", loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


class Spill(unittest.TestCase):
    def setUp(self):
        self.base = tempfile.mkdtemp(prefix="otst-")
        b = os.path.join(self.base, "bin")
        os.makedirs(b)
        open(os.path.join(b, "ssh"), "w").write(FAKE_SSH)
        os.chmod(os.path.join(b, "ssh"), 0o755)
        open(os.path.join(b, "tar"), "w").write(FAKE_TAR)
        os.chmod(os.path.join(b, "tar"), 0o755)
        self.env = dict(os.environ)
        # A non-interactive shell can prepend fleet shims after this fixture sets PATH.
        # Find the system executable without searching any fixture or job shims.
        real_tar = shutil.which("tar", path=os.defpath)
        assert real_tar is not None, "spill tests require system tar"
        os.environ["OTST_REAL_TAR"] = os.path.realpath(real_tar)
        os.environ["PATH"] = b + os.pathsep + os.environ["PATH"]
        self.tok = "/OTSTROOT-%s/" % os.path.basename(self.base)
        os.environ["OTST_TOKEN"] = self.tok
        os.environ["OTST_BASE"] = self.base
        self.m = load()
        st = os.path.join(self.base, "state")
        self.m.SPILL_PENDING = os.path.join(st, "pending")
        self.m.SPILL_STUCK_LOG = os.path.join(st, "stuck.log")
        self.m.SIGNAL_LOG = os.path.join(st, "signals.log")
        self.root = self.tok + "lane"           # the lane root as every host names it
        self.stamps = []
        src = self.host("src")
        for i in range(200):
            os.makedirs(f"{src}/d{i}/b/c")
            open(f"{src}/d{i}/b/c/f", "w").write("x")

    def tearDown(self):
        os.environ.clear()
        os.environ.update(self.env)
        for s in self.stamps:
            for p in (s, s + ".done"):
                if os.path.exists(p):
                    os.unlink(p)
        shutil.rmtree(self.base, ignore_errors=True)

    def host(self, h):
        return f"{self.base}/h-{h}{self.tok}lane"

    def stamp(self):
        s = f"/tmp/ot-run-spill.otst-{os.getpid()}-{len(self.stamps)}-{os.path.basename(self.base)}"
        self.stamps.append(s)
        return s

    def fwd(self, src, dst, stamp):
        return self.m.spill_copy_fwd(src, dst, [self.root], stamp)

    def test_source_only_lease_does_not_hide_nested_keeps(self):
        pathlib.Path(self.host("src"), ".keep").write_text("hub owned")
        pathlib.Path(self.host("src"), "d0", ".keep").write_text("separate worker protection")
        r = self.m.spill_copy_fwd("src", "dst", [self.root], self.stamp(),
                                  source_only_paths=(self.root + "/.keep",))
        self.assertEqual(r.returncode, 0, r.stderr[-300:])
        self.assertEqual(pathlib.Path(self.host("src"), ".keep").read_text(), "hub owned")
        self.assertFalse(pathlib.Path(self.host("dst"), ".keep").exists())
        self.assertEqual(pathlib.Path(self.host("dst"), "d0", ".keep").read_text(),
                         "separate worker protection")

    def test_spill_release_requires_successful_caller_verification(self):
        events = []

        def copy_back(*_, **__):
            events.append("copy")
            return True, ""

        def verify(_):
            events.append("verify")
            raise ValueError("bad receipt")

        with patch.multiple(self.m,
                            admit_first_ok=lambda *_: True,
                            spill_room=lambda *_, **__: (True, ""),
                            spill_room_release=lambda *_: None,
                            run=lambda *_, **__: (0, True),
                            spill_copy_back=copy_back,
                            spill_drop_stage=lambda *_: events.append("drop")):
            # A successful transport is not a validated placement receipt.
            with patch.object(self.m, "spill_copy_fwd",
                              return_value=SimpleNamespace(returncode=0, sent=0, stderr="")):
                with self.assertRaisesRegex(ValueError, "bad receipt"):
                    self.m.spill_run("src", "dst", [self.root], 1, 8, ["bash"], self.root, 5,
                                     lambda *_: None, verify_copyback=verify)
                self.assertEqual(events, ["copy", "verify"])
                events.clear()
                self.assertEqual(self.m.spill_run("src", "dst", [self.root], 1, 8, ["bash"],
                                                 self.root, 5, lambda *_: None,
                                                 verify_copyback=lambda _: events.append("verify")), 0)
                self.assertEqual(events, ["copy", "verify", "drop"])

    def test_incremental_respill_sends_only_changes(self):
        """v10 (FLEET-PLACE): a lane re-spilled to a host holding its copy sends only what changed"""
        r = self.fwd("src", "dst", self.stamp())
        self.assertEqual(r.returncode, 0, r.stderr[-300:])
        self.assertGreaterEqual(r.sent, 600)                  # 200 x (3 dirs + 1 file) + root
        r = self.fwd("src", "dst", self.stamp())
        self.assertEqual((r.returncode, r.sent), (0, 0), r.stderr[-300:])
        import time as _t
        _t.sleep(1.1)
        open(self.host("src") + "/d7/b/c/f", "w").write("changed")
        os.makedirs(self.host("src") + "/new/empty")
        open(self.host("dst") + "/d8/b/c/f", "w").write("dst newer")   # newer on dst: never clobbered
        r = self.fwd("src", "dst", self.stamp())
        self.assertEqual((r.returncode, r.sent), (0, 3), r.stderr[-300:])    # d7 file + new + new/empty
        self.assertEqual(open(self.host("dst") + "/d7/b/c/f").read(), "changed")
        self.assertEqual(open(self.host("dst") + "/d8/b/c/f").read(), "dst newer")
        self.assertTrue(os.path.isdir(self.host("dst") + "/new/empty"))

    def test_concurrent_spills_of_one_lane_both_copy(self):
        """the MU-SLICE-GATE race: two spills of the same lane to the same host at once"""
        out = {}
        ts = [threading.Thread(target=lambda k: out.__setitem__(k, self.fwd("src", "dst", self.stamp())), args=(k,)) for k in (0, 1)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual([out[0].returncode, out[1].returncode], [0, 0], [out[0].stderr[-300:], out[1].stderr[-300:]])
        self.assertTrue(os.path.exists(self.host("dst") + "/d199/b/c/f"))
        self.assertTrue(os.path.exists(self.host("dst") + "/" + self.m.SPILL_MARK))

    def test_concurrent_preparation_never_refuses_its_own_copy(self):
        """FLOW-OPS-R2 11-22: the unmarked-root check + mkdir + marker runs under the per-lane flock, so a second spill of the
        same lane cannot see the root between mkdir and the marker write (flaky OT_SPILL_REAL under load)"""
        dcmd = shlex.split(self.m.spill_fwd_cmd("src", "dst", [self.root], "/tmp/stamp").split(" BatchMode=yes dst ", 1)[1])[0]
        toks = shlex.split(dcmd)
        self.assertEqual((toks[0], toks[1], toks[2], toks[3], toks[5]), ("flock", self.m.spill_lock([self.root]), "bash", "-c", "&&"))
        self.assertIn("OT_SPILL_REAL", toks[4])

    def test_tar135_existing_directory_errors_are_not_a_failure(self):
        """tar 1.35 + --keep-newer-files fails on every existing directory (the real MU-SLICE-GATE trigger: a second
        spill of the lane to a host holding a copy); only that error, for a path that IS a directory, is forgiven"""
        os.environ["OTST_TAR135"] = "tmp usr/bin"            # directories ("/tmp", "/usr/bin" exist)
        r = self.fwd("src", "dst", self.stamp())
        self.assertEqual(r.returncode, 0, r.stderr[-300:])
        self.assertTrue(os.path.exists(self.stamps[-1]))
        os.environ["OTST_TAR135"] = "tmp tmp/ot-run-no-such-dir-otst"   # one is not a directory: a real failure
        r = self.fwd("src", "dst", self.stamp())
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("ot-run-no-such-dir-otst", r.stderr)
        self.assertFalse(os.path.exists(self.stamps[-1]))

    def test_failed_copy_leaves_a_marked_tree(self):
        """a copy that fails mid-stream must leave the dst tree MARKED, so normal placement never runs a job on it"""
        r = self.fwd("ot-garbage", "dst", self.stamp())
        self.assertNotEqual(r.returncode, 0)
        self.assertTrue(os.path.isdir(self.host("dst")))
        self.assertEqual(open(self.host("dst") + "/" + self.m.SPILL_MARK).read().strip(), "ot-garbage")
        self.assertFalse(os.path.exists(self.stamps[-1]))

    def test_real_lane_on_dst_is_refused(self):
        """an unmarked lane root on dst is real data there: never marked, never overwritten"""
        os.makedirs(self.host("dst"))
        open(self.host("dst") + "/mine", "w").write("real")
        r = self.fwd("src", "dst", self.stamp())
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("OT_SPILL_REAL", r.stderr)
        self.assertFalse(os.path.exists(self.host("dst") + "/" + self.m.SPILL_MARK))
        self.assertFalse(os.path.exists(self.host("dst") + "/d0"))

    def test_back_copy_keeps_stamp_until_success(self):
        st = self.stamp()
        self.assertEqual(self.fwd("src", "dst", st).returncode, 0)
        os.makedirs(self.host("dst") + "/out")
        open(self.host("dst") + "/out/result.txt", "w").write("PASS")
        os.chmod(self.host("src"), 0o555)             # src cannot take the outputs: the copy fails, the stamp stays
        try:
            self.m.SPILL_BACK_TRIES = 1
            ok, err = self.m.spill_copy_back("src", "dst", [self.root], st)
        finally:
            os.chmod(self.host("src"), 0o755)
        self.assertFalse(ok)
        self.assertTrue(os.path.exists(st), "v8 removed the stamp even when the src side failed")
        ok, err = self.m.spill_copy_back("src", "dst", [self.root], st)
        self.assertTrue(ok, err)
        self.assertEqual(open(self.host("src") + "/out/result.txt").read(), "PASS")
        self.assertFalse(os.path.exists(self.host("src") + "/" + self.m.SPILL_MARK))
        self.assertFalse(os.path.exists(st))

    def test_retry_replaces_a_partial_the_dead_copy_left(self):
        # AUTOCLEAN-3 11-07, t36 6_1_fill.odb: the partial is newer than its source, --keep-newer-files would skip it for good
        st = self.stamp()
        self.assertEqual(self.fwd("src", "dst", st).returncode, 0)
        os.makedirs(self.host("dst") + "/out")
        full = "x" * 5000
        open(self.host("dst") + "/out/final.odb", "w").write(full)
        os.makedirs(self.host("src") + "/out")
        open(self.host("src") + "/out/final.odb", "w").write(full[:2000])
        future = os.path.getmtime(self.host("dst") + "/out/final.odb") + 3600
        os.utime(self.host("src") + "/out/final.odb", (future, future))
        ok, err = self.m.spill_copy_back("src", "dst", [self.root], st)
        self.assertTrue(ok, err)
        self.assertEqual(open(self.host("src") + "/out/final.odb").read(), full)

    def test_a_file_written_on_src_on_purpose_stays(self):
        st = self.stamp()
        self.assertEqual(self.fwd("src", "dst", st).returncode, 0)
        os.makedirs(self.host("dst") + "/out")
        open(self.host("dst") + "/out/r.txt", "w").write("old result, longer")
        os.makedirs(self.host("src") + "/out")
        open(self.host("src") + "/out/r.txt", "w").write("new")
        future = os.path.getmtime(self.host("dst") + "/out/r.txt") + 3600
        os.utime(self.host("src") + "/out/r.txt", (future, future))
        ok, err = self.m.spill_copy_back("src", "dst", [self.root], st)
        self.assertTrue(ok, err)
        self.assertEqual(open(self.host("src") + "/out/r.txt").read(), "new")

    def test_sweep_copies_back_for_a_dead_client(self):
        """a client killed while its spilled run went on (session limit): the sweep copies the outputs back"""
        st = self.stamp()
        self.assertEqual(self.fwd("src", "dst", st).returncode, 0)
        open(self.host("dst") + "/late.txt", "w").write("late")
        dead = subprocess.Popen(["true"])
        dead.wait()
        self.m.pending_write(dict(tag="t1", pid=dead.pid, src="src", dst="dst", roots=[self.root], stamp=st, unit=None, t=0, cmd="x"))
        self.assertEqual(self.m.spill_sweep(say=lambda m: None), 0)
        self.assertEqual(open(self.host("src") + "/late.txt").read(), "late")
        self.assertTrue(os.path.exists(os.path.join(self.m.SPILL_PENDING, "t1.done")))

    def test_sweeper_preserves_imported_client_and_active_scope(self):
        stamp = self.stamp()
        self.assertEqual(self.fwd("src", "dst", stamp).returncode, 0)
        pathlib.Path(self.host("dst"), "late.txt").write_text("exact completed output")
        pid = os.getpid()
        self.assertFalse(self.m.pid_alive(pid), "a Python API caller lacks an ot-run argv")
        start = self.m._proc_start_ticks(pid)
        unit = "oth-ubuntu-123-1790000000"
        rec = dict(tag="api", pid=pid, pid_start=start, src="src", dst="dst",
                   roots=[self.root], stamp=stamp, unit=unit, t=0, cmd="x")
        self.m.pending_write(rec)

        probe = SimpleNamespace(returncode=0, stdout="active\ninactive\n")
        original_ssh = self.m.ssh_sh
        calls = []

        def ssh(host, cmd, **kwargs):
            if cmd.startswith("systemctl --user is-active"):
                calls.append((host, cmd))
                return probe
            return original_ssh(host, cmd, **kwargs)

        with patch.object(self.m, "ssh_sh", side_effect=ssh):
            self.assertEqual(self.m.spill_sweep(say=lambda _: None), 1)
            self.assertEqual(calls, [], "the exact live PID owns the pending record")

            self.m.pending_write(dict(rec, pid_start=start - 1))
            self.assertEqual(self.m.spill_sweep(say=lambda _: None), 1)
            self.assertEqual(calls, [("dst", f"systemctl --user is-active {unit}.scope {unit}.service")])
            self.assertTrue(pathlib.Path(stamp).exists())
            self.assertFalse(pathlib.Path(self.host("src"), "late.txt").exists())

            probe.returncode, probe.stdout = 255, ""
            self.assertEqual(self.m.spill_sweep(say=lambda _: None), 1)
            self.assertTrue(pathlib.Path(stamp).exists())

            probe.returncode, probe.stdout = 3, "inactive\ninactive\n"
            self.assertEqual(self.m.spill_sweep(say=lambda _: None), 0)
        self.assertFalse(pathlib.Path(stamp).exists())
        self.assertEqual(pathlib.Path(self.host("src"), "late.txt").read_text(), "exact completed output")

    def test_sweep_skips_a_live_client(self):
        self.m.pending_write(dict(tag="t2", pid=os.getpid(), src="src", dst="dst", roots=[self.root], stamp="/nonexistent",
                                  unit=None, t=0, cmd="x"))
        self.m.pid_alive = lambda pid: True
        self.assertEqual(self.m.spill_sweep(say=lambda m: None), 1)
        self.assertTrue(os.path.exists(os.path.join(self.m.SPILL_PENDING, "t2.json")))


if __name__ == "__main__":
    unittest.main()
