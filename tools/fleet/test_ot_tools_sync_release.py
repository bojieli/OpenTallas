"""TOOL-RELEASE release gate in ot-tools-sync: main -> RT/candidate, RT/current only to a qualified-green candidate (OT_RT_RELEASE=gated);
shadow qualifies beside the old direct flip; one qualification at a time; RED posts once to the author lanes; INFRA is retried, never blamed."""
import fcntl
import importlib.machinery
import importlib.util
import json
import os
import pathlib
import shutil
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
P = str(HERE / "ot-tools-sync")


def load(path=P):
    ld = importlib.machinery.SourceFileLoader("ot_tools_sync_rel", str(path))
    spec = importlib.util.spec_from_loader("ot_tools_sync_rel", ld)
    m = importlib.util.module_from_spec(spec)
    ld.exec_module(m)
    return m


def test_default_qualifier_pins_canonical_active_runtime(tmp_path):
    rt = tmp_path / "fleet-runtime"
    rt.mkdir()
    active = rt / "0123456789ab"
    data = tmp_path / "hub-only-storage"
    (data / "tools/fleet").mkdir(parents=True)
    shutil.copyfile(P, data / "tools/fleet/ot-tools-sync")
    active.symlink_to(data, target_is_directory=True)
    current = rt / "current"
    current.symlink_to(active.name, target_is_directory=True)

    with mock.patch.dict(os.environ, {"OT_RT_ROOT": str(rt)}):
        os.environ.pop("OT_RT_QUALIFIER", None)
        loaded = load(current / "tools/fleet/ot-tools-sync")

    assert loaded.QUALIFIER == active / "tools/release/rt_qualify.py"


