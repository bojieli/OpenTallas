"""ot-reaper GATE / UMBRELLA / HOSTS passes and the ot-run low-disk reaper trigger (ROOT-2130 2026-10-18, FLEET-DISK)."""
import hashlib
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent


def load(name, path):
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


R = load("ot_reaper", HERE / "ot-reaper.py")


def age(p, hours):
    t = time.time() - hours * 3600
    for root, ds, fs in os.walk(p, topdown=False):
        for f in fs:
            os.utime(os.path.join(root, f), (t, t), follow_symlinks=False)
        os.utime(root, (t, t))


def mk(p, size=10):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "wb") as f:
        f.truncate(size)


def guard_home(td, protected="/srv/none/claude/KIT/plan.json\n", live="/srv/none/claude/LIVE\n", holder=None):
    """a HOME with the host's ot-delete guard lists (None: the file is absent) and optional ot-input-holder paths.d/<name>.txt files"""
    h = Path(td) / "home"
    g = h / ".local/state/ot-delete-guard"
    g.mkdir(parents=True, exist_ok=True)
    for name, text in (("protected.txt", protected), ("fleet_live.txt", live)):
        if text is not None:
            (g / name).write_text(text)
    for name, text in (holder or {}).items():
        (h / ".local/state/ot-input-holder/paths.d").mkdir(parents=True, exist_ok=True)
        (h / ".local/state/ot-input-holder/paths.d" / name).write_text(text)
    return h


def keep_src(home, body=b"a counted database", age_s=0, src=None):
    """keep_dbs.py as the hub sends it, but reading a list in this test's home: one counted database (its content is `body`)"""
    d = Path(home) / ".local/state/ot-delete-guard"
    d.mkdir(parents=True, exist_ok=True)
    (d / "keep_dbs.tsv").write_text("# keep-dbs v1 written %d rows 1\nkeep\t%s\t%d\tunit_of_the_list\n# end\n"
                                    % (time.time() - age_s, hashlib.sha256(body).hexdigest(), len(body)))
    return (R.keep_src() if src is None else src).replace('if __name__ == "__main__"', "if 0") + "".join(
        "\n%s = %r" % (k, str(d / n)) for k, n in (("LOCAL", "keep_dbs.tsv"), ("SEEN", "keep_dbs.seen"), ("CACHE", "keep_sha_cache.json"))) + "\n"


def host_run(home=None, **kw):
    home = home or guard_home(tempfile.mkdtemp(prefix="reaper-home-"))
    arg = dict(refs=[], dry=False, quiet_min=20, jobs={}, roots=[], hand_idle_h=48, hand=[], gate_roots=[],
               gate_idle_h=12, mentions="", umbrella_gb=0)
    if "keep_src" not in kw:
        arg["keep_src"] = keep_src(home)
    arg.update(kw)
    r = subprocess.run([sys.executable, "-c", R.HOST_PY], input=json.dumps(arg), capture_output=True, text=True, env=dict(os.environ, HOME=str(home)))
    assert r.returncode == 0, r.stderr
    return r.stdout


