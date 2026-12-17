"""FLEET-FIX 12-17: the recent-write guard tests mtime OR ctime.  Data that was copied / restored WITH ITS ORIGINAL mtimes (cp -p / cp -a, rsync -a, tar x,
hard-link restores) has no file written "in the last 15 min" by mtime, yet it is new; ot-sweep deleted exactly such directories (SIGN-QC-HEAD-R2
handoff_stage2_freeze and mdrc_i12 on epyc7, 05:08Z).  ctime moves on every copy / link / chmod / rename and cannot be set by the copier."""
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_delete_guard as G  # noqa: E402
import ot_sweep as SW  # noqa: E402

OLD = time.time() - 5 * 86400


def make_old_source(root):
    src = Path(root) / "src"
    (src / "sub").mkdir(parents=True)
    for rel in ("a.odb", "sub/b.def"):
        p = src / rel
        p.write_bytes(b"x" * 4096)
        os.utime(p, (OLD, OLD))
    os.utime(src / "sub", (OLD, OLD))
    os.utime(src, (OLD, OLD))
    return src


def newest_mtime(d):
    return max(os.lstat(os.path.join(dp, f)).st_mtime for dp, _dn, fn in os.walk(d) for f in fn)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.src = make_old_source(self.tmp.name)
        self.dst = Path(self.tmp.name) / "dst"

    def refused(self, minutes=15):
        return G.recent_write_refusal(str(self.dst), minutes=minutes)

    def assert_old_mtime_new_ctime(self):
        self.assertLess(time.time() - newest_mtime(self.dst), 5 * 86400 + 60)       # the fixture really has OLD mtimes ...
        self.assertGreater(time.time() - newest_mtime(self.dst), 4 * 86400)
        self.assertLess(time.time() - max(os.lstat(os.path.join(dp, f)).st_ctime for dp, _d, fn in os.walk(self.dst) for f in fn), 120)   # ... and a fresh ctime


class CopiedWithOriginalMtimes(Base):
    def test_cp_a_copy_is_refused(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        self.assert_old_mtime_new_ctime()
        why = self.refused()
        self.assertIsNotNone(why)
        self.assertIn("mtime or ctime", why)

    def test_cp_p_copy_is_refused(self):
        subprocess.run(["cp", "-rp", str(self.src), str(self.dst)], check=True)
        self.assert_old_mtime_new_ctime()
        self.assertIsNotNone(self.refused())

    @unittest.skipUnless(shutil.which("rsync"), "no rsync")
    def test_rsync_a_copy_is_refused(self):
        subprocess.run(["rsync", "-a", str(self.src) + "/", str(self.dst) + "/"], check=True)
        self.assert_old_mtime_new_ctime()
        self.assertIsNotNone(self.refused())

    def test_tar_extract_with_original_mtimes_is_refused(self):
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w") as t:
            t.add(str(self.src), arcname="dst")
        buf.seek(0)
        with tarfile.open(fileobj=buf) as t:
            t.extractall(self.tmp.name)                       # tarfile restores the archived mtimes
        self.assert_old_mtime_new_ctime()
        self.assertIsNotNone(self.refused())

    def test_hard_link_restore_is_refused(self):
        # the SIGN-QC-HEAD-R2 restore: "evidence tar + hard links, same shas"; creating a link updates the inode's ctime
        shutil.copytree(self.src, self.dst, copy_function=os.link)
        os.utime(self.dst, (OLD, OLD))
        self.assert_old_mtime_new_ctime()
        self.assertIsNotNone(self.refused())

    def test_the_mtime_only_rule_was_blind_to_all_of_them(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        old = G.RECENT_CTIME
        try:
            G.RECENT_CTIME = False                            # OT_GUARD_RECENT_CTIME=0: the former mtime-only rule
            self.assertIsNone(self.refused())
        finally:
            G.RECENT_CTIME = old


class IdleStillPasses(Base):
    def test_a_dir_idle_by_mtime_and_ctime_passes(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        time.sleep(1.4)
        self.assertIsNone(self.refused(minutes=0.01))        # 0.6 s window: both times are older than that now

    def test_a_fresh_write_is_refused_as_before(self):
        (self.dst).mkdir()
        (self.dst / "new.log").write_text("x")
        self.assertIn("written in the last", self.refused())

    def test_the_sweep_histogram_still_classes_the_new_wording_as_recent_write(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        self.assertEqual(SW._cls(self.refused()), "recent-write")


class LanePostGuardIsSaidAloud(unittest.TestCase):
    def test_inactive_on_a_host_without_the_hub_posts_dir(self):
        with tempfile.TemporaryDirectory() as home:
            old = os.environ.get("HOME")
            os.environ["HOME"] = home
            try:
                self.assertFalse(SW.lane_post_guard_active())
                os.makedirs(os.path.join(home, "coord/lanes/posts"))
                self.assertTrue(SW.lane_post_guard_active())
            finally:
                os.environ["HOME"] = old

    def test_run_warns_on_stderr_and_records_it_in_the_summary(self):
        import argparse
        import contextlib
        import json
        with tempfile.TemporaryDirectory() as home:
            root = Path(home) / "srv" / "claude"
            (root / "LANE").mkdir(parents=True)
            log = Path(home) / "log.jsonl"
            old = os.environ.get("HOME")
            os.environ["HOME"] = home
            try:
                a = argparse.Namespace(roots=str(root), log=str(log), max_seconds=60, apply=False)
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    SW.run(a)
            finally:
                os.environ["HOME"] = old
            self.assertIn("lane-post protection", err.getvalue())
            self.assertIn("INACTIVE", err.getvalue())
            rows = [json.loads(l) for l in log.read_text().splitlines()]
            self.assertTrue([r for r in rows if r.get("summary") and "INACTIVE" in r.get("lane_post_guard", "")])


if __name__ == "__main__":
    unittest.main()