class Gate(unittest.TestCase):
    def setUp(self):
        self.m = m = load()
        t = self.t = pathlib.Path(tempfile.mkdtemp())
        m.RT, m.MQ = t / "rt", t / "mq"
        m.RT.mkdir()
        m.MQ.mkdir()
        m.log = lambda msg: None
        m.commit_lane = lambda c: "LANE-" + c[:3]
        m.git = lambda *a, **k: "f" * 40 if a[0] == "rev-parse" else "abc111\nabc222\n"
        self.spawned, self.posts = [], []
        self.tok = m.RELEASE_ACTIVE.set(True)

    def tearDown(self):
        self.m.RELEASE_ACTIVE.reset(self.tok)

    def mode(self, m):
        (self.m.RT / ".release-mode").write_text(m + "\n")

    def gate(self, name="cand0000cand", prev="prev0000prev"):
        return self.m.release_gate("c" * 40, name, prev, spawn=self.spawned.append, poster=self.posts.append)

    def qual(self, name, verdict, **k):
        (self.m.RT / f"{name}.qual.json").write_text(json.dumps({"version": 1, "cand": name, "ref": "prev0000prev", "verdict": verdict,
                                                                  "tier": "full", "only": [], "wall_s": 600,
                                                                  "checks": k.pop("checks", [{"id": "X", "state": "PASS"}]), **k}))

    def test_off_and_manual_sync_flip_directly(self):
        self.mode("gated")
        self.m.RELEASE_ACTIVE.set(False)                      # a manual `sync --sha` is an operator action
        self.assertEqual(self.gate(), "go")
        self.m.RELEASE_ACTIVE.set(True)
        self.mode("off")
        self.assertEqual(self.gate(), "go")
        self.assertEqual(self.spawned, [])

    def test_shadow_qualifies_beside_and_flips(self):
        self.mode("shadow")
        self.assertEqual(self.gate(), "go")
        self.assertEqual(len(self.spawned), 1)
        self.assertEqual(os.readlink(self.m.RT / "candidate"), "cand0000cand")

    def test_gated_starts_one_qualification_then_holds(self):
        self.mode("gated")
        self.assertEqual(self.gate(), "hold")
        argv = self.spawned[0]
        self.assertEqual(argv[:4], ["systemd-run", "--user", "--collect", "--quiet"])      # outlives the oneshot follow / hook unit
        self.assertIn("--unit=ot-rt-qualify-cand0000cand", argv)
        i = argv.index("flock")
        self.assertEqual(argv[i:i + 5], ["flock", "-w", "5", "-o", str(self.m.RT / ".qualify.lock")])
        self.assertIn("infra --cand", argv[-1])                                         # a failed copy / dead qualifier still leaves a verdict
        self.assertIn("rt_qualify.py run --cand", argv[-1])
        self.assertIn(f"--ref {self.m.RT / 'prev0000prev'}", argv[-1])
        self.assertIn("materialize " + "c" * 40, argv[-1])
        with open(self.m.RT / ".qualify.lock", "a+") as f:    # the qualification holds the lock: a newer main waits, nothing new starts
            fcntl.flock(f, fcntl.LOCK_EX)
            self.assertEqual(self.m.qualify_running(), "cand0000cand")
            self.assertEqual(self.gate(name="newer000newe"), "hold")
        self.assertEqual(len(self.spawned), 1)

    def test_gated_green_promotes_and_migration_posts_once(self):
        self.mode("gated")
        self.qual("cand0000cand", "GREEN")
        self.assertEqual(self.gate(), "go")
        self.qual("cand0000cand", "GREEN-MIGRATION", migrations={"MIG-X": {"action": "add drop list"}},
                  checks=[{"id": "PRE:s81_head:w13s", "die": "s81_head", "state": "TIGHTEN-COVERED", "note": "COMPOSEDROP 0->3"}])
        self.assertEqual(self.gate(), "go")
        self.assertEqual(self.gate(), "go")
        self.assertEqual(len(self.posts), 1)
        self.assertIn("MIGRATION [RT-RELEASE -> S81-INT-R3, HEAD-INT-R3, QC-INT-R3, KV-INT-R3", self.posts[0])
        self.assertIn("add drop list", self.posts[0])

    def test_gated_red_holds_and_posts_authors_once(self):
        self.mode("gated")
        self.qual("cand0000cand", "RED", checks=[{"id": "BOOT-MULTISRC", "state": "RED", "note": "ADMISSION_TOOLS FAIL: name 'HH' is not defined"},
                                                  {"id": "PVR-RECEIPT", "state": "PASS", "note": ""}])
        self.assertEqual(self.gate(), "red")
        self.assertEqual(self.gate(), "red")
        self.assertEqual(len(self.posts), 1)
        self.assertIn("NEEDS-ACTION [RT-RELEASE -> LANE-abc", self.posts[0])
        self.assertIn("BOOT-MULTISRC RED", self.posts[0])
        self.assertNotIn("PVR-RECEIPT", self.posts[0])
        self.assertEqual(self.spawned, [])

    def test_gated_infra_retries_then_alerts(self):
        self.mode("gated")
        self.m.QUALIFY_INFRA_RETRIES = 1
        self.qual("cand0000cand", "INFRA")
        self.assertEqual(self.gate(), "hold")
        self.assertEqual(len(self.spawned), 1)               # retried once
        self.qual("cand0000cand", "INFRA")                   # the qualifier rewrites the verdict file: the count lives beside it
        self.assertEqual(self.gate(), "hold")
        self.assertEqual(len(self.spawned), 1)
        self.assertEqual(len(self.posts), 1)
        self.assertIn("not a commit's fault", self.posts[0])

    def test_filtered_or_foreign_verdicts_never_promote(self):
        self.mode("gated")
        self.qual("cand0000cand", "GREEN", tier="fast")
        self.assertNotEqual(self.gate(), "go")
        self.qual("cand0000cand", "GREEN", only=["BOOT-*"])
        self.assertNotEqual(self.gate(), "go")
        self.qual("cand0000cand", "GREEN", checks=[])
        self.assertNotEqual(self.gate(), "go")
        self.qual("cand0000cand", "GREEN", cand="other0000oth")
        self.assertNotEqual(self.gate(), "go")

    def test_requalify_sets_the_verdict_aside(self):
        self.qual("cand0000cand", "INFRA")
        (self.m.RT / "cand0000cand.qual.tries").write_text("2\n")
        self.m.requalify("cand0000cand")
        self.assertIsNone(self.m.load_qual("cand0000cand"))
        self.assertEqual(self.m.infra_tries("cand0000cand"), 0)
        self.assertEqual(len(list(self.m.RT.glob("cand0000cand.qual.json.*"))), 1)

    def test_mode_file_rules_both_entry_points(self):
        self.assertEqual(self.m.release_mode(), self.m.RELEASE_ENV if self.m.RELEASE_ENV in self.m.RELEASE_MODES else "shadow")
        self.mode("gated")
        self.assertEqual(self.m.release_mode(), "gated")
        self.mode("bogus")
        self.assertEqual(self.m.release_mode(), self.m.RELEASE_ENV if self.m.RELEASE_ENV in self.m.RELEASE_MODES else "shadow")

    def test_newest_green_picks_the_furthest_fast_forward(self):
        m = self.m
        for n, v in (("aaaaaaaaaaaa", "GREEN"), ("bbbbbbbbbbbb", "GREEN"), ("cccccccccccc", "RED"), ("dddddddddddd", "GREEN")):
            self.qual(n, v)
        full = {"cur000000000": "0" * 40, "aaaaaaaaaaaa": "a" * 40, "bbbbbbbbbbbb": "b" * 40, "cccccccccccc": "c" * 40, "dddddddddddd": "d" * 40}
        count = {"a" * 40: 2, "b" * 40: 5, "c" * 40: 7}

        def git(*a, **k):
            if a[0] == "rev-parse":
                return full[a[1].split("^")[0]]
            return str(count[a[2].split("..")[1]])
        m.git = git
        m.runtime_ancestor = lambda x, y: not (x == "d" * 40 or y == "d" * 40)   # d is on a side branch
        self.assertEqual(m.newest_green("cur000000000", "e" * 40), "b" * 40)

    def test_prepare_rollout_flips_a_green_candidate_without_rebuilding(self):
        m = self.m
        self.mode("gated")
        m.current = lambda root=None: "prev0000prev"
        m.git = lambda *a, **k: "p" * 40 if "prev" in a[1] else "c" * 40
        m.runtime_ancestor = lambda x, y: x == "p" * 40
        m.materialize = lambda full: (_ for _ in ()).throw(AssertionError("no rebuild of a qualified snapshot"))
        (m.RT / "cccccccccccc").mkdir()
        (m.RT / "prev0000prev").mkdir()
        os.symlink("prev0000prev", m.RT / "current")
        self.qual("cccccccccccc", "GREEN")
        self.assertEqual(m.prepare_rollout("c" * 40, hosts=False, tests=False, coalesce=False), "prev0000prev")
        self.assertEqual(os.readlink(m.RT / "current"), "cccccccccccc")
        self.assertIn("qualified GREEN", (m.RT / "history.log").read_text())

    def test_prepare_rollout_waits_while_qualifying(self):
        m = self.m
        self.mode("gated")
        m.current = lambda root=None: "prev0000prev"
        m.git = lambda *a, **k: "p" * 40 if "prev" in a[1] else "c" * 40
        m.runtime_ancestor = lambda x, y: x == "p" * 40
        m.materialize = lambda full: (_ for _ in ()).throw(AssertionError("nothing is built while a qualification runs"))
        with open(m.RT / ".qualify.lock", "a+") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            (m.RT / ".qualify.json").write_text(json.dumps({"cand": "older0000old"}))
            self.assertIsNone(m.prepare_rollout("c" * 40, hosts=False, tests=False, coalesce=False))


if __name__ == "__main__":
    unittest.main()
