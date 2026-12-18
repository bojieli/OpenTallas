"""PUBLISH-GATE-1116: a tree switch is applied only with a matching PASS record of the pre-apply gate.
Runs the tree's real schema / plan_gate_pre / check.py (tools/die_plan) on tools/die_plan/examples/tiny_plan.json."""
import copy, hashlib, json, os, subprocess, sys, tempfile, types, unittest
from pathlib import Path
from unittest import mock
import apply_reviewed_tree_marker as A
import publish_gate as PG

REPO = Path(__file__).resolve().parents[2]
PLAN = REPO / "tools/die_plan/examples/tiny_plan.json"
MANIFEST = "ab" * 32


def test_static_remote_preserves_prepared_paths_and_typed_result(tmp_path, monkeypatch):
    record = {"pre_g0": {"verdict": "FAIL", "pre_failure": {"class": "GENDRY"}}}
    runner = mock.Mock(return_value=types.SimpleNamespace(
        stdout="PG_STATIC " + json.dumps(record) + "\n", stderr="ot-heavy: admitted\n", returncode=0))
    monkeypatch.setenv("OT_PUBGATE_PRE_THREADS", "18")
    result = PG.static_remote("epyc7", str(tmp_path), "/prepared tree", "/prepared tree/plan.json",
                              "/retained bind/asbuilt.json", "plan-sha", runner=runner)
    assert result == record
    command = runner.call_args.args[0]
    assert command[-2] == "epyc7"
    assert "/prepared tree/plan.json" in command[-1]
    assert "/retained bind/asbuilt.json" in command[-1]
    assert f" 18 {PG.STEP_TIMEOUT_S} --tree " in command[-1]


def test_static_host_budget_and_nested_lease(tmp_path, monkeypatch):
    unit = "oth-ubuntu-42-123"
    state = Path("/var/tmp/ot-heavy")
    read_text = Path.read_text
    is_file = Path.is_file
    monkeypatch.setattr(os, "sched_getaffinity", lambda pid: set(range(12)))
    monkeypatch.setenv("OT_HEAVY_UNIT", unit)
    monkeypatch.setenv("OT_HEAVY_DIRECT", "1")
    monkeypatch.setenv("OT_RESET_POOL_J", "99")
    for matching_scope in (False, True):
        contents = {
            Path("/proc/self/cgroup"): f"0::/app.slice/{unit}.scope\n" if matching_scope else "0::/session-1.scope\n",
            state / f"cthr.{unit}": "6\n",
        }
        with mock.patch.object(Path, "read_text", lambda p: contents[p] if p in contents else read_text(p)), \
             mock.patch.object(Path, "is_file", lambda p: p == state / f"res.{unit}" or is_file(p)), \
             mock.patch.object(PG.subprocess, "run") as run:
            run.return_value.returncode = 0
            assert PG._admit_static_host("exact source", tmp_path, "32", "600", "--tree", "/prepared") == 0
        command = run.call_args.args[0]
        env = run.call_args.kwargs["env"]
        assert command[-3:] == ["static", "--tree", "/prepared"]
        if matching_scope:
            assert command[0] == PG.sys.executable
            assert env["OT_RUN_THREADS"] == env["OT_HEAVY_THREADS"] == env["OT_RESET_POOL_J"] == "6"
        else:
            assert command[:6] == ["/usr/local/bin/ot-heavy", "--mem", "120", "--max-wait", "600", "--"]
            assert env["OT_RUN_THREADS"] == env["OT_HEAVY_THREADS"] == env["OT_RESET_POOL_J"] == "12"
            assert env["OT_HEAVY_PRIO"] == "die" and "OT_HEAVY_DIECLASS" not in env   # FABLE-FLOW-0247 1.14: die-class PRE
            assert "OT_HEAVY_DIRECT" not in env and "OT_HEAVY_UNIT" not in env



class DryGenRuntimeTests(unittest.TestCase):
    def test_dry_gen_follows_normal_wave_runtime_and_keeps_item_pin(self):
        import kit_wave as KW

        cfg = {"dies": {"kv": {"event": "old"}}}
        runtime = {"tools_rt": "/rt/0123456789ab", "tools_sha": "0123456789ab"}
        with tempfile.TemporaryDirectory() as work:
            for pinned in (False, True):
                with self.subTest(pinned=pinned):
                    spec = {"src": "/source"}
                    if pinned:
                        spec["gen_tools_manifest_sha"] = "cohort-sha"
                    with mock.patch.object(KW, "load_config", return_value=copy.deepcopy(cfg)), \
                         mock.patch.object(KW, "spec_for", return_value=spec), \
                         mock.patch.object(KW, "rt_tools_fields", return_value=runtime) as resolve:
                        record = PG.dry_gen("{}", "kv", "hub", "type", work, "intel2",
                                            "intel1", run_unit=False, want=MANIFEST)
                    stored = json.loads((Path(record["dir"]) / "spec.json").read_text())
                    if pinned:
                        resolve.assert_not_called()
                        self.assertEqual(stored["gen_tools_manifest_sha"], "cohort-sha")
                        self.assertNotIn("tools_rt", stored)
                    else:
                        resolve.assert_called_once()
                        self.assertEqual(stored["tools_rt"], runtime["tools_rt"])
                        self.assertEqual(stored["tools_sha"], runtime["tools_sha"])

class TC:
    @staticmethod
    def identity(die, tree, want, hosts, checker): return dict(die=die, tree=tree)
    @staticmethod
    def read(d, ident): return dict(state="ok", full_ok=True, running=False, main_sha="a" * 40)
    @staticmethod
    def location(d, ident): return Path(d) / "x"


def sha(b): return hashlib.sha256(b).hexdigest()