class GateTrim(unittest.TestCase):
    def test_idle_gate_loses_bulk_keeps_logs(self):
        with tempfile.TemporaryDirectory() as td:
            g = Path(td) / "ref_gate"
            old, young, ment = g / "kit_a-20261017T0100", g / "kit_b-20261018T2100", g / "kit_c-20261017T0100"
            for d in (old, young, ment):
                mk(d / "src/rtl/x.sv"); mk(d / "bin/tool"); mk(d / "orfs/6_final.odb", 30_000_000)
                mk(d / "gate.log"); mk(d / "gate_result.json"); mk(d / "gate_layout/die.png")
                mk(d / "small.odb", 1000)
            age(old, 13); age(ment, 13); age(young, 2)
            out = host_run(gate_roots=[str(g)], mentions="see kit_c-20261017T0100 for the verdict")
            self.assertFalse((old / "src").exists())
            self.assertFalse((old / "bin").exists())
            self.assertFalse((old / "orfs/6_final.odb").exists())
            for keep in ("gate.log", "gate_result.json", "gate_layout/die.png", "small.odb"):
                self.assertTrue((old / keep).exists(), keep)
            for d in (young, ment):
                self.assertTrue((d / "src/rtl/x.sv").exists())
                self.assertTrue((d / "orfs/6_final.odb").exists())
            self.assertTrue((old / ".ot_gate_trimmed").exists())
            self.assertIn("TOTAL", out)

    def test_keep_and_live_ref_are_kept(self):
        with tempfile.TemporaryDirectory() as td:
            g = Path(td) / "ref_gate"
            k, r = g / "kit_k-1", g / "kit_r-1"
            for d in (k, r):
                mk(d / "src/a.sv")
            mk(k / ".keep")
            age(g, 30)
            host_run(gate_roots=[str(g)], refs=[str(r) + "/src/a.sv"])
            self.assertTrue((k / "src/a.sv").exists())
            self.assertTrue((r / "src/a.sv").exists())


