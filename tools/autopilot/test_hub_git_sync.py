"""hub_git_sync.sh coord: merge-based hub checkout sync (10-25: the epyc1 hub sat at 08:29 for 86 min because a local
commit + uncommitted CODEX-LOG/HANDOFF lines made the ff-only pull fail silently) + the LOOP-GAPS banner.
    python3 -m pytest -q tools/autopilot/test_hub_git_sync.py"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "hub_git_sync.sh"
B = "coord/state"


class HubSync(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.r = Path(self.tmp.name)
        self.run_(["git", "init", "--bare", "-q", str(self.r / "remote")])
        seed = self.r / "seed"
        self.run_(["git", "init", "-q", "-b", B, str(seed)])
        self.cfg(seed)
        (seed / "lanes").mkdir()
        (seed / "autopilot").mkdir()
        (seed / "HANDOFF.md").write_text("h1\nDIE-CI LATEST: old\n")
        (seed / "CODEX-LOG.md").write_text("c1\n")
        (seed / "lanes/X.md").write_text("x1\n")
        (seed / "BRIEFING.md").write_text("b1\n")
        (seed / "RELEASE_TREE.md").write_text("t1\n")
        (seed / "autopilot/kit_wave_state.json").write_text("{\"v\": 1}\n")
        (seed / "lanes/COORD-REVIEW-QUEUE.md").write_text("q1\n")
        (seed / "autopilot/resolved.tsv").write_text("r1\n")
        (seed / "autopilot/auto_resign.tsv").write_text("a1\n")
        self.git(seed, "add", ".")
        self.git(seed, "commit", "-qm", "base")
        self.git(seed, "remote", "add", "origin", str(self.r / "remote"))
        self.git(seed, "push", "-q", "origin", B)
        for n in ("hub", "other"):
            self.run_(["git", "clone", "-q", "-b", B, str(self.r / "remote"), str(self.r / n)])
            self.cfg(self.r / n)
        self.hub, self.other = self.r / "hub", self.r / "other"

    def tearDown(self):
        self.tmp.cleanup()

    def run_(self, cmd, **kw):
        return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

    def cfg(self, p):
        self.git(p, "config", "user.name", "T")
        self.git(p, "config", "user.email", "t@example.com")

    def git(self, p, *a):
        return self.run_(["git", "-C", str(p), *a]).stdout

    def append(self, p, rel, line):
        with open(p / rel, "a") as f:
            f.write(line + "\n")

    def remote_commit(self, rel, line):
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        self.append(self.other, rel, line)
        self.git(self.other, "commit", "-qam", "other " + line)
        self.git(self.other, "push", "-q", "origin", B)

    def sync(self, **overrides):
        env = dict(os.environ, HUB_SYNC_COORD=str(self.hub), HUB_SYNC_REPO=str(self.r / "none"))
        env.update(overrides)
        return subprocess.run(["bash", str(SCRIPT), "coord"], capture_output=True, text=True, env=env)

    def test_git_does_not_inherit_coord_lock(self):
        git_bin = self.r / "bin"
        git_bin.mkdir()
        git = git_bin / "git"
        git.write_text('''#!/bin/bash
if [[ -e /proc/$$/fd/9 ]]; then
    echo "Git inherited the coord lock" >&2
    exit 90
fi
[[ $("$REAL_GIT" config --get gc.auto) == 0 ]] || exit 91
[[ $("$REAL_GIT" config --get maintenance.auto) == false ]] || exit 92
exec "$REAL_GIT" "$@"
''')
        git.chmod(0o755)
        self.append(self.hub, "lanes/X.md", "hub post")
        r = self.sync(PATH=f"{git_bin}{os.pathsep}{os.environ['PATH']}", REAL_GIT=shutil.which("git"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("hub post", self.remote_file("lanes/X.md"))

    def remote_file(self, rel):
        return self.git(self.hub, "show", f"origin/{B}:{rel}")

    def test_the_1025_stall_local_commit_plus_dirty_logs(self):
        # the 08:29 state: one local commit + uncommitted CODEX-LOG / HANDOFF lines, remote moved on the same files
        self.append(self.hub, "lanes/X.md", "hub lane line")
        self.git(self.hub, "commit", "-qam", "local lane commit")
        self.append(self.hub, "CODEX-LOG.md", "hub codex line")
        self.append(self.hub, "HANDOFF.md", "hub handoff line")
        self.remote_commit("CODEX-LOG.md", "remote codex line")
        self.remote_commit("HANDOFF.md", "remote handoff line")
        self.remote_commit("lanes/X.md", "remote lane line")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.git(self.hub, "status", "--porcelain", "--untracked-files=no"), "")
        self.assertEqual(self.git(self.hub, "rev-parse", "HEAD"), self.git(self.hub, "rev-parse", f"origin/{B}"))
        for rel, lines in (("CODEX-LOG.md", ["c1", "hub codex line", "remote codex line"]),
                           ("HANDOFF.md", ["h1", "hub handoff line", "remote handoff line"]),
                           ("lanes/X.md", ["x1", "hub lane line", "remote lane line"])):
            got = self.remote_file(rel).splitlines()
            for line in lines:
                self.assertEqual(got.count(line), 1, (rel, got))
            self.assertFalse([l for l in got if l.startswith(("<<<<<<<", "=======", ">>>>>>>"))], got)
        self.assertTrue((self.hub / "autopilot/HUB-SYNC-OK").is_file())
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())

    def test_dirty_lane_handoff_is_an_append_log(self):
        # COORD-COMMIT-SPEED-1 11-13: lanes/handoff/<LANE>.md appended in the hub tree made every sync FAIL 07:05-08:22
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "lanes/handoff").mkdir(parents=True, exist_ok=True)
        (self.other / "lanes/handoff/L-1.md").write_text("l1\n")
        self.git(self.other, "add", "lanes/handoff/L-1.md")
        self.git(self.other, "commit", "-qm", "handoff")
        self.git(self.other, "push", "-q", "origin", B)
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "lanes/handoff/L-1.md", "hub lane note")
        self.remote_commit("lanes/handoff/L-1.md", "remote lane note")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        got = self.remote_file("lanes/handoff/L-1.md").splitlines()
        for line in ("l1", "hub lane note", "remote lane note"):
            self.assertEqual(got.count(line), 1, got)
        self.assertFalse([l for l in got if l.startswith(("<<<<<<<", "=======", ">>>>>>>"))], got)

    def test_dirty_auto_resign_tsv_is_an_append_log(self):
        # KIT-OPS-6 11-14: auto_resign.py appends a row to autopilot/auto_resign.tsv in the hub tree; sync failed
        # with "non-log local edits: autopilot/auto_resign.tsv" after every row
        self.append(self.hub, "autopilot/auto_resign.tsv", "hub row")
        self.remote_commit("autopilot/auto_resign.tsv", "remote row")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        got = self.remote_file("autopilot/auto_resign.tsv").splitlines()
        for line in ("a1", "hub row", "remote row"):
            self.assertEqual(got.count(line), 1, got)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())

    def test_root_lane_fix_file_is_an_append_log(self):
        # FLOW-HEALTH-2 11-19: a lane appended to root FABLE-FIX-QC.md in the hub tree; sync failed 7 h
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "FABLE-FIX-QC.md").write_text("q1\n")
        self.git(self.other, "add", "FABLE-FIX-QC.md")
        self.git(self.other, "commit", "-qm", "root fix file")
        self.git(self.other, "push", "-q", "origin", B)
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "FABLE-FIX-QC.md", "hub q2")
        self.remote_commit("FABLE-FIX-QC.md", "remote q3")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        got = self.remote_file("FABLE-FIX-QC.md").splitlines()
        for line in ("q1", "hub q2", "remote q3"):
            self.assertEqual(got.count(line), 1, got)

    def test_dirty_lane_handoff_json_rows_file_is_committed(self):
        # FLOW-HEALTH-2 11-19: lanes/handoff/QC-PADLEG-rows.json edited in the hub tree failed the sync (19:32)
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "lanes/handoff").mkdir(parents=True, exist_ok=True)
        (self.other / "lanes/handoff/L-rows.json").write_text("[1]\n")
        self.git(self.other, "add", "lanes/handoff/L-rows.json")
        self.git(self.other, "commit", "-qm", "rows")
        self.git(self.other, "push", "-q", "origin", B)
        self.assertEqual(self.sync().returncode, 0)
        (self.hub / "lanes/handoff/L-rows.json").write_text("[1, 2]\n")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertEqual(self.remote_file("lanes/handoff/L-rows.json").strip(), "[1, 2]")

    def test_lane_post_and_owners_sweep_table_are_committed(self):
        # HUB-DIRTY-1122: lanes/posts/<LANE>.md and lanes/OWNERS-SWEEP.tsv left dirty in the hub tree failed the sync 04:26-05:5x
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        posts = ("lanes/posts/L.md", "lanes/posts-auto/L.md")
        for post in posts:
            (self.other / post).parent.mkdir(parents=True, exist_ok=True)
            (self.other / post).write_text("p1\n")
        (self.other / "lanes/OWNERS-SWEEP.tsv").write_text("a\n")
        self.git(self.other, "add", *posts, "lanes/OWNERS-SWEEP.tsv")
        self.git(self.other, "commit", "-qm", "posts")
        self.git(self.other, "push", "-q", "origin", B)
        self.assertEqual(self.sync().returncode, 0)
        for post in posts:
            self.append(self.hub, post, "p2")
        (self.hub / "lanes/OWNERS-SWEEP.tsv").write_text("a\nb\n")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        for post in posts:
            self.assertIn("p2", self.remote_file(post))
        self.assertEqual(self.remote_file("lanes/OWNERS-SWEEP.tsv"), "a\nb\n")

    def test_any_lane_tsv_left_dirty_is_committed(self):
        # P-HUB-SYNC-DIRTY 11-26: lanes/SMELL.tsv (written by the autopilot) failed the sync from 09:53; every lanes/*.tsv is a lane-written table
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "lanes/SMELL.tsv").write_text("h\n")
        self.git(self.other, "add", "lanes/SMELL.tsv")
        self.git(self.other, "commit", "-qm", "smell")
        self.git(self.other, "push", "-q", "origin", B)
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "lanes/SMELL.tsv", "row1")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertIn("row1", self.remote_file("lanes/SMELL.tsv"))

    def test_append_logs_commit_before_a_non_log_edit_fails_loud(self):
        # RECORDS-HYGIENE 12-10: a dirty non-log file used to stop the sync BEFORE the append logs were committed (9 h without an autosave)
        self.append(self.hub, "lanes/X.md", "hub post survives")
        self.append(self.hub, "BRIEFING.md", "lane edit")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("hub post survives", self.git(self.hub, "show", "HEAD:lanes/X.md"))
        self.assertIn("hub post survives", self.remote_file("lanes/X.md"))
        self.assertIn("BRIEFING.md", (self.hub / "autopilot/HUB-SYNC-FAILED").read_text())
        self.assertIn("lane edit", (self.hub / "BRIEFING.md").read_text())

    def test_size_guard_holds_a_shrunken_log(self):
        big = "".join("line %d\n" % i for i in range(400))
        (self.hub / "lanes/BIG.md").write_text(big)
        self.git(self.hub, "add", "lanes/BIG.md")
        self.git(self.hub, "commit", "-qm", "big")
        (self.hub / "lanes/BIG.md").write_text("tiny\n")
        r = self.sync(HOME=str(self.r))
        self.assertEqual(self.git(self.hub, "show", "HEAD:lanes/BIG.md"), big)
        self.assertEqual((self.hub / "lanes/BIG.md").read_text(), "tiny\n")
        self.assertIn("SIZE-GUARD", r.stdout + r.stderr)

    def test_refused_edit_names_its_mtime(self):
        self.append(self.hub, "BRIEFING.md", "x")
        self.assertNotEqual(self.sync().returncode, 0)
        self.assertIn("BRIEFING.md[mtime ", (self.hub / "autopilot/HUB-SYNC-FAILED").read_text())

    def test_deeper_handoff_path_is_not_an_append_log(self):
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "lanes/handoff/sub").mkdir(parents=True, exist_ok=True)
        (self.other / "lanes/handoff/sub/Y.md").write_text("y1\n")
        self.git(self.other, "add", "lanes/handoff/sub/Y.md")
        self.git(self.other, "commit", "-qm", "deep")
        self.git(self.other, "push", "-q", "origin", B)
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "lanes/handoff/sub/Y.md", "edit")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("lanes/handoff/sub/Y.md", (self.hub / "autopilot/HUB-SYNC-FAILED").read_text())

    def test_clean_hub_fast_forwards(self):
        self.remote_commit("lanes/X.md", "x2")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("x2", (self.hub / "lanes/X.md").read_text())

    def test_die_ci_latest_replaced_once(self):
        t = (self.hub / "HANDOFF.md").read_text().replace("DIE-CI LATEST: old", "DIE-CI LATEST: new")
        (self.hub / "HANDOFF.md").write_text(t)
        self.remote_commit("HANDOFF.md", "remote line")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        h = self.remote_file("HANDOFF.md")
        self.assertEqual([l for l in h.splitlines() if "DIE-CI LATEST" in l], ["DIE-CI LATEST: new"])
        self.assertIn("remote line", h)

    def test_non_log_edit_fails_loud_and_is_kept(self):
        self.append(self.hub, "BRIEFING.md", "local briefing edit")
        self.remote_commit("lanes/X.md", "x2")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        f = (self.hub / "autopilot/HUB-SYNC-FAILED").read_text()
        self.assertTrue(f.startswith("since "), f)
        self.assertIn("BRIEFING.md", f)
        self.assertIn("local briefing edit", (self.hub / "BRIEFING.md").read_text())   # nothing discarded
        first = f.splitlines()[0]
        time.sleep(1.1)
        self.sync()
        self.assertEqual((self.hub / "autopilot/HUB-SYNC-FAILED").read_text().splitlines()[0], first)  # first time kept
        # fixed by hand -> next sync clears the flag
        self.git(self.hub, "checkout", "--", "BRIEFING.md")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())

    def test_generated_edit_is_discarded_and_commits_still_push(self):
        # KW-FIX-25 11-06: a dirty RELEASE_TREE.md overlapping upstream stalled every hub commit for 40 min
        self.append(self.hub, "lanes/X.md", "hub post")
        self.git(self.hub, "commit", "-qam", "hub post")
        self.append(self.hub, "RELEASE_TREE.md", "generated on the hub")
        self.remote_commit("RELEASE_TREE.md", "coordinator body")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertIn("hub post", self.remote_file("lanes/X.md"))
        self.assertEqual((self.hub / "RELEASE_TREE.md").read_text(), "t1\ncoordinator body\n")
        self.assertIn("discarded local edit of generated RELEASE_TREE.md", r.stdout)

    def test_autopilot_rewritten_state_and_count_ledger_do_not_fail_the_sync(self):
        # R78 C12: SYNC-FAILED since 12-10 on autopilot/OWNERS.tsv, kit_wave_stages.tsv, tick_hosts.tsv and lanes/.count-ledger-rows.json
        for f in ("autopilot/OWNERS.tsv", "autopilot/kit_wave_stages.tsv", "autopilot/tick_hosts.tsv", "lanes/.count-ledger-rows.json"):
            (self.hub / f).write_text("v1\n")
        self.git(self.hub, "add", "-A")
        self.git(self.hub, "commit", "-qm", "state v1")
        self.assertEqual(self.sync().returncode, 0)
        for f in ("autopilot/OWNERS.tsv", "autopilot/kit_wave_stages.tsv", "autopilot/tick_hosts.tsv"):
            (self.hub / f).write_text("rewritten, not appended\n")
        (self.hub / "lanes/.count-ledger-rows.json").write_text("{\"rows\": 2}\n")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertEqual((self.hub / "autopilot/OWNERS.tsv").read_text(), "rewritten, not appended\n")   # live: kept, not committed, not discarded
        self.assertEqual(self.remote_file("autopilot/OWNERS.tsv"), "v1\n")
        self.assertEqual(self.remote_file("lanes/.count-ledger-rows.json"), "{\"rows\": 2}\n")        # append class: committed and pushed

    def test_cancel_marks_one_line_append_is_committed_not_a_failure(self):
        # PR-REVIEW-150 D1: the live HUB-SYNC-FAILED named autopilot/cancel_marks.tsv (a one-line append) as a fourth non-log file
        (self.hub / "autopilot/cancel_marks.tsv").write_text("1797419705\t/srv/x/gen\tUNSIGNABLE watchdog\tCANCEL-UNSIGNABLE: flat\n")
        self.git(self.hub, "add", "-A")
        self.git(self.hub, "commit", "-qm", "marks v1")
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "autopilot/cancel_marks.tsv", "1797440405\t/srv/y/gen\tDESIGN-FAIL watchdog\tCANCEL-DESIGN: GRT-0273")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertIn("/srv/y/gen", self.remote_file("autopilot/cancel_marks.tsv"))

    def test_count_ledger_json_two_sided_edit_is_never_union_merged(self):
        # PR-REVIEW-150 D2: merge-file --union of a two-sided JSON edit is invalid JSON; the script would have committed it
        import json
        (self.hub / "lanes/.count-ledger-rows.json").write_text('{"a": 1, "rows": 1}\n')
        self.git(self.hub, "add", "-A")
        self.git(self.hub, "commit", "-qm", "ledger v1")
        self.assertEqual(self.sync().returncode, 0)
        (self.hub / "lanes/.count-ledger-rows.json").write_text('{"a": 1, "rows": 2}\n')
        self.git(self.hub, "commit", "-qam", "hub edit")
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "lanes/.count-ledger-rows.json").write_text('{"a": 5, "rows": 1}\n')
        self.git(self.other, "commit", "-qam", "other edit")
        self.git(self.other, "push", "-q", "origin", B)
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        merged = (self.hub / "lanes/.count-ledger-rows.json").read_text()
        self.assertEqual(json.loads(merged), {"a": 1, "rows": 2})          # this checkout's version, valid JSON
        self.assertEqual(json.loads(self.remote_file("lanes/.count-ledger-rows.json")), {"a": 1, "rows": 2})
        self.assertIn("never union-merged", r.stdout)

    def test_timer_written_lane_tsv_is_generated_not_a_failure(self):
        # FABLE-FLOW-2000 (d): lanes/NOPROG.tsv dirty between the stage timer's write and its commit raised HUB-SYNC-FAILED 494 times
        (self.hub / "lanes/NOPROG.tsv").write_text("v1\n")
        self.git(self.hub, "add", "lanes/NOPROG.tsv")
        self.git(self.hub, "commit", "-qm", "noprog v1")
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "lanes/NOPROG.tsv", "v2 written, not yet committed")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertIn("discarded local edit of generated lanes/NOPROG.tsv", r.stdout)

    def test_noprog_table_edit_is_committed_not_discarded(self):
        # FLEET-FIX 12-19: lanes/NOPROG-TABLE.md used to be checked out (discarded) between the watchdog's write and its commit
        (self.hub / "lanes/NOPROG-TABLE.md").write_text("v1\n")
        self.git(self.hub, "add", "lanes/NOPROG-TABLE.md")
        self.git(self.hub, "commit", "-qm", "table v1")
        self.assertEqual(self.sync().returncode, 0)
        self.append(self.hub, "lanes/NOPROG-TABLE.md", "v2 written, not yet committed")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("discarded local edit of generated lanes/NOPROG-TABLE.md", r.stdout)
        self.assertEqual((self.hub / "lanes/NOPROG-TABLE.md").read_text(), "v1\nv2 written, not yet committed\n")
        self.assertEqual(self.git(self.hub, "status", "--porcelain", "--untracked-files=no").strip(), "")

    def test_generated_conflict_takes_origin(self):
        self.append(self.hub, "RELEASE_TREE.md", "committed on the hub")
        self.git(self.hub, "commit", "-qam", "hub tree")
        self.remote_commit("RELEASE_TREE.md", "coordinator body")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.remote_file("RELEASE_TREE.md"), "t1\ncoordinator body\n")

    def test_generated_discard_leaves_other_edits_failing_loud(self):
        self.append(self.hub, "RELEASE_TREE.md", "generated")
        self.append(self.hub, "BRIEFING.md", "hand edit")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("BRIEFING.md", (self.hub / "autopilot/HUB-SYNC-FAILED").read_text())
        self.assertIn("hand edit", (self.hub / "BRIEFING.md").read_text())

    # KW-FIX-46 11-11: a dirty autopilot/kit_wave_state.json (live state, rewritten every tick) stalled the sync for ~36 h
    def test_dirty_live_state_does_not_block_and_is_kept(self):
        (self.hub / "autopilot/kit_wave_state.json").write_text("{\"v\": 99}\n")
        self.append(self.hub, "lanes/X.md", "hub post")
        self.remote_commit("lanes/X.md", "remote post")
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertEqual((self.hub / "autopilot/kit_wave_state.json").read_text(), "{\"v\": 99}\n")
        self.assertIn("kit_wave_state.json", self.git(self.hub, "status", "--porcelain", "--untracked-files=no"))
        self.assertEqual(self.remote_file("autopilot/kit_wave_state.json"), "{\"v\": 1}\n")   # never pushed

    def test_dirty_live_state_survives_a_merge_that_changes_it(self):
        (self.hub / "autopilot/kit_wave_state.json").write_text("{\"v\": 99}\n")
        self.git(self.other, "pull", "-q", "--no-rebase", "origin", B)
        (self.other / "autopilot/kit_wave_state.json").write_text("{\"v\": 2}\n")
        self.git(self.other, "commit", "-qam", "origin state")
        self.git(self.other, "push", "-q", "origin", B)
        r = self.sync()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse((self.hub / "autopilot/HUB-SYNC-FAILED").exists())
        self.assertEqual((self.hub / "autopilot/kit_wave_state.json").read_text(), "{\"v\": 99}\n")   # live bytes kept
        self.assertEqual(self.git(self.hub, "show", "HEAD:autopilot/kit_wave_state.json"), "{\"v\": 2}\n")   # origin merged
        self.assertFalse((self.hub / ".git/MERGE_HEAD").exists())

    def test_live_state_plus_hand_edit_still_fails_and_keeps_both(self):
        (self.hub / "autopilot/kit_wave_state.json").write_text("{\"v\": 99}\n")
        self.append(self.hub, "BRIEFING.md", "hand edit")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        failed = (self.hub / "autopilot/HUB-SYNC-FAILED").read_text()
        self.assertIn("BRIEFING.md", failed)
        self.assertNotIn("kit_wave_state.json", failed)
        self.assertEqual((self.hub / "autopilot/kit_wave_state.json").read_text(), "{\"v\": 99}\n")

    def test_fleet_line_after_30_min_failed_once(self):
        old = time.strftime("%Y-%m-%d %H:%M %Z", time.localtime(time.time() - 7200))
        (self.hub / "autopilot/HUB-SYNC-FAILED").write_text(f"since {old}\nearlier failure\n")
        self.append(self.hub, "BRIEFING.md", "hand edit")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        q = self.remote_file("lanes/COORD-REVIEW-QUEUE.md")
        self.assertIn("FLEET [hub-git-sync", q)
        self.assertIn("HUB-SYNC-FAILED for 1", q)       # 12x min
        self.sync()
        self.assertEqual(self.remote_file("lanes/COORD-REVIEW-QUEUE.md").count("FLEET [hub-git-sync"), 1)   # once per 6 h

    def test_no_fleet_line_for_a_fresh_failure(self):
        self.append(self.hub, "BRIEFING.md", "hand edit")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        self.assertNotIn("FLEET", self.remote_file("lanes/COORD-REVIEW-QUEUE.md"))

    def test_conflict_outside_logs_aborts_merge(self):
        self.append(self.hub, "BRIEFING.md", "hub b")
        self.git(self.hub, "commit", "-qam", "hub briefing")
        self.remote_commit("BRIEFING.md", "remote b")
        r = self.sync()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("BRIEFING.md", (self.hub / "autopilot/HUB-SYNC-FAILED").read_text())
        self.assertFalse((self.hub / ".git/MERGE_HEAD").exists())
        self.assertEqual(self.git(self.hub, "status", "--porcelain", "--untracked-files=no"), "")


class Banner(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["AP_DIR"] = self.tmp.name
        sys.path.insert(0, str(HERE))
        import autopilot
        import importlib
        self.ap = importlib.reload(autopilot)
        self.d = Path(self.tmp.name)

    def tearDown(self):
        os.environ.pop("AP_DIR", None)
        self.tmp.cleanup()

    def test_banner(self):
        now = time.time()
        self.assertEqual(self.ap.hub_sync_banner(now), "")
        (self.d / "HUB-SYNC-OK").write_text("2026-10-25 10:00 PDT abc\n")
        self.assertEqual(self.ap.hub_sync_banner(now), "")
        os.utime(self.d / "HUB-SYNC-OK", (now - 3600, now - 3600))
        b = self.ap.hub_sync_banner(now)
        self.assertTrue(b.startswith("HUB-SYNC-FAILED since 2026-10-25 10:00 PDT: no successful"), b)
        (self.d / "HUB-SYNC-FAILED").write_text("since 2026-10-25 08:29 PDT\nnon-log local edits: X (last attempt ...)\n")
        b = self.ap.hub_sync_banner(now)
        self.assertEqual(b.splitlines(), ["HUB-SYNC-FAILED since 2026-10-25 08:29 PDT: non-log local edits: X (last attempt ...)"])


if __name__ == "__main__":
    unittest.main()