def mk_view(tree, name="v1", fg=b"face guard source v1\n"):
    v = Path(tree) / "physical/ref_tile/x/views" / name
    le = v / "landing_evidence"
    le.mkdir(parents=True)
    (le / "face_guard_source.py").write_bytes(fg)
    (le / "netlist.v").write_bytes(b"module m; endmodule\n")
    (le / "manifest.json").write_text(json.dumps({"sha256": {"face_guard_source.py": sha(fg), "netlist.v": sha(b"module m; endmodule\n")}}))
    (v / "provenance.json").write_text(json.dumps({"kit": {"face_guard_sha256": sha(fg)}}))
    return v


def mk_tree(td, plan_obj=None, with_view=True):
    tree = Path(td) / "tree"
    tree.mkdir()
    os.symlink(REPO / "tools", tree / "tools")
    plan = tree / "plan.json"
    plan.write_text(json.dumps(plan_obj if plan_obj is not None else json.loads(PLAN.read_text())))
    if with_view:
        mk_view(tree)
    return tree, plan


def mk_publishable_tree(td):
    """Use the actual tiny die RTL and the checked-in plan as the unchanged parent for PRE."""
    tree, plan = mk_tree(td)
    rtl = tree / "generated"
    subprocess.run([sys.executable, "-I", str(tree / "tools/die_plan/gen.py"), "rtl", str(plan),
                    "--rtl-root", str(tree), "--out", str(rtl)], check=True)
    files = [str(f.relative_to(tree)) for f in sorted(rtl.glob("*.sv")) if f.name != "tiny_top.sv"]
    files.append("tools/die_plan/examples/tiny_leaves.sv")
    (tree / "asbuilt_run_tiny.json").write_text(json.dumps({
        "top": "tiny_top", "base": ".", "netlist": ["generated/tiny_top.sv"], "files": files, "rtl_roots": [],
    }))
    return tree, plan


def mk_coord(td):
    c = Path(td) / "coord"
    (c / "autopilot").mkdir(parents=True)
    (c / "lanes/handoff").mkdir(parents=True)
    d = {"src": "/x/old", "event": "E0", "plan": "/p0", "plan_sha256": "s0", "pilot_item": "t1", "work_root": "/tmp/pgwork"}
    (c / "autopilot/kit_wave.json").write_text(json.dumps({"dies": {"kv": d}}))
    return c


def cand(tree, plan):
    return {"die": "kv", "tree": str(tree), "manifest_hash": MANIFEST, "smoke": "PASS", "plan": str(plan),
            "plan_sha256": sha(Path(plan).read_bytes()), "hosts": ["epyc10"]}


def local_static(host, tree, plan, asbuilt, plan_sha):
    return PG.run_static(tree, plan, asbuilt, plan_sha, tempfile.mkdtemp(prefix="pgt-"),
                         remap_base=str(PLAN))


def hash_static(host, tree, plan, asbuilt, plan_sha):
    """schema / PRE / G0 are exercised by the two real-tool tests (PRE alone takes ~20 s); the rest run the real hash check only"""
    f, n = PG.check_hashes(tree, plan, plan_sha)
    cf = PG.check_contained(tree, plan)
    ok = {"verdict": "PASS"}
    return {"schema": ok, "pre_g0": ok, "hashes": {"verdict": "PASS" if not f and n else "FAIL", "views": n, "findings": f},
            "contained": {"verdict": "PASS" if not cf else "FAIL", "findings": cf}}


def dry_pass(text, die, item, kind, host, want):
    cfg = json.loads(text)["dies"][die]
    assert cfg["src"] != "/x/old" and item == "t1"             # the dry gen sees the PROJECTED die config and the pilot item
    return {"verdict": "PASS", "item": item}


def dry_must_not_run(*a):
    raise AssertionError("dry gen stub: raises (LATENCY-R 11-18: it runs alongside the static checks, a raise is a recorded FAIL)")


