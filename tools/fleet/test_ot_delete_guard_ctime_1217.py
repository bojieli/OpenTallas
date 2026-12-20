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



def make_old_source(root):
    OLD = time.time() - 5 * 86400                      # taken per fixture: a module-level value goes stale during a long suite run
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
        old = (G.RECENT_CTIME, G.KEEP_MARKERS)      # OWNER RULE 6 (COORD 12-18): the copied-data clause is opt-in now
        G.RECENT_CTIME = True
        self.addCleanup(lambda: setattr(G, 'RECENT_CTIME', old[0]))
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.src = make_old_source(self.tmp.name)
        self.dst = Path(self.tmp.name) / "dst"

    def refused(self, minutes=15):
        return G.recent_write_refusal(str(self.dst), minutes=minutes)

    def assert_old_mtime_new_ctime(self):
        self.assertLess(time.time() - newest_mtime(self.dst), 6 * 86400)       # the fixture really has OLD mtimes ...
        self.assertGreater(time.time() - newest_mtime(self.dst), 4 * 86400)
        self.assertLess(time.time() - max(os.lstat(os.path.join(dp, f)).st_ctime for dp, _d, fn in os.walk(self.dst) for f in fn), 120)   # ... and a fresh ctime


class CopiedWithOriginalMtimes(Base):
    def test_cp_a_copy_is_refused(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        self.assert_old_mtime_new_ctime()
        why = self.refused()
        self.assertIsNotNone(why)
        self.assertIn("copied, restored or relinked", why)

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
        os.utime(self.dst, (time.time() - 5 * 86400,) * 2)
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
    def at(self, minutes_later):
        """the guard's clock moved on by this many minutes (the G.CLOCK seam: ctime cannot be set back)"""
        old = G.CLOCK
        G.CLOCK = lambda: time.time() + minutes_later * 60
        self.addCleanup(setattr, G, "CLOCK", old)

    def test_a_copy_is_protected_for_180_minutes_by_ctime_then_idle(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        for m in (20, 100, 170):                              # mtime is 5 days old, ctime m min old: inside the 180 min copied-data window
            self.at(m)
            self.assertIn("copied, restored or relinked", self.refused(), "+%d min" % m)
        self.at(190)                                          # ctime 190 min old: outside it
        self.assertIsNone(self.refused())

    def test_a_plain_write_is_idle_after_15_minutes_not_180(self):
        # PR-REVIEW-175 round 2: ctime moves WITH mtime on a plain write, so a ctime-only window refused every write for 180 min
        self.dst.mkdir()
        (self.dst / "new.log").write_text("x")
        for m, refused in ((5, True), (14, True), (20, False), (60, False), (170, False), (190, False)):
            self.at(m)
            self.assertEqual(self.refused() is not None, refused, "+%d min" % m)

    def test_the_mtime_window_stays_15_minutes(self):
        self.dst.mkdir()
        (self.dst / "new.log").write_text("x")
        os.utime(self.dst / "new.log", None)
        self.at(10)
        self.assertIn("written in the last", self.refused())  # mtime 10 min old < 15: only the mtime clause can refuse a plain write
        self.at(20)
        self.assertIsNone(self.refused())

    def test_an_old_mtime_set_after_a_write_is_the_copied_class(self):
        # touch -d <old> / utime after the write: ctime fresh, mtime old -> refused for the copy window, idle after it
        self.dst.mkdir()
        f = self.dst / "x.odb"
        f.write_text("x")
        os.utime(f, (time.time() - 5 * 86400,) * 2)
        self.at(20)
        self.assertIn("copied, restored or relinked", self.refused())
        self.at(190)
        self.assertIsNone(self.refused())

    def test_chmod_of_an_old_file_is_the_copied_class(self):
        self.dst.mkdir()
        f = self.dst / "x.odb"
        f.write_text("x")
        os.utime(f, (time.time() - 5 * 86400,) * 2)
        os.utime(self.dst, (time.time() - 5 * 86400,) * 2)
        os.chmod(f, 0o600)                                    # ctime moves, mtime does not
        self.at(100)
        self.assertIn("copied, restored or relinked", self.refused())

    def test_a_fresh_write_is_refused_as_before(self):
        (self.dst).mkdir()
        (self.dst / "new.log").write_text("x")
        self.assertIn("written in the last", self.refused())

    def test_the_ctime_window_is_never_narrower_than_the_mtime_window(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        self.at(400)
        self.assertIn("copied, restored or relinked", self.refused(minutes=600))       # an OT_GUARD_RECENT_MIN of 10 h also widens the copied-data window
        self.assertIsNone(self.refused(minutes=15))

    def test_the_sweep_histogram_still_classes_both_wordings_as_recent_write(self):
        subprocess.run(["cp", "-a", str(self.src), str(self.dst)], check=True)
        self.assertEqual(SW._cls(self.refused()), "recent-write")
        shutil.rmtree(self.dst)
        self.dst.mkdir()
        (self.dst / "n.log").write_text("x")
        self.assertEqual(SW._cls(self.refused()), "recent-write")


class GuardModeIsRecorded(unittest.TestCase):
    def test_mode_names(self):
        old = G.RECENT_CTIME
        try:
            G.RECENT_CTIME = True
            self.assertEqual(G.recent_guard_mode(), "mtime+ctime")
            G.RECENT_CTIME = False
            self.assertEqual(G.recent_guard_mode(), "mtime-only")
        finally:
            G.RECENT_CTIME = old

    def run_sweep(self, mtime_only):
        import argparse
        import contextlib
        import json
        with tempfile.TemporaryDirectory() as home:
            root = Path(home) / "srv" / "claude"
            (root / "LANE").mkdir(parents=True)
            log = Path(home) / "log.jsonl"
            old_home, old_mode = os.environ.get("HOME"), G.RECENT_CTIME
            os.environ["HOME"] = home
            G.RECENT_CTIME = not mtime_only
            try:
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    SW.run(argparse.Namespace(roots=str(root), log=str(log), max_seconds=60, apply=False))
            finally:
                os.environ["HOME"] = old_home
                G.RECENT_CTIME = old_mode
            rows = [json.loads(line) for line in log.read_text().splitlines()]
            return err.getvalue(), [r for r in rows if r.get("summary")][0]

    def test_summary_row_records_the_mode_and_mtime_only_warns_loudly(self):
        err, row = self.run_sweep(mtime_only=False)
        self.assertEqual(row["recent_guard"], "mtime+ctime")
        self.assertNotIn("MTIME-ONLY", err)
        err, row = self.run_sweep(mtime_only=True)
        self.assertEqual(row["recent_guard"], "mtime-only")
        self.assertIn("MTIME-ONLY", err)
        self.assertIn("OT_GUARD_RECENT_CTIME=0", err)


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
        old_lp = SW.LANE_POST      # OWNER RULE 6: the lane-post hold is opt-in; the warning is about it
        SW.LANE_POST = True
        self.addCleanup(lambda: setattr(SW, 'LANE_POST', old_lp))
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


class SkewThreshold(Base):
    """PR-REVIEW-175 round 3: the 60 s skew separating a plain write (ctime ~ mtime) from the copied class (ctime ahead of mtime) is pinned on both sides"""
    def at(self, minutes_later):
        old = G.CLOCK
        G.CLOCK = lambda: time.time() + minutes_later * 60
        self.addCleanup(setattr, G, "CLOCK", old)

    def file_with_mtime_back(self, seconds):
        self.dst.mkdir()
        f = self.dst / "x.odb"
        f.write_text("x")
        t = time.time() - seconds
        os.utime(f, (t, t))                                    # ctime = now, mtime = now - seconds: the skew is `seconds`
        os.utime(self.dst, (t, t))
        return f

    def test_a_30_second_skew_is_a_plain_write_and_is_idle_after_15_minutes(self):
        self.file_with_mtime_back(30)
        self.at(20)                                            # mtime 20.5 min old: outside the mtime window
        self.assertIsNone(self.refused())

    def test_a_120_second_skew_is_the_copied_class_and_is_refused(self):
        self.file_with_mtime_back(120)
        self.at(20)
        why = self.refused()
        self.assertIsNotNone(why)
        self.assertIn("copied, restored or relinked", why)
        self.assertIn("ahead of mtime", why)

    def test_the_skew_is_the_configured_constant_and_the_boundary_is_60_seconds(self):
        self.assertEqual(G.RECENT_CTIME_SKEW_S, 60.0)
        self.file_with_mtime_back(61)
        self.at(20)
        self.assertIsNotNone(self.refused())

    def test_the_evidence_field_of_a_copied_hit_says_hit_and_of_an_idle_scan_says_none(self):
        self.file_with_mtime_back(120)
        self.at(20)
        G.EVID.pop("recent", None)
        self.assertIsNotNone(self.refused())
        self.assertEqual(G.EVID["recent"]["result"], "hit")
        shutil.rmtree(self.dst)
        self.file_with_mtime_back(30)
        G.EVID.pop("recent", None)
        self.assertIsNone(self.refused())
        self.assertEqual(G.EVID["recent"]["result"], "none")