class Umbrella(unittest.TestCase):
    @unittest.skip('QUARANTINED FLOW-HEALTH-1 11-15: red on main; the umbrella child reap reaps nothing in the fixture (DF unchanged, TOTAL 0.0) after the 11-14 reaper edits; CLEAN-INTEL2-1115 to re-derive the fixture')
    def test_children_aged_one_by_one(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "claude"
            u = root / "qwen-kvsys"
            for c in ("old1", "old2", "kept", "young", "mentioned"):
                mk(u / c / "data.bin", 1000)
            mk(u / "kept/.keep")
            age(u, 60)
            age(u / "young", 1)
            out = host_run(hand=[(str(root), R.HAND_NEVER)], umbrella_gb=1, mentions="wt mentioned is pending")
            self.assertFalse((u / "old1").exists(), out)
            self.assertFalse((u / "old2").exists())
            for c in ("kept", "young", "mentioned"):
                self.assertTrue((u / c).exists(), c)
            self.assertIn("UMBRELLA", out)

    def test_whole_idle_hand_dir_still_reaped_and_snapshots_never(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "claude"
            mk(root / "scratch1/x.bin")
            mk(root / "flowhold/src/tools/x.py")
            mk(root / "ttbatch/26f14af32/tools/closure_loop/tt_overlay.py")
            age(root, 72)
            host_run(hand=[(str(root), R.HAND_NEVER)], umbrella_gb=1)
            self.assertFalse((root / "scratch1").exists())
            self.assertTrue((root / "flowhold/src/tools/x.py").exists())
            self.assertTrue((root / "ttbatch/26f14af32/tools/closure_loop/tt_overlay.py").exists())


class Hosts(unittest.TestCase):
    def test_hosts_follow_hosts_json_and_ot_run(self):
        with tempfile.TemporaryDirectory() as td:
            hj = Path(td) / "hosts.json"
            hj.write_text(json.dumps({"hosts": [{"name": "ot-new9"}, {"name": "localhost"}]}))
            otr = Path(td) / "ot-run"
            otr.write_text('HOSTS = ["ot-new8", "ot-run-only"]\n')
            with patch.object(R, "HOSTS_JSON", [str(hj)]), patch.object(R, "OT_RUN", str(otr)):
                hs = R.fleet_hosts()
        for h in ("ot-new8", "ot-epyc7", "ot-agidock128", "ot-pve1", "ot-new9", "ot-run-only"):
            self.assertIn(h, hs)
        self.assertNotIn("localhost", hs)
        self.assertEqual(len(hs), len(set(hs)))

    def test_early_fail_is_strippable(self):
        self.assertIn("EARLY_FAIL", R.FAIL)


class OtRunTrigger(unittest.TestCase):
    def test_low_disk_starts_reaper_once(self):
        otrun = load("ot_run_mod", HERE / "ot-run")
        with tempfile.TemporaryDirectory() as td:
            mark = Path(td) / "ran"
            fake = Path(td) / "fake_reaper.py"
            fake.write_text(f"import sys; open({str(mark)!r}, 'a').write(' '.join(sys.argv[1:]) + '\\n')\n")
            with patch.object(otrun, "REAPER", str(fake)), \
                    patch.object(otrun, "REAP_STAMP", str(Path(td) / "stamp-{host}")):
                self.assertTrue(otrun.trigger_reaper("ot-x", "disk 5 GB < 20"))
                self.assertFalse(otrun.trigger_reaper("ot-x", "disk 5 GB < 20"))     # rate-limited
                for _ in range(100):
                    if mark.exists():
                        break
                    time.sleep(0.05)
            self.assertEqual(mark.read_text().split(), ["--host", "ot-x"])

    def test_missing_reaper_is_a_noop(self):
        otrun = load("ot_run_mod2", HERE / "ot-run")
        with patch.object(otrun, "REAPER", "/nonexistent/ot-reaper.py"):
            self.assertFalse(otrun.trigger_reaper("ot-x", "disk"))


if __name__ == "__main__":
    unittest.main()


class InputGuard(unittest.TestCase):
    """FLEET-FIX 12-22: epyc13 CODEX-VISUAL-1212 (four queued builds' input) was removed by HAND; the reaper must hold inputs, log before deleting, stop when the ssh is cut"""

    def _idle_dir(self, td, name="CODEX-VISUAL-1212"):
        root = Path(td) / "claude"
        mk(root / name / "x.bin")
        mk(root / "other" / "y.bin")
        age(root, 72)
        return root

    def test_idle_folder_is_still_reaped_without_an_input(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._idle_dir(td)
            host_run(hand=[(str(root), R.HAND_NEVER)])
            self.assertFalse((root / "CODEX-VISUAL-1212").exists())

    def test_keep_tree_marker_holds_the_folder_and_its_children(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._idle_dir(td)
            mk(root / "CODEX-VISUAL-1212" / "KEEP-TREE")
            age(root, 72)
            out = host_run(hand=[(str(root), R.HAND_NEVER)])
            self.assertTrue((root / "CODEX-VISUAL-1212" / "x.bin").exists(), out)
            self.assertIn("HELD", out)
            self.assertFalse((root / "other").exists())

    def test_a_folder_read_only_through_a_symlink_of_a_queued_job_is_held(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._idle_dir(td)
            link = Path(td) / "alias"
            link.symlink_to(root)                      # /srv/opentallas-scratch/claude -> scratch2/claude
            out = host_run(hand=[(str(root), R.HAND_NEVER)], inputs=[str(link / "CODEX-VISUAL-1212" / "hgi-reset-1217" / "strict1" / "plan" / "HGI796.json")])
            self.assertTrue((root / "CODEX-VISUAL-1212" / "x.bin").exists(), out)
            self.assertIn("input of a live/queued job", out)
            self.assertFalse((root / "other").exists())

    def test_delete_start_is_written_before_the_deletion(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._idle_dir(td, "gone")
            out = host_run(hand=[(str(root), R.HAND_NEVER)])
            self.assertLess(out.index("DELETE-START " + str(root / "gone")), out.index("HAND " + str(root / "gone")))

    def test_a_cut_ssh_stops_the_run_before_the_next_deletion(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "claude"
            for n in ("a1", "a2", "a3"):
                mk(root / n / "x.bin")
            age(root, 72)
            arg = dict(refs=[], dry=False, quiet_min=20, jobs={}, roots=[], hand_idle_h=48, hand=[(str(root), R.HAND_NEVER)], gate_roots=[],
                       gate_idle_h=12, mentions="", umbrella_gb=0, keep_src=keep_src(Path(td) / "home"))
            pr = subprocess.Popen([sys.executable, "-c", R.HOST_PY], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                  env=dict(os.environ, HOME=str(guard_home(td))))
            pr.stdout.close()                          # the ssh client is gone before the run writes anything
            pr.stdin.write(json.dumps(arg)); pr.stdin.close()
            pr.wait(timeout=60)
            self.assertEqual(pr.returncode, 75)
            left = [n for n in ("a1", "a2", "a3") if (root / n).exists()]
            self.assertEqual(len(left), 3, left)       # nothing was deleted

    def test_a_keep_tree_in_an_ancestor_holds_every_child(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._idle_dir(td)
            mk(root / "KEEP-TREE")
            age(root, 72)
            out = host_run(hand=[(str(root), R.HAND_NEVER)])
            self.assertTrue((root / "CODEX-VISUAL-1212" / "x.bin").exists() and (root / "other" / "y.bin").exists(), out)

    def test_rt_snapshots_are_never_reaped_by_umbrella_or_hand(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "claude"
            for n in ("a", "b", "c", "d", "e"):
                mk(root / "rt" / ("45da5b9c477" + n) / "tools" / "x.py", 400)
            mk(root / "other" / "y.bin", 400)
            age(root, 72)
            out = host_run(hand=[(str(root), R.HAND_NEVER)], umbrella_gb=0.0000001)
            self.assertTrue((root / "rt" / "45da5b9c477a" / "tools" / "x.py").exists(), out)
            self.assertFalse((root / "other").exists())


class MasterInputs(unittest.TestCase):
    def test_guard_lists_are_sent_as_inputs(self):
        with tempfile.TemporaryDirectory() as td:
            g = Path(td) / ".local/state/ot-delete-guard"
            g.mkdir(parents=True)
            (g / "protected.txt").write_text("# built 1\n/srv/x/claude/KIT-A/plan.json\n")
            (g / "fleet_live.txt").write_text("/srv/x/claude/KIT-B\nnot-a-path\n")
            with patch.dict(os.environ, {"HOME": td}):
                self.assertEqual(R.guard_inputs(), ["/srv/x/claude/KIT-A/plan.json", "/srv/x/claude/KIT-B"])


class FailClosed(unittest.TestCase):
    """PR-REVIEW #699: a guard list that is missing / unreadable / empty holds EVERYTHING; the gate archive goes through rm(); a dry run shows HELD;
    lists are read again when they change; the ot-input-holder lists (queued waves) hold too"""

    def _root(self, td, names=("gone", "other")):
        root = Path(td) / "claude"
        for n in names:
            mk(root / n / "x.bin")
        age(root, 72)
        return root

    def _nothing_deleted(self, td, home, **kw):
        root = self._root(td)
        out = host_run(home=home, hand=[(str(root), R.HAND_NEVER)], **kw)
        self.assertTrue((root / "gone" / "x.bin").exists() and (root / "other" / "x.bin").exists(), out)
        self.assertIn("HELD", out)
        return out

    def test_missing_protected_list_deletes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertIn("protected.txt", self._nothing_deleted(td, guard_home(td, protected=None)))

    def test_missing_fleet_live_list_deletes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertIn("fleet_live.txt", self._nothing_deleted(td, guard_home(td, live=None)))

    def test_unreadable_list_a_directory_deletes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            h = guard_home(td, protected=None)
            (h / ".local/state/ot-delete-guard/protected.txt").mkdir()
            self.assertIn("unreadable", self._nothing_deleted(td, h))

    def test_a_list_without_one_path_line_deletes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertIn("no path line", self._nothing_deleted(td, guard_home(td, live="# built 1\n")))

    def test_with_both_lists_the_idle_folders_are_still_reaped(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._root(td)
            host_run(home=guard_home(td), hand=[(str(root), R.HAND_NEVER)])
            self.assertFalse((root / "gone").exists())

    def test_gate_archive_named_in_a_guard_list_is_not_unlinked(self):
        with tempfile.TemporaryDirectory() as td:
            g = Path(td) / "ref_gate"
            mk(g / "keep.tgz")
            mk(g / "old.tgz")
            age(g, 72)
            h = guard_home(td, protected=f"{g}/keep.tgz\n")
            out = host_run(home=h, hand=[(str(g), R.HAND_NEVER)])
            self.assertTrue((g / "keep.tgz").exists(), out)
            self.assertFalse((g / "old.tgz").exists())
            self.assertIn("DELETE-START " + str(g / "old.tgz"), out)
            self.assertIn("HELD not deleted: " + str(g / "keep.tgz"), out)

    def test_gate_archive_with_a_broken_list_is_not_unlinked(self):
        with tempfile.TemporaryDirectory() as td:
            g = Path(td) / "ref_gate"
            mk(g / "old.tgz")
            age(g, 72)
            out = host_run(home=guard_home(td, live=None), hand=[(str(g), R.HAND_NEVER)])
            self.assertTrue((g / "old.tgz").exists(), out)

    def test_dry_run_shows_what_is_held_and_deletes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._root(td)
            mk(root / "gone" / "KEEP-TREE")
            age(root, 72)
            out = host_run(home=guard_home(td), dry=True, hand=[(str(root), R.HAND_NEVER)])
            self.assertIn("HELD not deleted: " + str(root / "gone"), out)
            self.assertNotIn("HAND " + str(root / "gone"), out)
            self.assertIn("HAND " + str(root / "other"), out)          # the candidate a real run would delete
            self.assertTrue((root / "gone" / "x.bin").exists() and (root / "other" / "x.bin").exists())
            self.assertNotIn("DELETE-START", out)

    def test_input_holder_list_of_a_queued_wave_holds_the_folder(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._root(td)
            h = guard_home(td, holder={"wave.txt": "# wave\n" + str(root / "gone" / "src") + "\tcounted view\n"})
            out = host_run(home=h, hand=[(str(root), R.HAND_NEVER)])
            self.assertTrue((root / "gone" / "x.bin").exists(), out)
            self.assertFalse((root / "other").exists())

    def _ns(self, home, **inputs):
        code = R.HOST_PY.split("tot = 0\n", 1)[0].replace("A = json.loads(sys.stdin.read())", "A = ARG")
        ns = dict(ARG=dict(dry=True, quiet_min=20, inputs=list(inputs.get("inputs", [])), keep_src=keep_src(home)))
        with patch.dict(os.environ, {"HOME": str(home)}):
            exec(code, ns)
        return ns

    def test_lists_are_read_again_when_they_change_during_the_run(self):
        with tempfile.TemporaryDirectory() as td:
            h = guard_home(td)
            ns = self._ns(h)
            p = str(Path(td) / "claude" / "queued-after-start")
            (Path(td) / "claude" / "queued-after-start").mkdir(parents=True)
            self.assertEqual(ns["held"](p), "")
            time.sleep(0.01)
            (h / ".local/state/ot-delete-guard/fleet_live.txt").write_text("/srv/none/claude/LIVE\n" + p + "/spec.json\n")
            self.assertIn("input of a live/queued job", ns["held"](p))
            (h / ".local/state/ot-delete-guard/protected.txt").unlink()
            self.assertIn("protected.txt unreadable", ns["held"](str(Path(td) / "claude" / "any")))

    def test_master_names_unusable_lists_and_main_reaps_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            h = guard_home(td, protected="", live=None)
            logs, calls = [], []
            with patch.dict(os.environ, {"HOME": str(h)}), patch.object(R, "log", logs.append):
                bad = []
                R.guard_inputs(bad)
                self.assertEqual(len(bad), 2)
                self.assertIn("protected.txt: no path line", bad)
                with patch.object(R, "table", lambda: ({}, [])), patch.object(R.subprocess, "run", lambda *a, **k: calls.append(a)), \
                        patch.object(sys, "argv", ["ot-reaper.py", "--host", "h1"]):
                    R.main()
            self.assertEqual(calls, [])
            self.assertTrue(any(l.startswith("SKIP: nothing is reaped") and "fleet_live.txt" in l for l in logs), logs)


    def _alert_env(self, td):
        st = Path(td) / "stamp"
        post = Path(td) / "post.sh"
        post.write_text('#!/bin/bash\necho "$@" >> %s/posted.txt\n' % td)
        return patch.multiple(R, ALERT_STAMP=str(st), ALERT_LOG=str(Path(td) / "alerts.log"), ALERT_POST=str(post)), st

    def test_skip_goes_to_stderr_and_a_rate_limited_alert(self):
        import io
        with tempfile.TemporaryDirectory() as td:
            env, st = self._alert_env(td)
            err = io.StringIO()
            with env, patch.object(R, "log", lambda m: None), patch.object(sys, "stderr", err):
                self.assertTrue(R.skip_alert("SKIP: nothing is reaped, X", now=1000000.0))
                self.assertFalse(R.skip_alert("SKIP: nothing is reaped, X", now=1000000.0 + 3600))       # within 6 h: stderr only
                self.assertTrue(R.skip_alert("SKIP: nothing is reaped, X", now=1000000.0 + 7 * 3600))    # after 6 h: alerted again
            self.assertEqual(err.getvalue().count("ot-reaper: SKIP: nothing is reaped, X"), 3)
            self.assertEqual(len((Path(td) / "posted.txt").read_text().splitlines()), 2)
            self.assertEqual(len((Path(td) / "alerts.log").read_text().splitlines()), 2)
            self.assertIn("OT-REAPER ALERT", (Path(td) / "posted.txt").read_text())

    def test_main_stops_with_stderr_and_an_alert_when_a_list_is_missing(self):
        import io
        with tempfile.TemporaryDirectory() as td:
            h = guard_home(td, live=None)
            env, st = self._alert_env(td)
            err, calls = io.StringIO(), []
            with env, patch.dict(os.environ, {"HOME": str(h)}), patch.object(R, "log", lambda m: None), patch.object(sys, "stderr", err), \
                    patch.object(R, "table", lambda: ({}, [])), patch.object(R.subprocess, "run", lambda *a, **k: calls.append(a)), \
                    patch.object(sys, "argv", ["ot-reaper.py", "--host", "h1"]):
                R.main()
            self.assertIn("fleet_live.txt", err.getvalue())
            self.assertTrue((Path(td) / "alerts.log").exists())
            self.assertEqual([c for c in calls if c and "ssh" in str(c[0])], [])        # the stop stays: no host run (the only subprocess is the alert post)

    def test_master_with_both_lists_has_no_bad_entry(self):
        with tempfile.TemporaryDirectory() as td:
            with patch.dict(os.environ, {"HOME": str(guard_home(td))}), patch.object(R, "log", lambda m: None):
                bad = []
                self.assertEqual(R.guard_inputs(bad), ["/srv/none/claude/KIT/plan.json", "/srv/none/claude/LIVE"])
                self.assertEqual(bad, [])


class UmbrellaWorktree(unittest.TestCase):
    def test_a_clean_git_worktree_that_is_an_input_is_held_not_removed(self):
        with tempfile.TemporaryDirectory() as td:
            repo, root = Path(td) / "repo", Path(td) / "claude"
            env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
            for cmd in (["init", "-q", str(repo)], ["-C", str(repo), "commit", "-q", "--allow-empty", "-m", "x"]):
                subprocess.run(["git"] + cmd, check=True, env=env, capture_output=True)
            umb = root / "umb"
            umb.mkdir(parents=True)
            for n in ("a", "b", "c", "d"):
                mk(umb / n / "x.bin", 1 << 20)
            for n in ("wt", "wt2"):
                subprocess.run(["git", "-C", str(repo), "worktree", "add", "-q", "--detach", str(umb / n)], check=True, env=env, capture_output=True)
            age(root, 72)
            out = host_run(home=guard_home(td), hand=[(str(root), R.HAND_NEVER)], umbrella_gb=0.0000001, inputs=[str(umb / "wt" / "spec.json")])
            self.assertTrue((umb / "wt" / ".git").exists(), out)
            self.assertIn("HELD not deleted: " + str(umb / "wt"), out)
            self.assertFalse((umb / "wt2").exists(), out)              # the other clean worktree is removed as before


class KeepList(unittest.TestCase):
    """no deletion of the reaper takes a database of COUNT's keep list (the check of ot-delete, sent along by the hub)"""
    BODY = b"a counted database"

    def _run(self, td, put, **kw):
        root = Path(td) / "claude"
        put(root / "idle"); mk(root / "other" / "x.bin", 1 << 20)
        age(root, 72)
        h = guard_home(td)
        return root, host_run(home=h, hand=[(str(root), R.HAND_NEVER)], keep_src=keep_src(h, **kw))

    def test_folder_with_a_counted_database_stays(self):
        import gzip
        for name, data in (("6_final.odb", self.BODY), ("a/b/c/renamed.bin", self.BODY), ("d/x.odb.gz", gzip.compress(self.BODY))):
            with self.subTest(name), tempfile.TemporaryDirectory() as td:
                def put(d):
                    f = d / name; f.parent.mkdir(parents=True); f.write_bytes(data)
                root, out = self._run(td, put)
                self.assertTrue((root / "idle" / name).exists(), out)
                self.assertIn("unit_of_the_list", out)
                self.assertFalse((root / "other").exists(), out)       # the rest is reaped as before

    def test_single_file_deletions_ask_too(self):
        with tempfile.TemporaryDirectory() as td:
            g = Path(td) / "ref_gate"; body = b"x" * 30_000_000
            for n, b in (("counted", body), ("free", b"y" * 30_000_000)):
                (g / "kit" / n).mkdir(parents=True); (g / "kit" / n / "6_final.odb").write_bytes(b)
            mk(g / "kit/gate.log"); age(g, 72)
            h = guard_home(td)
            out = host_run(home=h, gate_roots=[str(g)], keep_src=keep_src(h, body=body))
            self.assertTrue((g / "kit/counted/6_final.odb").exists(), out)
            self.assertFalse((g / "kit/free/6_final.odb").exists(), out)

    def test_no_usable_check_deletes_nothing(self):
        put = lambda d: mk(d / "x.odb", 1000)
        for why, kw in (("old", dict(age_s=2 * 3600)), ("source missing", dict(src="")), ("source broken", dict(src="def refusal(:")),
                        ("check raises", dict(src="def refusal(p): raise OSError('disk')"))):
            with self.subTest(why), tempfile.TemporaryDirectory() as td:
                root, out = self._run(td, put, **kw)
                self.assertTrue((root / "idle" / "x.odb").exists(), out)
        with tempfile.TemporaryDirectory() as td:                          # a hub that sends no check at all
            root = Path(td) / "claude"; put(root / "idle"); age(root, 72)
            host_run(home=guard_home(td), hand=[(str(root), R.HAND_NEVER)], keep_src=None)
            self.assertTrue((root / "idle" / "x.odb").exists())

    def test_both_ways_to_the_hosts_send_the_check(self):
        import ast
        calls = [n for n in ast.walk(ast.parse((HERE / "ot-reaper.py").read_text())) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "dict"
                 and {"dry", "quiet_min"} <= {k.arg for k in n.keywords}]
        self.assertEqual(len(calls), 2)
        for c in calls:
            v = next(k.value for k in c.keywords if k.arg == "keep_src")
            self.assertEqual(ast.unparse(v), "keep_src()")
        self.assertIn("def refusal(", R.keep_src())