class Gate(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.mkdtemp(prefix="pgtest-")
        self.c = mk_coord(self.td)

    def gate(self, tree, plan, dry=dry_pass, static=hash_static):
        return PG.run_gate(self.c, cand(tree, plan), "/x/old", "E0", static_fn=static, dry_fn=dry, TC=TC)

    def apply(self, tree, plan):
        return A.apply_marker(self.c, cand(tree, plan), "/x/old", "E0", pilot_item="t1", TC=TC)

    def test_good_tree_passes_and_applies(self):
        tree, plan = mk_publishable_tree(self.td)
        rec = self.gate(tree, plan, static=local_static)
        self.assertEqual(rec["verdict"], "PASS", json.dumps(rec["checks"])[:900])
        self.assertTrue(all(rec["checks"][c]["verdict"] == "PASS" for c in PG.CHECKS))
        self.assertEqual(rec["checks"]["hashes"]["views"], 1)
        self.assertEqual(PG.require_pass(self.c, "kv", str(tree), MANIFEST, cand(tree, plan)["plan_sha256"]), "")
        r = self.apply(tree, plan)
        self.assertEqual(r["applied"], "kv")
        d = json.loads((self.c / "autopilot/kit_wave.json").read_text())["dies"]["kv"]
        self.assertEqual(d["src"], str(tree))

    def test_bad_schema_field_refuses(self):
        p = json.loads(PLAN.read_text())
        p["clock"]["die_tree"] = {"id": "advisory", "taps": 11571}       # the D8 class: an unknown advisory field
        tree, plan = mk_tree(self.td, p)
        rec = self.gate(tree, plan, dry=dry_must_not_run, static=local_static)
        self.assertEqual(rec["verdict"], "FAIL")
        self.assertEqual(rec["checks"]["schema"]["verdict"], "FAIL")
        self.assertIn("die_tree", rec["checks"]["schema"]["tail"])
        self.assertEqual(rec["checks"]["pre_g0"]["verdict"], "FAIL")
        self.assertEqual(rec["checks"]["dry_gen"]["verdict"], "FAIL")           # LATENCY-R 11-18: runs alongside the static checks (here it raises: recorded FAIL)
        with self.assertRaises(AssertionError) as cm:
            self.apply(tree, plan)
        self.assertIn("publish gate", str(cm.exception))
        self.assertEqual(json.loads((self.c / "autopilot/kit_wave.json").read_text())["dies"]["kv"]["src"], "/x/old")

    def test_wrong_view_hash_refuses(self):
        tree, plan = mk_tree(self.td)
        v = mk_view(tree, "v2")
        os.chmod(v / "landing_evidence/face_guard_source.py", 0o644)
        (v / "landing_evidence/face_guard_source.py").write_bytes(b"a different frozen view file\n")   # the D5 class
        rec = self.gate(tree, plan, dry=dry_must_not_run)
        self.assertEqual(rec["verdict"], "FAIL")
        h = rec["checks"]["hashes"]
        self.assertEqual(h["verdict"], "FAIL")
        self.assertTrue(any("v2" in f and "face_guard_source.py" in f for f in h["findings"]), h["findings"])
        self.assertFalse(any("v1" in f for f in h["findings"]))
        with self.assertRaises(AssertionError):
            self.apply(tree, plan)

    def test_provenance_face_guard_mismatch_alone_refuses(self):
        tree, plan = mk_tree(self.td, with_view=False)
        v = mk_view(tree)
        (v / "provenance.json").write_text(json.dumps({"kit": {"face_guard_sha256": sha(b"other")}}))
        rec = self.gate(tree, plan, dry=dry_must_not_run)
        self.assertTrue(any("provenance kit.face_guard_sha256" in f for f in rec["checks"]["hashes"]["findings"]))

    def test_plan_outside_the_tree_refuses(self):         # S81 D4: plan + census sidecar in a lane dir on one host
        tree, plan = mk_tree(self.td)
        lane = Path(self.td) / "lane/die_plan/s81"
        (lane / "census").mkdir(parents=True)
        (lane / "census/s81_lanes.tsv").write_text("x\n")
        outside = lane / "plan.json"
        outside.write_text(plan.read_text())
        rec = self.gate(tree, outside, dry=dry_must_not_run)
        self.assertEqual(rec["verdict"], "FAIL")
        c = rec["checks"]["contained"]
        self.assertEqual(c["verdict"], "FAIL")
        self.assertTrue(any("outside the tree" in f for f in c["findings"]), c)
        with self.assertRaises(AssertionError):
            self.apply(tree, outside)

    def test_plan_naming_a_file_outside_the_tree_refuses(self):
        side = Path(self.td) / "elsewhere.json"
        side.write_text("{}")
        p = json.loads(PLAN.read_text())
        p["extra_input"] = str(side)
        tree, plan = self._tp(p)
        self.assertEqual(PG.check_contained(tree, plan), [] if not str(side).startswith("/srv/") else PG.check_contained(tree, plan))
        f = PG.check_contained(tree, plan, roots=(self.td,))
        self.assertTrue(any("elsewhere.json" in x for x in f), f)
        (Path(tree) / "inside.json").write_text("{}")             # a sidecar inside the tree is fine
        p["extra_input"] = str(Path(tree) / "inside.json")
        Path(plan).write_text(json.dumps(p))
        self.assertEqual(PG.check_contained(tree, plan, roots=(self.td,)), [])

    def _tp(self, p):
        tree, plan = mk_tree(tempfile.mkdtemp(dir=self.td), p)
        return tree, plan

    def test_dry_gen_failure_refuses(self):
        tree, plan = mk_tree(self.td)
        rec = self.gate(tree, plan, dry=lambda *a: {"verdict": "FAIL", "why": "stage gen: face_guard hash != provenance"})
        self.assertEqual(rec["verdict"], "FAIL")
        with self.assertRaises(AssertionError):
            self.apply(tree, plan)

    def test_no_record_refuses(self):
        tree, plan = mk_tree(self.td)
        with self.assertRaises(AssertionError) as cm:
            self.apply(tree, plan)
        self.assertIn("no PASS record", str(cm.exception))

    def test_record_is_keyed_to_the_manifest_and_plan(self):
        tree, plan = mk_tree(self.td)
        self.assertEqual(self.gate(tree, plan)["verdict"], "PASS")
        ps = cand(tree, plan)["plan_sha256"]
        self.assertIn("no PASS record", PG.require_pass(self.c, "kv", str(tree), "cd" * 32, ps))       # another manifest sha
        self.assertIn("plan_sha256", PG.require_pass(self.c, "kv", str(tree), MANIFEST, "0" * 64))
        self.assertIn("tree", PG.require_pass(self.c, "kv", "/other/tree", MANIFEST, ps))
        rp = PG.record_path(self.c, "kv", MANIFEST)
        r = json.loads(rp.read_text()); r["checks"]["dry_gen"]["verdict"] = "FAIL"; rp.write_text(json.dumps(r))
        self.assertIn("checks not PASS: dry_gen", PG.require_pass(self.c, "kv", str(tree), MANIFEST, ps))

    def test_gate_that_cannot_run_is_a_fail(self):
        tree, plan = mk_tree(self.td)
        def boom(*a): raise OSError("ssh dropped")
        rec = PG.run_gate(self.c, cand(tree, plan), "/x/old", "E0", static_fn=boom, dry_fn=dry_pass, TC=TC)
        self.assertEqual(rec["verdict"], "FAIL")
        self.assertIn("ssh dropped", rec["checks"]["gate"]["why"])

    def test_the_projection_never_touches_the_live_config(self):
        tree, plan = mk_tree(self.td)
        before = (self.c / "autopilot/kit_wave.json").read_text()
        self.gate(tree, plan)
        self.assertEqual((self.c / "autopilot/kit_wave.json").read_text(), before)
        self.assertFalse(list((self.c / "lanes/handoff").iterdir()))


class Concurrent(unittest.TestCase):
    def test_static_and_dry_gen_run_at_the_same_time(self):
        import threading
        td = tempfile.mkdtemp(prefix="pgconc-"); c = mk_coord(td); tree, plan = mk_tree(td)
        both = threading.Barrier(2, timeout=20)

        def static(*a):
            both.wait(); return {k: {"verdict": "PASS"} for k in ("schema", "pre_g0", "hashes", "contained")}

        def dry(*a):
            both.wait(); return {"verdict": "PASS"}
        rec = PG.run_gate(c, cand(tree, plan), "/x/old", "E0", static_fn=static, dry_fn=dry, TC=TC)   # serial calls would break the barrier
        self.assertEqual(rec["verdict"], "PASS"); self.assertEqual(rec["advisory"], [])
        self.assertIn("gate_s", rec)


def test_publish_gate_preserves_exact_pre_failure_after_truncated_advisories(tmp_path, monkeypatch):
    tree, plan = mk_tree(str(tmp_path))
    plan_sha = PG.sha256_file(plan)
    record = tmp_path / "pre cache" / plan_sha[:16] / ("a" * 16 + ".json")
    record.parent.mkdir(parents=True)
    findings = ["FAIL ROWS-NO-PROOF nine source types lack emitted proof",
                "FAIL ADV-RESET-NAME cbf_q00__cl1b5a6458: TREE-ERROR (_Timeout: )"]
    rec = {"record": "PRE-RECORD-1125", "tree": str(tree), "plan": str(plan), "plan_sha256": plan_sha,
           "result": "FAIL", "fails": findings}
    record.write_text(json.dumps(rec))
    out = f"LIST PRE-RECORD {record} plan_sha256 {plan_sha[:12]} result FAIL\n" + "PRE advisory\n" * 90
    rc = 1

    def sub(argv, cwd, timeout=None):
        return (rc, out) if argv[2].endswith("plan_gate_pre.py") else (0, "")

    monkeypatch.setattr(PG, "_sub", sub)
    pre = PG.run_static(tree, plan, plan_sha256=plan_sha, work=tmp_path / "work")["pre_g0"]
    assert pre["verdict"] == "FAIL" and pre["pre_rc"] == 1 and pre["g0_rc"] == 0
    assert "PRE-RECORD" not in pre["tail"]
    assert pre["pre_failure"] == {"record": str(record), "findings": findings, "finding_count": 2}

    record.write_text(json.dumps(dict(rec, plan_sha256=plan_sha[:-1] + ("1" if plan_sha[-1] != "1" else "2"))))
    assert "pre_failure" not in PG.run_static(tree, plan, plan_sha256=plan_sha, work=tmp_path / "work")["pre_g0"]
    rc = 0
    passed = PG.run_static(tree, plan, plan_sha256=plan_sha, work=tmp_path / "work")["pre_g0"]
    assert passed["verdict"] == "PASS" and "pre_failure" not in passed


class RtToolsForPreG0(unittest.TestCase):
    """PUBGATE-PREG0 11-23: PRE/G0 run the rt checkout's tools (tool_root), not the candidate tree's frozen copy, so rt fixes reach a published tree."""
    def setUp(self):
        self.td = tempfile.mkdtemp(prefix="pgrt-")
        self.tree, self.plan = mk_tree(self.td)
        self.rt = Path(self.td) / "rt"
        d = self.rt / "tools" / "die_plan"
        d.mkdir(parents=True)
        (d / "plan_gate_pre.py").write_text("# rt")
        (d / "check.py").write_text("# rt")

    def run_calls(self, **kw):
        seen = []
        orig = PG._sub
        PG._sub = lambda argv, cwd, timeout=None: (seen.append(argv), (0, ""))[1]
        try:
            res = PG.run_static(self.tree, self.plan, None, None, tempfile.mkdtemp(prefix="pgrtw-"), **kw)
        finally:
            PG._sub = orig
        pre = [a for a in seen if any(str(x).endswith("plan_gate_pre.py") for x in a)][0]
        g0 = [a for a in seen if any(str(x).endswith("check.py") for x in a)][0]
        return res, pre, g0

    def test_rt_tools_used_when_present(self):
        res, pre, g0 = self.run_calls(tool_root=str(self.rt))
        self.assertIn(str(self.rt / "tools/die_plan/plan_gate_pre.py"), pre)
        self.assertIn(str(self.rt / "tools/die_plan/check.py"), g0)
        self.assertIn("--tree", pre); self.assertEqual(pre[pre.index("--tree") + 1], str(self.tree))
        self.assertEqual(res["pre_g0"]["tools"], "rt")

    def test_runtime_pre_checks_schema_in_its_composed_launch_tree(self):
        composer = self.rt / "tools/autopilot/rt_launch_tree.sh"
        composer.parent.mkdir(parents=True)
        composer.write_text("#!/bin/bash\n")
        work = Path(self.td) / "gate-work"
        launch = PG.pre_launch_dir(work, self.rt, self.tree)
        calls = []

        def sub(argv, cwd, timeout=None):
            calls.append((argv, cwd))
            return 0, ""

        orig = PG._sub
        PG._sub = sub
        try:
            PG.run_static(self.tree, self.plan, work=work, tool_root=self.rt)
        finally:
            PG._sub = orig
        compose = (["bash", str(composer), str(self.tree), str(self.rt), launch], str(self.tree))
        self.assertEqual(calls[1], compose)
        pre, cwd = calls[2]
        self.assertEqual(cwd, launch)
        self.assertEqual(pre[pre.index("--tree") + 1], launch)
        self.assertEqual(pre[pre.index("--plan") + 1], str(self.plan))

    def test_tree_tools_without_tool_root_or_incomplete_rt(self):
        res, pre, _ = self.run_calls()
        self.assertTrue(pre[2].startswith(str(self.tree)))
        self.assertEqual(res["pre_g0"]["tools"], "tree")
        (self.rt / "tools/die_plan/check.py").unlink()
        res, pre, _ = self.run_calls(tool_root=str(self.rt))
        self.assertEqual(res["pre_g0"]["tools"], "tree")

    def test_rt_tools_resolve_repo_inputs_in_the_tree(self):
        seen = {}
        orig = PG._sub
        PG._sub = lambda argv, cwd, timeout=None: (seen.setdefault("env", []).append(os.environ.get("OT_REPO_ROOT")), (0, ""))[1]
        os.environ.pop("OT_REPO_ROOT", None)
        try:
            PG.run_static(self.tree, self.plan, None, None, tempfile.mkdtemp(prefix="pgrte-"), tool_root=str(self.rt))
            self.assertEqual(set(seen["env"]), {str(self.tree)})
            self.assertNotIn("OT_REPO_ROOT", os.environ)           # restored
            seen["env"] = []
            PG.run_static(self.tree, self.plan, None, None, tempfile.mkdtemp(prefix="pgrte-"))
            self.assertEqual(set(seen["env"]), {None})              # tree tools: untouched
        finally:
            PG._sub = orig

    def test_static_remote_ships_tool_root(self):
        got = []
        def runner(argv, **k):
            got.append(argv[-1]); return types.SimpleNamespace(stdout="PG_STATIC {}", stderr="", returncode=0)
        PG.static_remote("hostx", "/tmp/w", "/t", "/t/p.json", None, "0" * 64, runner=runner, tool_root="/rt/abc")
        self.assertIn("--tool-root /rt/abc", got[0])

    def test_rt_root_from_file_layout(self):
        r = PG.rt_root()
        self.assertTrue(r is None or Path(r, "tools", "autopilot", "publish_gate.py").is_file())


if __name__ == "__main__":
    unittest.main()


def test_static_step_budget_covers_a_long_g0():
    """QC M5 11-17: check.py G0 on the QC plan runs ~48 min; the static step budget must not fail it on time."""
    import inspect
    import publish_gate as PG
    assert PG.STEP_TIMEOUT_S >= 3 * 3600
    assert inspect.signature(PG._sub).parameters["timeout"].default == PG.STEP_TIMEOUT_S
    seen = {}

    class R:
        stdout, stderr, returncode = "PG_STATIC {}", "", 0

    def runner(argv, **kw):
        seen.update(kw)
        return R()
    PG.static_remote("hostx", "/tmp/w", "/t", "/t/p.json", None, "0" * 64, runner=runner)
    assert seen["timeout"] >= 3 * PG.STEP_TIMEOUT_S


class RowsProof(unittest.TestCase):
    """QC N2B 11-17: candidate.rows_proofs reaches plan_gate_pre as --rows-proof (ROWS-NO-PROOF otherwise) and must lie in the tree"""
    def setUp(self):
        self.td = tempfile.mkdtemp(prefix="pgrp-")
        self.tree = Path(self.td) / "tree"; self.tree.mkdir()
        self.plan = self.tree / "plan.json"; self.plan.write_text("{}")
        (self.tree / "por").mkdir(); (self.tree / "por/rows_proof.json").write_text("{}")

    def static(self, proofs):
        seen = []
        orig = PG._sub
        PG._sub = lambda argv, cwd, timeout=None: (seen.append(argv), (0, ""))[1]
        try:
            res = PG.run_static(self.tree, self.plan, None, None, tempfile.mkdtemp(prefix="pgrpw-"), rows_proofs=proofs)
        finally:
            PG._sub = orig
        pre = [a for a in seen if any(str(x).endswith("plan_gate_pre.py") for x in a)][0]
        return res, pre

    def test_rows_proof_is_forwarded_to_pre_and_contained(self):
        res, pre = self.static(["por/rows_proof.json"])
        i = pre.index("--rows-proof")
        self.assertEqual(pre[i + 1], str(self.tree / "por/rows_proof.json"))
        self.assertEqual(res["contained"]["verdict"], "PASS", res["contained"])

    def test_no_rows_proof_keeps_the_old_pre_call(self):
        _res, pre = self.static(None)
        self.assertNotIn("--rows-proof", pre)

    def test_rows_proof_outside_the_tree_or_missing_fails_contained(self):
        out = Path(self.td) / "lane_proof.json"; out.write_text("{}")
        res, _pre = self.static([str(out), "por/nope.json"])
        self.assertEqual(res["contained"]["verdict"], "FAIL")
        f = " ".join(res["contained"]["findings"])
        self.assertIn("outside the tree", f); self.assertIn("missing", f)

    def test_static_remote_ships_every_proof(self):
        got = {}

        class R:
            stdout, stderr, returncode = "PG_STATIC {}", "", 0

        def runner(argv, **kw):
            got["cmd"] = argv[-1]
            return R()
        PG.static_remote("hostx", "/tmp/w", "/t", "/t/p.json", None, "0" * 64, runner=runner, rows_proofs=["/t/a.json", "/t/b.json"])
        self.assertIn("--rows-proof /t/a.json", got["cmd"]); self.assertIn("--rows-proof /t/b.json", got["cmd"])

    def test_run_gate_takes_rows_proofs_from_the_candidate(self):
        c = mk_coord(self.td)
        tree, plan = mk_tree(tempfile.mkdtemp(prefix="pgrpt-"))
        seen = {}
        orig = PG.static_remote

        def fake(host, work_dir, t, p, ab, ps, **kw):
            seen.update(kw)
            return {k: {"verdict": "FAIL", "why": "stub"} for k in ("schema", "pre_g0", "hashes", "contained")}
        PG.static_remote = fake
        try:
            obj = dict(cand(tree, plan), rows_proofs=["plan_of_record/zz.rows_proof.json"])
            rec = PG.run_gate(c, obj, "/x/old", "E0", dry_fn=dry_must_not_run, TC=TC)
        finally:
            PG.static_remote = orig
        self.assertEqual(seen.get("rows_proofs"), ["plan_of_record/zz.rows_proof.json"])
        self.assertEqual(rec["rows_proofs"], ["plan_of_record/zz.rows_proof.json"])


class RemapBaseAndNativeReceipt(unittest.TestCase):
    """HEAD-S2-RESEAL 11-23: candidate.remap_base reaches PRE only (G0 --band-base keeps the live plan); candidate.native_reset_receipt
    reaches G0 as --native-reset-receipt (s81_head r18g s2: G0 native release PENDING without it, PASS with the rebased receipt)."""
    def setUp(self):
        self.td = tempfile.mkdtemp(prefix="pgrb-")
        self.tree, self.plan = mk_tree(self.td)
        self.band = Path(self.td) / "live.json"; self.band.write_text("{}")
        self.remap = Path(self.td) / "reviewed.json"; self.remap.write_text("{}")

    def calls(self, **kw):
        seen = []
        orig = PG._sub
        PG._sub = lambda argv, cwd, timeout=None: (seen.append(argv), (0, ""))[1]
        try:
            ab = kw.pop("asbuilt", None)
            PG.run_static(self.tree, self.plan, ab, None, tempfile.mkdtemp(prefix="pgrbw-"), **kw)
        finally:
            PG._sub = orig
        pre = [a for a in seen if any(str(x).endswith("plan_gate_pre.py") for x in a)][0]
        g0 = [a for a in seen if any(str(x).endswith("check.py") for x in a)][0]
        return pre, g0

    def test_remap_base_overrides_band_base_for_pre_only(self):
        incumbent = Path(self.td) / "incumbent.json"
        incumbent.write_text("{}")
        pre, g0 = self.calls(band_base=str(self.band), remap_base=str(self.remap), pre_baseline=str(incumbent))
        self.assertEqual(pre[pre.index("--remap-base") + 1], str(self.remap))
        self.assertEqual(pre[pre.index("--baseline-plan") + 1], str(incumbent))
        self.assertEqual(g0[g0.index("--band-base") + 1], str(self.band))

    def test_candidate_comparators_cannot_grandfather_consumer_rows(self):
        pre, _g0 = self.calls(band_base=str(self.band), remap_base=str(self.remap))
        self.assertEqual(pre[pre.index("--remap-base") + 1], str(self.remap))
        self.assertNotIn("--baseline-plan", pre)

    def test_without_remap_base_pre_keeps_band_base(self):
        pre, _g0 = self.calls(band_base=str(self.band))
        self.assertEqual(pre[pre.index("--remap-base") + 1], str(self.band))

    def test_missing_remap_base_file_falls_back_to_band_base(self):
        pre, _g0 = self.calls(band_base=str(self.band), remap_base=str(Path(self.td) / "nope.json"))
        self.assertEqual(pre[pre.index("--remap-base") + 1], str(self.band))

    def test_bind_out_reaches_pre_as_elab_dir(self):
        """P-PUBGATE-BOR 11-26: the candidate's sealed bind (with asbuilt.json) feeds PRE's bound checks, not the tree's frozen bind_of_record"""
        bo = Path(self.td) / "bind"; bo.mkdir(); (bo / "asbuilt.json").write_text("{}")
        ab = Path(self.td) / "ab.json"; ab.write_text("{}")
        pre, g0 = self.calls(remap_base=str(self.remap), bind_out=str(bo), asbuilt=str(ab))
        self.assertEqual(pre[pre.index("--elab-dir") + 1], str(bo))
        self.assertNotIn("--elab-dir", g0)

    def test_no_elab_dir_without_asbuilt_or_bind_asbuilt(self):
        bo = Path(self.td) / "bind2"; bo.mkdir()
        ab = Path(self.td) / "ab.json"; ab.write_text("{}")
        pre, _g0 = self.calls(bind_out=str(bo), asbuilt=str(ab))
        self.assertNotIn("--elab-dir", pre)
        (bo / "asbuilt.json").write_text("{}")
        pre, _g0 = self.calls(bind_out=str(bo))
        self.assertNotIn("--elab-dir", pre)

    def test_native_reset_receipt_reaches_g0(self):
        _pre, g0 = self.calls(native_reset_receipt="/r/native_release_receipt.json")
        self.assertEqual(g0[g0.index("--native-reset-receipt") + 1], "/r/native_release_receipt.json")
        _pre, g0 = self.calls()
        self.assertNotIn("--native-reset-receipt", g0)

    def test_static_remote_ships_both(self):
        got = {}

        class R:
            stdout, stderr, returncode = "PG_STATIC {}", "", 0

        def runner(argv, **kw):
            got["cmd"] = argv[-1]
            return R()
        PG.static_remote("hostx", "/tmp/w", "/t", "/t/p.json", None, "0" * 64, runner=runner, remap_base="/b/rev.json",
                         native_reset_receipt="/r/rc.json", pre_baseline="/b/live.json")
        self.assertIn("--remap-base /b/rev.json", got["cmd"]); self.assertIn("--native-reset-receipt /r/rc.json", got["cmd"])
        self.assertIn("--pre-baseline /b/live.json", got["cmd"])

    def test_run_gate_takes_both_from_the_candidate(self):
        c = mk_coord(self.td)
        seen = {}
        orig = PG.static_remote

        def fake(host, work_dir, t, p, ab, ps, **kw):
            seen.update(kw)
            return {k: {"verdict": "FAIL", "why": "stub"} for k in ("schema", "pre_g0", "hashes", "contained")}
        PG.static_remote = fake
        try:
            obj = dict(cand(self.tree, self.plan), remap_base="/b/rev.json", native_reset_receipt="/r/rc.json",
                       band_base="/b/g0.json", pre_baseline="/candidate.json")
            rec = PG.run_gate(c, obj, "/x/old", "E0", dry_fn=dry_must_not_run, TC=TC)
        finally:
            PG.static_remote = orig
        self.assertEqual((seen.get("remap_base"), seen.get("native_reset_receipt")), ("/b/rev.json", "/r/rc.json"))
        self.assertEqual((rec["remap_base"], rec["native_reset_receipt"]), ("/b/rev.json", "/r/rc.json"))
        self.assertEqual(seen.get("band_base"), "/b/g0.json")
        self.assertEqual(seen.get("pre_baseline"), "/p0")
        self.assertEqual(rec["pre_baseline"], "/p0")

    def test_source_or_event_mismatch_yields_no_pre_baseline(self):
        """P-GEOM-INHERITED-MASK (COORD 11-27): the live plan is the PRE baseline (GEOM-INHERITED downgrade of cl_* overlaps the
        live plan already has) only when the candidate names the live source AND event; any mismatch gives no baseline and no
        topology baseline, so nothing is inherited; a candidate-supplied pre_baseline never counts"""
        orig = PG.static_remote
        try:
            for src, ev in (("/x/other", "E0"), ("/x/old", "E9"), ("/x/other", "E9")):
                c = mk_coord(Path(tempfile.mkdtemp(prefix="pgmm-", dir=str(self.td))))
                seen = {}

                def fake(host, work_dir, t, p, ab, ps, **kw):
                    seen.update(kw)
                    return {k: {"verdict": "FAIL", "why": "stub"} for k in ("schema", "pre_g0", "hashes", "contained")}
                PG.static_remote = fake
                obj = dict(cand(self.tree, self.plan), pre_baseline="/candidate.json")
                rec = PG.run_gate(c, obj, src, ev, dry_fn=dry_must_not_run, TC=TC)
                self.assertIsNone(seen.get("pre_baseline"), (src, ev, rec.get("error")))
                self.assertIsNone(rec.get("pre_baseline"), (src, ev))
                self.assertIsNone(seen.get("topology_base"), (src, ev))
        finally:
            PG.static_remote = orig


class ForeignTree(unittest.TestCase):
    """FOREIGN-TREE (QC N1B 11-17, KV D22 11-18): kit_rtl.bind_out, asbuilt base / land_r8 or a named path outside the tree
    being published is an ADVISORY finding of the gate: reported, never part of the verdict (r693/r704)"""
    def setUp(self):
        self.td = Path(tempfile.mkdtemp(prefix="pgft-"))
        self.tree = self.td / "src_x_d2"; self.old = self.td / "src_x"
        for t in (self.tree, self.old):
            (t / "rtl").mkdir(parents=True)
            (t / ".src-manifest.sha256").write_text("ab" * 32 + "\n")
        self.bind = self.td / "bind_out"; self.bind.mkdir()
        self.mirror = self.td / "lane" / "mirror"; (self.mirror / "por").mkdir(parents=True)   # another lane's scratch mirror: no manifest

    def test_stale_tree_name_in_bind_f_is_a_finding(self):
        (self.bind / "bind.f").write_text(f"{self.tree}/rtl/a.sv\n{self.old}/rtl/b.sv\n/opt/pdk/asap7/lib.v\n{self.bind}/x.sv\n")
        f = PG.check_foreign_trees(self.tree, [str(self.bind / "bind.f")])
        self.assertEqual(len(f), 1, f)
        self.assertIn(str(self.old / "rtl/b.sv"), f[0])

    def test_missing_sibling_tree_name_is_a_finding(self):
        (self.bind / "bind.f").write_text(f"{self.td}/src_x_gone/rtl/c.sv\n{self.bind}/y.sv\n")
        f = PG.check_foreign_trees(self.tree, [str(self.bind / "bind.f")])
        self.assertEqual(len(f), 1, f)
        self.assertIn("missing", f[0])

    def test_own_tree_and_non_tree_paths_pass(self):
        plan = self.tree / "plan.json"
        plan.write_text(json.dumps({"a": f"{self.tree}/rtl/a.sv", "b": "/srv/lane/side.json", "c": "rel/x.json"}))
        ab = self.tree / "asbuilt.json"
        ab.write_text(json.dumps({"base": str(self.tree), "land_r8": f"{self.tree}/por/r8.json", "clock_landing_table": "por/t.json"}))
        self.assertEqual(PG.check_foreign_trees(self.tree, [str(plan), None, str(self.td / "missing.f"), str(ab)], [str(ab), None],
                                                str(self.tree / "bind")), [])

    def test_asbuilt_base_and_land_r8_in_a_scratch_mirror_are_findings(self):
        """KV D22: the as-built manifest's base and land_r8 pointed at the composer's mirror (not a published tree)"""
        ab = self.tree / "asbuilt.json"
        ab.write_text(json.dumps({"base": str(self.mirror), "land_r8": f"{self.mirror}/por/r8.json"}))
        f = PG.check_foreign_trees(self.tree, [str(ab)], [str(ab)])
        self.assertEqual(len(f), 2, f)                       # each path once: the text scan does not repeat a named field
        self.assertTrue(any(" base = " in x for x in f) and any(" land_r8 = " in x for x in f), f)

    def test_bind_out_outside_the_tree_is_a_finding(self):
        f = PG.check_foreign_trees(self.tree, [], [], str(self.bind))
        self.assertEqual(len(f), 1, f)
        self.assertIn("kit_rtl.bind_out", f[0])

    def _static(self, **kw):
        plan = self.tree / "plan.json"; plan.write_text("{}")
        orig = PG._sub
        PG._sub = lambda argv, cwd, timeout=None: (0, "")
        try:
            return PG.run_static(self.tree, plan, None, None, tempfile.mkdtemp(prefix="pgftw-"), **kw)
        finally:
            PG._sub = orig

    def test_run_static_reports_it_as_advisory_and_contained_stays_pass(self):
        (self.bind / "bind.f").write_text(f"{self.old}/rtl/b.sv\n")
        res = self._static(scan=[str(self.bind / "bind.f")], bind_out=str(self.bind))
        self.assertEqual(res["contained"]["verdict"], "PASS", res["contained"])
        self.assertEqual(res["foreign_tree"]["verdict"], "ADVISORY")
        self.assertEqual(res["foreign_tree"]["n"], 2)
        self.assertTrue(all(x.startswith("FOREIGN-TREE") for x in res["foreign_tree"]["findings"]))
        self.assertEqual(self._static()["foreign_tree"]["verdict"], "PASS")
        self.assertNotIn("foreign_tree", PG.CHECKS)

    def test_static_remote_ships_the_scan_inputs(self):
        got = {}

        class R:
            stdout, stderr, returncode = "PG_STATIC {}", "", 0

        def runner(argv, **kw):
            got["cmd"] = argv[-1]
            return R()
        PG.static_remote("hostx", "/tmp/w", "/t", "/t/p.json", None, "0" * 64, runner=runner, scan=["/b/bind.f"], scan_asbuilt=["/b/inj.json"],
                         bind_out="/b")
        for want in ("--scan /b/bind.f", "--scan-asbuilt /b/inj.json", "--bind-out /b"):
            self.assertIn(want, got["cmd"])

    def test_run_gate_passes_with_a_foreign_tree_finding_and_lists_it_as_advisory(self):
        c = mk_coord(str(self.td))
        tree, plan = mk_tree(tempfile.mkdtemp(prefix="pgftt-"))
        seen = {}
        orig = PG.static_remote

        def fake(host, work_dir, t, p, ab, ps, **kw):
            seen.update(kw)
            st = {k: {"verdict": "PASS"} for k in ("schema", "pre_g0", "hashes", "contained")}
            st["foreign_tree"] = {"verdict": "ADVISORY", "advisory": True, "n": 1, "findings": ["FOREIGN-TREE kit_rtl.bind_out /b/out is outside"]}
            return st
        PG.static_remote = fake
        try:
            obj = dict(cand(tree, plan), sidecar="/s/side.json", config={"kit_rtl": {"bind_out": "/b/out", "asbuilt": "/a/ab.json"}})
            rec = PG.run_gate(c, obj, "/x/old", "E0", dry_fn=dry_pass, TC=TC)
        finally:
            PG.static_remote = orig
        self.assertEqual(seen.get("bind_out"), "/b/out")
        self.assertEqual(seen.get("scan"), ["/s/side.json", "/a/ab.json", "/b/out/bind.f", "/b/out/asbuilt_manifest_injected.json"])
        self.assertEqual(seen.get("scan_asbuilt"), ["/a/ab.json", "/b/out/asbuilt_manifest_injected.json"])
        self.assertEqual(rec["verdict"], "PASS", rec["checks"])            # advisory: the finding does not block
        self.assertEqual(rec["advisory"], ["foreign_tree"])
        self.assertEqual(PG.require_pass(c, rec["die"], rec["tree"], rec["manifest_hash"], rec["plan_sha256"]), "")



def test_check_bound_params_flags_a_parameter_the_tree_rtl_lacks(tmp_path):
    """BOUND-PARAM-1: advisory finding when a bound part passes a parameter no tree definition declares."""
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "ring.sv").write_text("module ring #(parameter W = 1) (input wire clk); endmodule\n")
    bo = tmp_path / "bind_out" / "rtl"
    bo.mkdir(parents=True)
    (bo / "t_part.sv").write_text("module t_part(input wire clk); ring #(.W(2), .LITE(1)) u_r (.clk(clk)); endmodule\n")
    f = PG.check_bound_params(tmp_path, tmp_path / "bind_out")
    assert len(f) == 1 and "ring.LITE" in f[0]
    assert PG.check_bound_params(tmp_path, None) == []


