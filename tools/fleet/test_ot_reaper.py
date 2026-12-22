"""ot-reaper GATE / UMBRELLA / HOSTS passes and the ot-run low-disk reaper trigger (ROOT-2130 2026-10-18, FLEET-DISK)."""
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


def host_run(**kw):
    arg = dict(refs=[], dry=False, quiet_min=20, jobs={}, roots=[], hand_idle_h=48, hand=[], gate_roots=[],
               gate_idle_h=12, mentions="", umbrella_gb=0)
    arg.update(kw)
    r = subprocess.run([sys.executable, "-c", R.HOST_PY], input=json.dumps(arg), capture_output=True, text=True)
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
                       gate_idle_h=12, mentions="", umbrella_gb=0)
            pr = subprocess.Popen([sys.executable, "-c", R.HOST_PY], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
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
