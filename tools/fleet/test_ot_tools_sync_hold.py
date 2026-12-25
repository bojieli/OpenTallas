"""RT/rt-hold: follow does not promote a main a hold line matches (COORD 12-24); real functions, tmp dirs, a real temporary git repo."""
import calendar
import contextlib
import io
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

    def cli(self, *a):
        out = []
        with mock.patch.object(self.m.time, "time", return_value=NOW):
            return self.m.hold_cli(list(a), out=out.append, who="t"), "\n".join(out)

    def current(self, sha):
        self.m.current = lambda: sha[:12] if sha else ""

    def test_release_has_no_end_and_ends_only_by_rm(self):
        self.current("")
        self.assertEqual(self.cli("add", "*", "release", "until", "canaries")[0], 0)
        with mock.patch.object(self.m.time, "time", return_value=NOW + 400 * 86400):
            self.assertTrue(self.m.hold_match(self.c[2], self.c[0]))
        self.cli("rm", "*")
        self.assertFalse(self.match(self.c[2], self.c[0]))

    def test_a_spent_hold_is_listed_logged_and_refused(self):
        self.hold(self.line(self.c[1][:12]), self.line("*", "2026-12-24T11:59Z"))
        self.current(self.c[2])
        self.assertIn("SPENT", self.cli("list")[1])
        rc, said = self.cli("add", self.c[1][:12], FUT, "why")
        self.assertEqual(rc, 2)
        self.assertIn("would hold nothing", said)
        self.assertEqual(self.cli("add", "*", "release", "why")[0], 0)

    def test_a_hold_still_ahead_is_not_called_spent(self):
        self.hold(self.line(self.c[2][:12]), self.line("*"))
        self.current(self.c[1])
        self.assertNotIn("SPENT", self.cli("list")[1])
        self.assertEqual(self.m.hold_spent(self.c[1], [(self.c[2][:12], FUT, "w", "t"), ("*", FUT, "w", "t")]), [])

    def test_follow_says_that_a_hold_is_spent(self):
        g(self.m.REPO, "commit", "-q", "--allow-empty", "-m", "c3")
        new = g(self.m.REPO, "rev-parse", "HEAD")
        self.hold(self.line(self.c[1][:12]))
        self.current(self.c[2])
        with mock.patch.object(self.m.time, "time", return_value=NOW), mock.patch.object(self.m, "fetch_runtime_main", return_value=new), \
                mock.patch.object(self.m, "hold_match", side_effect=RuntimeError("reached")):
            for _ in range(2):
                with self.assertRaisesRegex(RuntimeError, "reached"):
                    self.m.follow_locked(False)
        self.assertEqual(sum("HOLD-SPENT" in x for x in self.logs), 1)        # once per hour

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

    # ---- boundaries, derived from the stated rule
    def test_expiry_second_boundary(self):
        end = calendar.timegm((2026, 12, 24, 12, 0, 0))                       # until 2026-12-24T12:00Z: valid while now < end
        self.hold(self.line("*", "2026-12-24T12:00Z"))
        for now, want in ((end - 1, True), (end, False), (end + 1, False)):
            with mock.patch.object(self.m.time, "time", return_value=now):
                self.assertEqual(bool(self.m.hold_match(self.c[0], "")), want, now - end)
        day_end = calendar.timegm((2026, 12, 25, 0, 0, 0))                    # date-only: through the whole UTC day
        self.hold(self.line("*", "2026-12-24"))
        for now, want in ((day_end - 1, True), (day_end, False), (day_end + 1, False)):
            with mock.patch.object(self.m.time, "time", return_value=now):
                self.assertEqual(bool(self.m.hold_match(self.c[0], "")), want, now - day_end)

    def test_field_count_exactly_four(self):
        s = self.c[1][:12]
        for n, want_malformed in ((2, True), (3, True), (4, False), (5, True)):
            with self.subTest(n):
                self.hold("\t".join([s, FUT, "why", "COORD", "extra"][:n]))
                h = self.match(self.c[0])
                self.assertEqual(bool(h and "MALFORMED" in h[2]), want_malformed, h)

    def test_sha_length_exactly_twelve(self):
        s = self.c[1]
        for n, ok in ((8, False), (11, False), (12, True), (13, False)):
            with self.subTest(n):
                self.hold(self.line(s[:n]))
                h = self.match(self.c[1])
                self.assertEqual(not (h and "MALFORMED" in h[2]), ok, h)

    def test_log_throttle_limit_and_state_prune_and_key(self):
        m, h = self.m, (self.c[1][:12], FUT, "why", "COORD")
        sf = m.RT / ".rt-hold-logged.json"
        for dt, want in ((3599, False), (3600, True), (3601, True)):
            with self.subTest(dt):
                sf.unlink(missing_ok=True)
                self.assertTrue(m.hold_log_once(self.c[1], h, "c", now_ts=10000))
                self.assertEqual(m.hold_log_once(self.c[1], h, "c", now_ts=10000 + dt), want)
        # prune: an entry younger than 2 h stays, one of exactly 2 h goes
        sf.write_text(json.dumps({"keep": 20000 - 7199, "gone": 20000 - 7200}))
        m.hold_log_once(self.c[2], h, "c", now_ts=20000)
        st = json.loads(sf.read_text())
        self.assertIn("keep", st)
        self.assertNotIn("gone", st)
        # key = candidate sha12 + hold sha: either differing logs at once
        sf.unlink()
        self.assertTrue(m.hold_log_once(self.c[1], h, "c", now_ts=1))
        self.assertTrue(m.hold_log_once(self.c[2], h, "c", now_ts=2))
        self.assertTrue(m.hold_log_once(self.c[1], (self.c[0][:12],) + h[1:], "c", now_ts=3))
        self.assertFalse(m.hold_log_once(self.c[1], h, "c", now_ts=4))

    # ---- CLI
    def test_cli_add_arguments_replace_and_tab(self):
        m, out = self.m, []
        s = self.c[1][:12]
        self.assertEqual(m.hold_cli(["add"], out.append), 2)
        self.assertEqual(m.hold_cli(["add", s], out.append), 2)
        self.assertEqual(m.hold_cli(["add", s, FUT], out.append), 2)
        self.assertFalse((m.RT / "rt-hold").exists())
        m.hold_cli(["add", s, FUT, "one"], out.append, who="A")
        m.hold_cli(["add", s, FUT, "tab\there"], out.append, who="B")
        self.assertEqual((m.RT / "rt-hold").read_text(), f"{s}\t{FUT}\ttab here\tB\n")     # same sha replaced, one line, tab -> space

    def test_cli_add_sha_length(self):
        for sha, rc in ((self.c[1][:8], 2), (self.c[1][:11], 2), (self.c[1][:13], 2), (self.c[1][:12], 0), ("*", 0)):
            with self.subTest(sha):
                self.assertEqual(self.m.hold_cli(["add", sha, FUT, "x"], lambda *_: None), rc)

    def test_cli_add_rm_refuse_every_unreadable_kind(self):
        import os
        f = self.m.RT / "rt-hold"
        kinds = ["binary", "truncated", "dir"] + (["chmod"] if os.getuid() else [])
        for kind in kinds:
            for argv in (["add", self.c[1][:12], FUT, "x"], ["rm", self.c[1][:12]]):
                with self.subTest(kind=kind, cmd=argv[0]):
                    if f.is_dir():
                        f.rmdir()
                    else:
                        f.chmod(0o600) if f.exists() else None
                        f.unlink(missing_ok=True)
                    self.bad_file(kind)
                    before = f.read_bytes() if kind in ("binary", "truncated") else None
                    if kind == "chmod":
                        f.chmod(0)
                    out = []
                    self.assertEqual(self.m.hold_cli(argv, out.append), 1)
                    self.assertTrue(any(("cannot be read" in o) if kind != "truncated" else ("not rewriting" in o and "truncated" in o) for o in out), out)
                    self.assertTrue(any("fix" in o for o in out), out)
                    if kind == "chmod":
                        f.chmod(0o600)
                        self.assertEqual(f.read_text(), self.line("*", PAST))
                    elif kind == "dir":
                        self.assertTrue(f.is_dir() and not any(f.iterdir()))
                    else:
                        self.assertEqual(f.read_bytes(), before)
                    self.assertEqual([p.name for p in self.m.RT.iterdir() if "tmp" in p.name], [])

    def test_cli_rm_keeps_comments_and_counts(self):
        m, out = self.m, []
        a, b = self.c[1][:12], self.c[2][:12]
        self.hold("# keep me", self.line(a), "", self.line(b), self.line(a, FUT, "again"))
        self.assertEqual(m.hold_cli(["rm", a], out.append), 0)
        self.assertEqual((m.RT / "rt-hold").read_text(), f"# keep me\n\n{self.line(b)}\n")
        self.assertTrue(any(o.startswith("hold removed: 2 line(s) for " + a) and str(m.RT / "rt-hold") in o for o in out), out)
        self.assertEqual(m.hold_cli(["rm"], out.append), 2)

    def test_cli_rm_prefix_or_extension_removes_nothing(self):
        """`hold rm` is exact: a PREFIX of a held sha, an extension of it, a glob or the wrong case deletes no hold and leaves the file byte-identical"""
        m = self.m
        a, b = self.c[1][:12], self.c[2][:12]
        self.hold("# keep me", self.line(a), self.line(b), self.line("*"))
        f = m.RT / "rt-hold"
        before = f.read_bytes()
        for arg in (a[:6], a[:11], a[:1], self.c[1], a + "0", a.upper(), "a*", "?" * 12, " " + a[:6]):
            out = []
            self.assertEqual(m.hold_cli(["rm", arg], out.append), 0, arg)
            self.assertTrue(any(o.startswith("hold removed: 0 line(s) for " + arg) for o in out), (arg, out))
            self.assertEqual(f.read_bytes(), before, arg)
        out = []
        self.assertEqual(m.hold_cli(["rm", a], out.append), 0)               # the exact sha still removes exactly its line
        self.assertEqual(f.read_text(), "# keep me\n" + self.line(b) + "\n" + self.line("*") + "\n")

    def test_cli_list_hides_expired(self):
        m, out = self.m, []
        a, b = self.c[1][:12], self.c[2][:12]
        self.hold(self.line(a, PAST), self.line(b))
        with mock.patch.object(m.time, "time", return_value=NOW):
            m.hold_cli(["list"], out.append)
        self.assertEqual(out, [f"hold file: {m.RT / 'rt-hold'}", self.line(b)])

    def test_cli_guard_only_for_the_synthetic_error_line(self):
        m, out = self.m, []
        a = self.c[1][:12]
        self.hold(self.line(a, FUT, "legit", m.HOLD_ERR_BY))             # set_by == the error user, until is a real date: an ordinary line
        with mock.patch.object(m.time, "time", return_value=NOW):
            self.assertEqual(m.hold_cli(["add", self.c[2][:12], FUT, "x"], out.append, who="COORD"), 0)
            self.assertEqual(m.hold_cli(["rm", a], out.append), 0)

    def test_hold_add_list_rm_through_main(self):
        m, a = self.m, self.c[1][:12]

        def main(*argv):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), mock.patch.object(m.time, "time", return_value=NOW), mock.patch("sys.argv", ["x", "hold", *argv]):
                rc = m._main()
            return rc, buf.getvalue()
        rc, o = main("add", a, FUT, "waiting", "for", "fix")
        self.assertEqual(rc, 0)
        self.assertIn(str(m.RT / "rt-hold"), o)
        rc, o = main("list")
        self.assertIn(f"{a}\t{FUT}\twaiting for fix\t", o)
        rc, o = main("rm", a)
        self.assertIn("removed: 1 line(s)", o)
        self.assertNotIn(a, main("list")[1].split("\n", 1)[1])

    # ---- gated path and cur_full
    def test_gated_non_held_main_skips_a_held_green(self):
        m = self.m
        self.extend(2)
        c = self.c
        for gr in (c[2],):
            self.qual(gr)
        m.fetch_runtime_main = lambda: c[4]
        m.current = lambda: c[0][:12]
        m.release_mode = lambda: "gated"
        synced = []
        m.sync_guarded = lambda sha, *a, **k: synced.append(sha) or 0
        line = (c[2][:12], FUT, "r", "COORD")
        m.hold_match = lambda full, cf="", **k: line if full == c[2] else None       # only the older green is held, the main is not
        m.follow_locked(False)
        self.assertEqual(synced, [c[4]])

    def test_cur_full_held_sha_already_in_current_follow_and_hook(self):
        self.hold(self.line(self.c[1][:12]))
        rc, synced = self.follow_locked_nofile(self.c[1], self.c[2])
        self.assertEqual(len(synced), 1)                                   # held commit is already in rt/current: not held
        self.assertEqual(self.hook(self.c[2], self.c[1]), (0, [self.c[2]]))
        self.assertEqual(self.hook(self.c[2], self.c[0]), (0, []))         # but not yet in current: held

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
