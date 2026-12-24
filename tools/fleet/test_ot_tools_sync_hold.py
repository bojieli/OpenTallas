"""RT/rt-hold: follow does not promote a main a hold line matches (COORD 12-24); real functions, tmp dirs, a real temporary git repo."""
import calendar
import json
import pathlib
import shutil
import subprocess
import tempfile
import time
import unittest
from unittest import mock

from test_ot_tools_sync_release import load

NOW = calendar.timegm((2026, 12, 24, 12, 0, 0))
FUT, PAST = "2026-12-25", "2026-12-23"


def g(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True).stdout.strip()


class Hold(unittest.TestCase):
    def setUp(self):
        self.m = m = load()
        self.t = t = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, t)
        m.RT, m.MQ = t / "rt", t / "mq"
        m.RT.mkdir()
        m.MQ.mkdir()
        self.logs = []
        m.log = self.logs.append
        r = m.REPO = t / "repo"
        r.mkdir()
        g(r, "init", "-q")
        g(r, "config", "user.email", "a@b")
        g(r, "config", "user.name", "a")
        self.c = []
        for i in range(3):
            g(r, "commit", "-q", "--allow-empty", "-m", f"c{i}")
            self.c.append(g(r, "rev-parse", "HEAD"))
        m.git = lambda *a, **k: g(r, *a) + "\n"

    def hold(self, *lines):
        (self.m.RT / "rt-hold").write_text("\n".join(lines) + "\n")

    def line(self, sha, until=FUT, reason="why", by="COORD"):
        return "\t".join((sha, until, reason, by))

    def match(self, full, cur=""):
        with mock.patch.object(self.m.time, "time", return_value=NOW):
            return self.m.hold_match(full, cur)

    def test_blocks_that_sha(self):
        self.hold(self.line(self.c[1][:12]))
        self.assertTrue(self.match(self.c[1]))
        self.assertFalse(self.match(self.c[0]))

    def test_ancestor_blocks_descendant(self):
        self.hold(self.line(self.c[1][:12]))
        self.assertTrue(self.match(self.c[2], self.c[0]))

    def test_ancestor_already_in_current_does_not_block(self):
        self.hold(self.line(self.c[1][:12]))
        self.assertFalse(self.match(self.c[2], self.c[1]))

    def test_expired_does_not_block(self):
        self.hold(self.line(self.c[1][:12], PAST), self.line("*", "2026-12-24T11:59Z"))
        self.assertFalse(self.match(self.c[1]))

    def test_until_minutes_and_day_end(self):
        self.hold(self.line("*", "2026-12-24T12:01Z"))
        self.assertTrue(self.match(self.c[0]))
        self.hold(self.line("*", "2026-12-24"))           # holds through the whole UTC day
        self.assertTrue(self.match(self.c[0]))

    def test_star_blocks_all(self):
        self.hold(self.line("*"))
        self.assertTrue(self.match(self.c[0]) and self.match(self.c[2]))

    def test_malformed_line_blocks_everything_comments_blank_ignored(self):
        self.hold("# comment", "", "   ", self.line(self.c[1][:12], PAST))
        self.assertFalse(self.match(self.c[0]))                       # comments / blanks / an expired valid line: no hold
        for bad in ("garbage", self.line("zz", FUT), self.line(self.c[1][:12], "tomorrow"), self.c[1][:12] + "\t" + FUT):
            with self.subTest(bad):
                self.hold(self.line(self.c[1][:12]), bad)             # typo line next to a valid one
                h = self.match(self.c[0])
                self.assertTrue(h and "HOLD-FILE MALFORMED LINE 2 in " in h[2] and bad.strip() in h[2], h)

    def test_malformed_line_follow_and_merge_hook_no_promotion(self):
        for via in ("follow", "hook"):
            with self.subTest(via):
                self.logs.clear()
                (self.m.RT / ".rt-hold-logged.json").unlink(missing_ok=True)
                self.hold(self.line(self.c[1][:12], PAST), "typo line")
                if via == "follow":
                    got = self.follow_locked_nofile(self.c[0], self.c[2])
                else:
                    got = self.hook(self.c[2], self.c[0])
                self.assertEqual(got, (0, []))
                self.assertTrue(any(l.startswith("follow: HOLD-FILE MALFORMED LINE 2 in ") and l.endswith("typo line; no promotion; rt/current stays " + self.c[0][:12])
                                    for l in self.logs), self.logs)

    def test_malformed_line_explicit_sync_bypasses_and_cli_refuses(self):
        m = self.m
        self.hold("typo line")
        calls = []
        m.sync_guarded = lambda *a, **k: calls.append(a) or 0
        m.current = lambda: ""
        with mock.patch("sys.argv", ["x", "sync", "--sha", self.c[1], "--no-hosts"]):
            self.assertEqual(m._main(), 0)
        self.assertEqual(len(calls), 1)
        self.assertTrue(any("WARNING" in l for l in self.logs))
        out = []
        for argv in (["add", self.c[1][:12], FUT, "x"], ["rm", self.c[1][:12]]):
            self.assertEqual(m.hold_cli(argv, out.append), 1)
        self.assertEqual((m.RT / "rt-hold").read_text(), "typo line\n")
        self.assertTrue(any("fix or delete that line by hand" in o for o in out))

    def test_missing_file_no_hold(self):
        self.assertFalse(self.match(self.c[1]))
        self.assertEqual(self.logs, [])

    def test_log_line_once_per_hour(self):
        h = (self.c[1][:12], FUT, "why", "COORD")
        self.assertTrue(self.m.hold_log_once(self.c[1], h, "cur123", now_ts=1000))
        self.assertFalse(self.m.hold_log_once(self.c[1], h, "cur123", now_ts=1060))
        self.assertTrue(self.m.hold_log_once(self.c[1], h, "cur123", now_ts=1000 + 3601))
        self.assertTrue(self.m.hold_log_once(self.c[2], h, "cur123", now_ts=1060))     # another candidate logs at once
        self.assertEqual(self.logs[0], f"follow: HOLD {self.c[1][:12]} why (set by COORD until {FUT}); rt/current stays cur123")

    def follow_locked(self, cur, full, hold_line):
        m = self.m
        self.hold(hold_line)
        m.fetch_runtime_main = lambda: full
        m.current = lambda: cur[:12]
        m.release_mode = lambda: "off"
        synced = []
        m.sync_guarded = lambda *a, **k: synced.append(a) or 0
        with mock.patch.object(m.time, "time", return_value=NOW):
            rc = m.follow_locked(False)
        return rc, synced

    def test_follow_holds_and_does_not_sync(self):
        rc, synced = self.follow_locked(self.c[0], self.c[2], self.line(self.c[1][:12]))
        self.assertEqual((rc, synced), (0, []))
        self.assertTrue(any(l.startswith("follow: HOLD ") for l in self.logs))

    def qual(self, full):
        (self.m.RT / f"{full[:12]}.qual.json").write_text(json.dumps(
            {"cand": full[:12], "verdict": "GREEN", "version": 1, "tier": "full", "checks": ["x"]}))

    def gated(self, cur, full, hold_sha, greens):
        m = self.m
        for gr in greens:
            self.qual(gr)
        self.hold(self.line(hold_sha[:12]))
        m.fetch_runtime_main = lambda: full
        m.current = lambda: cur[:12]
        m.release_mode = lambda: "gated"
        synced = []
        m.sync_guarded = lambda sha, *a, **k: synced.append(sha) or 0
        with mock.patch.object(m.time, "time", return_value=NOW):
            rc = m.follow_locked(False)
        return rc, synced

    def extend(self, n):
        r = self.m.REPO
        for i in range(n):
            g(r, "commit", "-q", "--allow-empty", "-m", f"d{i}")
            self.c.append(g(r, "rev-parse", "HEAD"))

    def test_held_newest_skips_to_older_green_without_held_commit(self):
        # c0 current, c1 green older (no held), c2 = held commit, c3 green containing it, c4 = main (held)
        self.extend(2)
        c = self.c
        rc, synced = self.gated(c[0], c[4], c[2], [c[1], c[3]])
        self.assertEqual((rc, synced), (0, [c[1]]))                 # c1 promoted; c3 (contains the held commit) and c4 skipped
        holds = [l for l in self.logs if l.startswith("follow: HOLD ")]
        self.assertTrue(any(c[4][:12] in l for l in holds) and any(c[3][:12] in l for l in holds))
        self.assertFalse(any(c[1][:12] in l for l in holds))

    def test_held_newest_and_only_green_contains_held_promotes_nothing(self):
        self.extend(2)
        c = self.c
        rc, synced = self.gated(c[0], c[4], c[2], [c[3]])
        self.assertEqual((rc, synced), (0, []))

    def bad_file(self, kind):
        f = self.m.RT / "rt-hold"
        if kind == "binary":
            f.write_bytes(b"\xff\xfe\x00bad\n")
        elif kind == "truncated":
            f.write_text(self.line(self.c[1][:12], FUT, "wh")[:-3])
        elif kind == "dir":
            f.mkdir()
        elif kind == "chmod":
            f.write_text(self.line("*", PAST))
            f.chmod(0)
            self.addCleanup(f.chmod, 0o600)

    def test_unreadable_file_fails_closed(self):
        import os
        kinds = ["binary", "truncated", "dir"] + (["chmod"] if os.getuid() else [])
        for kind in kinds:
            with self.subTest(kind):
                shutil.rmtree(self.m.RT / "rt-hold", ignore_errors=True)
                (self.m.RT / "rt-hold").unlink(missing_ok=True) if not (self.m.RT / "rt-hold").is_dir() else None
                self.logs.clear()
                (self.m.RT / ".rt-hold-logged.json").unlink(missing_ok=True)
                self.bad_file(kind)
                rc, synced = self.follow_locked_nofile(self.c[0], self.c[2])
                self.assertEqual((rc, synced), (0, []))
                self.assertTrue(any(l.startswith("follow: HOLD-FILE UNREADABLE ") and str(self.m.RT / "rt-hold") in l and "no promotion" in l
                                    for l in self.logs), self.logs)

    def follow_locked_nofile(self, cur, full):
        m = self.m
        m.fetch_runtime_main = lambda: full
        m.current = lambda: cur[:12]
        m.release_mode = lambda: "off"
        synced = []
        m.sync_guarded = lambda *a, **k: synced.append(a) or 0
        with mock.patch.object(m.time, "time", return_value=NOW):
            return m.follow_locked(False), synced

    def test_valid_file_and_missing_file_still_work(self):
        self.hold(self.line(self.c[1][:12], PAST))
        self.assertEqual(self.follow_locked_nofile(self.c[0], self.c[2])[1].__len__(), 1)
        (self.m.RT / "rt-hold").unlink()
        self.assertEqual(self.follow_locked_nofile(self.c[0], self.c[2])[1].__len__(), 1)

    def test_unreadable_file_explicit_sync_bypasses_with_warning(self):
        m = self.m
        (m.RT / "rt-hold").write_bytes(b"\xff\xff\n")
        calls = []
        m.sync_guarded = lambda *a, **k: calls.append(a) or 0
        m.current = lambda: ""
        with mock.patch("sys.argv", ["x", "sync", "--sha", self.c[1], "--no-hosts"]):
            self.assertEqual(m._main(), 0)
        self.assertEqual(len(calls), 1)
        self.assertTrue(any("WARNING" in l for l in self.logs))

    def test_cli_does_not_rewrite_unreadable_file(self):
        out = []
        (self.m.RT / "rt-hold").write_bytes(b"\xff\xff\n")
        self.assertEqual(self.m.hold_cli(["add", self.c[1][:12], FUT, "x"], out.append), 1)
        self.assertEqual((self.m.RT / "rt-hold").read_bytes(), b"\xff\xff\n")

    def hook(self, full, cur):
        """`sync --coalesce-latest --sha X` (the merge hook) through _main; -> (rc, [sha handed to the sync operation])"""
        m = self.m
        m.fetch_runtime_main = lambda: full
        m.current = lambda: cur[:12]
        calls = []
        m.sync_guarded = lambda sha, *a, **k: calls.append(sha) or 0
        with mock.patch.object(m.time, "time", return_value=NOW), mock.patch("sys.argv", ["x", "sync", "--coalesce-latest", "--sha", full, "--no-hosts"]):
            return m._main(), calls

    def test_merge_hook_honours_hold(self):
        self.hold(self.line(self.c[1][:12]))
        self.assertEqual(self.hook(self.c[2], self.c[0]), (0, []))
        self.assertTrue(any(l.startswith("follow: HOLD ") for l in self.logs))
        self.hold(self.line(self.c[1][:12], PAST))
        self.assertEqual(self.hook(self.c[2], self.c[0]), (0, [self.c[2]]))

    def test_merge_hook_unreadable_file_no_promotion(self):
        f = self.m.RT / "rt-hold"
        for kind in ("binary", "dir"):
            with self.subTest(kind):
                shutil.rmtree(f, ignore_errors=True)
                f.unlink(missing_ok=True)
                (self.m.RT / ".rt-hold-logged.json").unlink(missing_ok=True)
                self.logs.clear()
                self.bad_file(kind)
                self.assertEqual(self.hook(self.c[2], self.c[0]), (0, []))
                self.assertTrue(any("HOLD-FILE UNREADABLE" in l and "no promotion" in l for l in self.logs), self.logs)
        shutil.rmtree(f, ignore_errors=True)
        self.assertEqual(self.hook(self.c[2], self.c[0]), (0, [self.c[2]]))              # missing file: promotes

    def test_follow_without_hold_syncs(self):
        rc, synced = self.follow_locked(self.c[0], self.c[2], self.line(self.c[1][:12], PAST))
        self.assertEqual((rc, len(synced)), (0, 1))

    def test_explicit_sync_ignores_hold_with_warning(self):
        m = self.m
        self.hold(self.line("*"))
        calls = []
        m.sync_guarded = lambda *a, **k: calls.append(a) or 0
        m.current = lambda: ""
        with mock.patch.object(m.time, "time", return_value=NOW), mock.patch("sys.argv", ["x", "sync", "--sha", self.c[1], "--no-hosts"]):
            self.assertEqual(m._main(), 0)
        self.assertEqual(len(calls), 1)
        self.assertTrue(any("WARNING" in l and "ignores the hold" in l for l in self.logs))

    def test_cli_add_list_rm_atomic(self):
        out = []
        m = self.m
        with mock.patch.object(m.time, "time", return_value=NOW):
            self.assertEqual(m.hold_cli(["add", self.c[1][:12], FUT, "wait", "for", "fix"], out.append, who="COORD"), 0)
            self.assertEqual(m.hold_cli(["add", "nothex", FUT, "x"], out.append), 2)
            self.assertEqual(m.hold_cli(["add", "*", "soon", "x"], out.append), 2)
            m.hold_cli(["list"], out.append)
            self.assertTrue(any(str(m.RT / "rt-hold") in o for o in out))
            self.assertTrue(any(o == self.line(self.c[1][:12], FUT, "wait for fix") for o in out))
            m.hold_cli(["rm", self.c[1][:12]], out.append)
        self.assertEqual((m.RT / "rt-hold").read_text(), "")
        self.assertEqual([p.name for p in m.RT.iterdir() if "tmp" in p.name], [])


if __name__ == "__main__":
    unittest.main()