def _admit_static_host(source, work, _threads, _wait, *args):
    """Execute the shipped checker as an inline Python program within the test."""
    Path(work).mkdir(parents=True, exist_ok=True)
    return subprocess.run([sys.executable, "-I", "-c", source, "static", *args]).returncode


def test_inline_static_reads_bound_param_checker_from_candidate(tmp_path, monkeypatch):
    """The shipped python -I -c program has no __file__ on its execution host."""
    # static_remote ships this function as its launcher; fleet admission is covered separately.
    monkeypatch.setattr(PG, "_admit_static_host", _admit_static_host)
    tree, plan = mk_publishable_tree(tmp_path)
    (tree / "rtl").mkdir()
    (tree / "rtl" / "ring.sv").write_text("module ring #(parameter W=1) (input clk); endmodule\n")
    bind_out = tmp_path / "bind_out"
    rtl = bind_out / "rtl"
    rtl.mkdir(parents=True)
    (rtl / "part.sv").write_text("module part(input clk); ring #(.W(1), .LITE(1)) u_r(.clk(clk)); endmodule\n")
    results = PG.static_remote("localhost", str(tmp_path / "gate"), str(tree), str(plan), None,
                               sha(plan.read_bytes()), bind_out=bind_out, remap_base=str(PLAN))
    assert results["schema"]["verdict"] == results["pre_g0"]["verdict"] == "PASS"
    assert results["bound_params"]["verdict"] == "ADVISORY"
    assert results["bound_params"]["n"] == 1
    assert "ring.LITE" in results["bound_params"]["findings"][0]



def test_fail_tail_keeps_fail_lines_of_a_long_run():
    """P-FALSE-GREEN 11-28: a long PRE pushed its FAIL line out of the 900-char tail (test_good_tree_passes_and_applies read
    'pre_rc 1' with no reason); the tail now leads with every FAIL / ERROR line"""
    text = "FAIL STRAP-REACH-UNCHECKED not checked: ModuleNotFoundError: No module named 'head_count_strap_reach'\n" + "WARN x\n" * 500
    out = PG.fail_tail(text)
    assert out.startswith("FAIL STRAP-REACH-UNCHECKED") and "No module named 'head_count_strap_reach'" in out
    assert out.endswith("WARN x\n")
    short = "WARN a\nFAIL B\n"
    assert PG.fail_tail(short) == short                     # nothing hidden: unchanged
    assert PG.fail_tail("") == ""
