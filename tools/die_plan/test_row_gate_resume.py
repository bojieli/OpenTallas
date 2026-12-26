"""GATE-RESUME: the whole gate() with the heavy steps replaced by small stand-ins that write what the real ones write (plan, sidecar and
R8 table in the die tree; bind outputs in OUT) and check that the earlier steps' files are there."""
import json
import os
import runpy
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import row_gate as RG  # noqa: E402
import row_gate_cow as COW  # noqa: E402
import row_gate_resume as RZ  # noqa: E402
import tap_reach_fix  # noqa: E402

REPO = HERE.parents[1]
STEPS = ["apply", "normalize", "g0", "pre", "elab", "bind"]
ROW = ("import json, os, sys\n"
       "r = json.load(open(sys.argv[1]))\n"
       "open(os.environ['CALLS'], 'a').write('apply\\n')\n"
       "if os.path.exists(os.environ['FAIL'] + '.apply'): raise SystemExit('deliberate apply failure')\n"
       "r['v'] = r['v'] + %d\n"
       "json.dump(r, open(sys.argv[2], 'w'))\n"
       "open(sys.argv[3], 'w').write('{}')\n")


def install(env, patch):
    """the stand-ins; `env` carries the call log, the fail switches and the fake rt; `patch(obj, name, value)` sets them"""
    calls, fail = Path(env["CALLS"]), env["FAIL"]

    def failing(step):
        return os.path.exists(f"{fail}.{step}")

    def called(step):
        with open(calls, "a") as f:
            f.write(step + "\n")

    def replace(path, text):                                     # as the tools do: the sealed files are read-only
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(text)
        os.replace(tmp, path)

    def normalize(braw0, raw, L, base, plan, skip):
        called("normalize")
        tree = Path(base).parents[1]
        replace(tree / "physical/side.json", json.dumps(dict(side_for=raw["v"])))
        raw["normalized"] = raw["v"] * 10
        if failing("normalize"):
            raise ValueError("deliberate normalize failure")
        if failing("normfail"):                                   # a step reports a type it could not legalise (no crash)
            return dict(steps=dict(landremap={"a": {"failed": "landing_remap boom"}}), changed={}, seconds={})
        return dict(steps={}, changed={}, seconds={})

    def g0(L, tree, plan, base, out, **kw):
        called("g0")
        p = json.loads(Path(plan).read_text())
        assert p["normalized"] == p["v"] * 10 and json.loads((Path(tree) / "physical/side.json").read_text())["side_for"] == p["v"]
        if failing("g0"):
            return dict(verdict="FAIL", errors=1, findings=["deliberate"])
        return dict(verdict="PASS", errors=0, findings=[])

    def tables(plan, tree, asbuilt, groups, **kw):
        assert Path(groups).is_file()
        replace(Path(tree) / "physical/r8.table", "r8 " + Path(groups).read_text())
        return dict(rc=0, r8="ok", fixed={})

    def run_logged(cmd, cwd, e, log):
        Path(log).write_text("log\n")
        c = " ".join(map(str, cmd))
        out = Path(log).parents[1]
        tree, B = out / "tree", out / "bind"
        if "plan_gate_pre.py" in c:
            if "--elab-dir" in c:
                called("gendry")
                return (0, 0.1)
            kind = "pre" if "--tier block" in c else "adv"
            if kind == "pre":
                called("pre")
                (out / "pre.json").write_text(json.dumps(dict(findings=[])))
                return (1 if failing("pre") else 0, 0.1)
            (out / "pre_advisory.json").write_text("{}")
            return (0, 0.1)
        plan = json.loads((tree / "physical/plan_row_t.json").read_text())
        if "bind.py elab" in c:
            called("elab")
            B.mkdir(exist_ok=True)
            assert json.loads((tree / "physical/side.json").read_text())["side_for"] == plan["v"]
            (B / "elab.f").write_text(str(plan["v"]))
            return (1 if failing("elab") else 0, 0.1)
        if "bind.py r8-prepass" in c:
            (B / "bus_groups.json").write_text(str(plan["v"]))
            return (0, 0.1)
        if "bind.py bind" in c:
            called("bind")
            assert (B / "elab.f").read_text() == str(plan["v"]) and (tree / "physical/r8.table").read_text() == f"r8 {plan['v']}"
            assert not (tree / "physical/half.written").exists(), "a failed step's partial output survived"
            assert not (B / "bind_report.json").exists(), "a stale bind report survived"
            if failing("crash"):                                    # dies after the report: rc != 0, report says clean
                (B / "bind_report.json").write_text(json.dumps(dict(errors=[])))
                (tree / "physical/half.written").write_text("x")
                return (137, 0.1)
            bad = failing("bind")
            if bad:
                (tree / "physical/half.written").write_text("x")
            (B / "bind_report.json").write_text(json.dumps(dict(errors=["EMIT deliberate"] if bad else [])))
            return (1 if bad else 0, 0.1)
        assert "lane_asbuilt_latency" in c
        (out / "latency.json").write_text(json.dumps(dict(summary=dict(failed=0, verdict="PASS", scope="probe", unobserved=0))))
        return (0, 0.1)

    patch(RG.RN, "normalize_plan", normalize)
    patch(RG.RN, "normalize_tables", tables)
    patch(RG, "g0_stage", g0)
    patch(RG, "widen_stage", lambda *a, **k: ({"seconds": 0.0}, None))
    patch(RG, "run_logged", run_logged)
    patch(RG, "base_launch", lambda *a, **k: None)
    patch(RG, "ot_delete", lambda p, log: RZ.remove_own(p) if os.path.lexists(p) else 0)
    patch(RG, "HERE", Path(env["RT"]) / "tools/die_plan")
    patch(tap_reach_fix, "derive", lambda *a, **k: ([], {}))
    patch(tap_reach_fix, "enabled", lambda *a, **k: False)


class World:
    def __init__(self, tmp_path, monkeypatch, sealed=False):
        self.t, self.mp = tmp_path, monkeypatch
        rt = tmp_path / "rt"
        (rt / "tools/die_plan").mkdir(parents=True)
        (rt / "tools/autopilot").mkdir()
        (rt / "tools/fleet").mkdir()
        (rt / "tools/die_plan/bind.py").write_text("# v1\n")
        shutil.copy(REPO / "tools/autopilot/rt_launch_tree.sh", rt / "tools/autopilot/rt_launch_tree.sh")
        if sealed:
            shutil.copy(REPO / "tools/fleet/ot-tree-fork", rt / "tools/fleet/ot-tree-fork")
            for f in (REPO / "tools/fleet").glob("*.py"):
                shutil.copy(f, rt / "tools/fleet" / f.name)
        else:
            (rt / "tools/fleet/ot-tree-fork").write_text("import shutil, sys\nshutil.copytree(sys.argv[1], sys.argv[2], symlinks=True)\n"
                                                         "open(sys.argv[2] + '/.forked', 'w')\n")
        src = tmp_path / "src"
        (src / "physical").mkdir(parents=True)
        (src / "physical/base.json").write_text(json.dumps(dict(v=1, partitions=[{"type": "a"}], partition_types={"a": {}})))
        (src / "physical/asbuilt.json").write_text("{}")
        (src / "physical/side.json").write_text("{}")
        rows = tmp_path / "rows"
        rows.mkdir()
        (rows / "row.py").write_text(ROW % 1)
        self.rt, self.src, self.row, self.out = rt, src, rows / "row.py", tmp_path / "gate"
        self.env = dict(CALLS=str(tmp_path / "calls"), FAIL=str(tmp_path / "fail"), RT=str(rt))
        kw = tmp_path / "kw.json"
        kw.write_text("{}")
        for k, v in dict(self.env, OT_ROW_GATE_KW_JSON=str(kw), OT_ROW_GATE_LIGHT="0", OT_ROW_GATE_PREFLIGHT="0").items():
            monkeypatch.setenv(k, v)

    def argv(self, *extra):
        return ["gate", "--local", "--die", "x", "--src", str(self.src), "--base", "physical/base.json", "--asbuilt", "physical/asbuilt.json",
                "--row", f"script:{self.row}", "--out", str(self.out), "--rt", str(self.rt), "--lane", "t", "--types", "a",
                "--skip-normalize", "resetchain", *extra]

    def fail(self, step, on=True):
        p = Path(f"{self.env['FAIL']}.{step}")
        p.write_text("") if on else p.unlink()

    def run(self, *extra):
        """-> (rc, steps that ran, ROW-READY)"""
        Path(self.env["CALLS"]).write_text("")
        rc = RG.main(self.argv(*extra))
        ran = [x for x in Path(self.env["CALLS"]).read_text().split() if x != "gendry"]
        return rc, sorted(set(ran), key=STEPS.index), json.loads((self.out / "ROW-READY.json").read_text())

    def plan_v(self):
        return json.loads((self.out / "plan.json").read_text())["v"]


@pytest.fixture
def w(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch)
    install(world.env, monkeypatch.setattr)
    return world


def test_clean_gate_is_ready_and_leaves_no_checkpoint(w):
    rc, ran, rec = w.run()
    assert (rc, ran, rec["verdict"]) == (0, STEPS, "READY"), rec["why"]
    assert not (w.out / "ckpt").exists() and not (w.out / "tree").exists()


# step that fails -> steps that run when the same command is run again.  pre runs beside elab / bind: its failure keeps them.
AFTER = dict(apply=STEPS, normalize=STEPS[1:], g0=STEPS[2:], pre=["pre"], elab=["elab", "bind"], bind=["bind"])


@pytest.mark.parametrize("step", STEPS)
def test_same_command_resumes_at_the_failed_step(w, step):
    w.fail(step)
    rc, _ran, rec = w.run()
    assert rc == 1 and rec["verdict"] == "NOT-READY"
    rc, ran, rec = w.run()                                    # still failing: stays NOT-READY, earlier steps not run again
    assert rc == 1 and rec["verdict"] == "NOT-READY" and ran == [step]
    w.fail(step, False)
    rc, ran, rec = w.run()
    assert (rc, rec["verdict"], ran) == (0, "READY", AFTER[step]), rec["why"]
    assert w.plan_v() == 2
    assert set(rec["resume"]["restored"]) == set(STEPS) - set(AFTER[step])


def test_changed_row_runs_everything_again(w):
    w.fail("bind")
    assert w.run()[0] == 1
    w.row.write_text(ROW % 5)
    w.fail("bind", False)
    rc, ran, rec = w.run()
    assert (rc, ran) == (0, STEPS) and w.plan_v() == 6 and rec["resume"]["restored"] == []
    assert "row0.path" in rec["resume"]["rerun"]["apply"]


@pytest.mark.parametrize("what", ["base", "asbuilt", "other_source_file", "tool", "env", "sibling_import"])
def test_changed_input_runs_everything_again(w, what):
    w.fail("bind")
    assert w.run()[0] == 1
    extra = []
    if what == "base":
        (w.src / "physical/base.json").write_text(json.dumps(dict(v=100, partitions=[{"type": "a"}], partition_types={"a": {}})))
    elif what == "asbuilt":
        (w.src / "physical/asbuilt.json").write_text('{"x": 1}')
    elif what == "other_source_file":
        (w.src / "physical/side.json").write_text('{"changed": 1}')
    elif what == "tool":
        (w.rt / "tools/die_plan/bind.py").write_text("# v2\n")
    elif what == "env":
        extra = ["--env", "KV_W=2"]
    else:
        (w.row.parent / "helper.py").write_text("X = 2\n")
    w.fail("bind", False)
    rc, ran, rec = w.run(*extra)
    assert (rc, ran, rec["resume"]["restored"]) == (0, STEPS, []), rec["why"]
    assert w.plan_v() == (101 if what == "base" else 2)


def test_changed_late_input_keeps_the_earlier_steps(w):
    w.fail("bind")
    assert w.run()[0] == 1
    ctree = w.t / "ctree.v"
    ctree.write_text("v1")
    rc, ran, _ = w.run("--die-ctree", str(ctree))
    assert rc == 1 and ran == ["g0", "pre", "elab", "bind"]
    w.fail("bind", False)
    rc, ran, _ = w.run("--die-ctree", str(ctree), "--latency-last")        # a bind option
    assert (rc, ran) == (0, ["bind"])


def test_memory_options_are_not_inputs(w):
    w.fail("bind")
    assert w.run("--bind-mem", "48")[0] == 1
    w.fail("bind", False)
    assert w.run("--bind-mem", "144", "--mem", "200")[:2] == (0, ["bind"])


@pytest.mark.parametrize("damage", ["record", "stored_file", "missing_file", "edited_record"])
def test_damaged_checkpoint_is_not_used(w, damage):
    w.fail("bind")
    assert w.run()[0] == 1
    d = w.out / "ckpt/normalize"
    rec = d / "CKPT.json"
    stored = d / "tree/physical/plan_row_t.json"
    if damage == "record":
        rec.write_text(rec.read_text()[:40])
    elif damage == "stored_file":
        stored.write_text(stored.read_text()[:10])
    elif damage == "missing_file":
        stored.unlink()
    else:
        j = json.loads(rec.read_text())
        j["state"]["tap_types"] = ["forged"]
        rec.write_text(json.dumps(j))
    w.fail("bind", False)
    rc, ran, out = w.run()
    assert (rc, ran) == (0, STEPS[1:]) and out["resume"]["restored"] == ["apply"], out["resume"]


def test_a_crashed_step_with_a_clean_looking_report_never_passes(w):
    w.fail("crash")
    assert w.run()[2]["verdict"] == "NOT-READY"
    assert not (w.out / "ckpt/bind").exists()
    rc, ran, rec = w.run()
    assert rc == 1 and rec["verdict"] == "NOT-READY" and ran == ["bind"]
    w.fail("crash", False)
    assert w.run()[:2] == (0, ["bind"])


def test_fork_deleted_after_a_failure_still_resumes(w, monkeypatch):
    monkeypatch.setenv("OT_ROW_GATE_KEEP_FAILED", "0")
    w.fail("bind")
    assert w.run()[0] == 1 and not (w.out / "tree").exists()
    w.fail("bind", False)
    assert w.run()[:2] == (0, ["bind"])


def test_rerun_from_and_off_switch(w, monkeypatch):
    w.fail("bind")
    assert w.run()[0] == 1
    assert w.run("--rerun-from", "g0")[1] == ["g0", "pre", "elab", "bind"]
    monkeypatch.setenv("OT_ROW_GATE_RESUME", "0")
    w.fail("bind", False)
    assert w.run()[:2] == (0, STEPS)


def test_one_gate_per_out_dir(w, monkeypatch):
    w.out.mkdir()
    with RZ.gate_lock(w.out) as held:
        assert held
        monkeypatch.delenv(RZ.LOCKED_ENV)                       # another process does not inherit the holder's marker
        assert RG.main(w.argv()) == 2
    assert not (w.out / "ROW-READY.json").exists()


def test_old_ready_is_gone_while_a_rerun_runs(w):
    assert w.run()[0] == 0
    w.fail("apply")
    assert w.run()[2]["verdict"] == "NOT-READY"
    assert json.loads((w.out / "prev/ROW-READY.json").read_text())["verdict"] == "READY"


def test_named_directory_files_made_by_the_step_are_not_a_change():
    before, after = {"d": {"a": "1"}}, {"d": {"a": "1", "receipt": "2"}}
    assert RZ.changed_inputs(before, {"d": {"a": "1", "receipt": "2"}}, after) == []
    assert RZ.changed_inputs(before, {"d": {"a": "1", "receipt": "3"}}, after) == ["d"]
    assert RZ.changed_inputs(before, {"d": {"a": "9", "receipt": "2"}}, after) == ["d"]
    assert RZ.changed_inputs(before, {"d": {}}, after) == ["d"]


# ------------------------------------------------------------------ the --cow form, in a real overlay
DRIVER = """import json, os, site, sys
sys.path.append(site.getusersitepackages())
sys.path.insert(0, sys.argv[1])
import row_gate as RG
import test_row_gate_resume as T
T.install(os.environ, setattr)
sys.exit(RG.main(json.loads(sys.argv[2])))
"""


def usable_bwrap():
    import subprocess
    return bool(shutil.which("bwrap")) and subprocess.run(["bwrap", "--unshare-user", "--ro-bind", "/", "/", "true"],
                                                          capture_output=True).returncode == 0


@pytest.mark.skipif(not usable_bwrap(), reason="no usable bwrap")
@pytest.mark.parametrize("step", ["normalize", "bind"])
def test_cow_gate_resumes_in_a_new_overlay(tmp_path, monkeypatch, step):
    if tmp_path.is_relative_to("/tmp"):
        pytest.skip("test requires pytest --basetemp on scratch, outside inner /tmp")
    w = World(tmp_path, monkeypatch, sealed=True)
    fleet = runpy.run_path(str(REPO / "tools/fleet/ot-tree-fork"))
    m = {"main_sha": "test", "scope": {}, "overlay": {},
         "files": {str(p.relative_to(w.src)): fleet["file_hash"](p) for p in w.src.rglob("*") if p.is_file()}}
    digest = fleet["manifest_core_hash"](m)
    (w.src / ".src-manifest.json").write_text(json.dumps(dict(m, manifest_hash=digest)))
    (w.src / ".src-manifest.sha256").write_text(digest)
    fleet["make_ro_tree"](str(w.src))
    w.out.mkdir()
    w.env["CALLS"] = str(w.out / "calls.out")                  # inside the overlay only OUT is writable
    monkeypatch.setenv("CALLS", w.env["CALLS"])
    driver = tmp_path / "driver.py"
    driver.write_text(DRIVER)
    monkeypatch.setenv("OT_BIND_YOSYS", "/bin/true")
    monkeypatch.setenv("OT_ROW_GATE_PREFLIGHT", "0")

    def run():
        Path(w.env["CALLS"]).write_text("")
        rc = COW.run([str(driver), str(HERE), json.dumps(w.argv("--cow"))], w.src, w.out)
        ran = [x for x in Path(w.env["CALLS"]).read_text().split() if x != "gendry"]
        return rc, sorted(set(ran), key=STEPS.index), json.loads((w.out / "ROW-READY.json").read_text())
    try:
        w.fail(step)
        rc, ran, rec = run()
        assert rc == 1 and rec["verdict"] == "NOT-READY", rec["why"]
        w.fail(step, False)
        rc, ran, rec = run()
        assert (rc, rec["verdict"], ran) == (0, "READY", AFTER[step]), rec["why"]
        assert w.plan_v() == 2 and json.loads((w.src / "physical/base.json").read_text())["v"] == 1
        assert not (w.out / "ckpt").exists()
        with pytest.raises(ValueError, match="new attempt directory"):            # a finished gate dir is not reused, as before
            run()
    finally:
        w.src.chmod(0o755)
        for p in w.src.rglob("*"):
            p.chmod(0o755 if p.is_dir() else 0o644)


def test_autoclean_guard_paths_do_not_change_gate_inputs(tmp_path):
    coord = tmp_path / "coord"
    coord.mkdir()
    coord_note = coord / "log.md"
    coord_note.write_text("first status")
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    env = {"OT_GUARD_EXTRA_COORDS": str(coord), "OT_TAPLOAD_MANIFEST": str(plan)}
    before = RG.RZ.env_inputs({}, [], set(), env, tmp_path / "gate")

    coord_note.write_text("a newer status")
    assert RG.RZ.env_inputs({}, [], set(), env, tmp_path / "gate") == before
    plan.write_text('{"changed": true}')
    assert RG.RZ.env_inputs({}, [], set(), env, tmp_path / "gate") != before


def test_a_type_normalize_could_not_legalise_stops_the_gate_before_g0(w):
    """S81-DSDV-DEAD 12-22: landremap failed after 37 s and G0 ran on for 97 minutes on a plan that could never be READY"""
    w.fail("normfail")
    rc, ran, rec = w.run()
    assert rc == 1 and rec["verdict"] == "NOT-READY"
    assert ran == ["apply", "normalize"], ran                  # g0 / pre / elab / bind never started
    assert any("normalize could not legalise" in x for x in rec["why"])
    assert rec["normalize"]["failed"] == {"landremap": ["a"]}
    w.fail("normfail", False)
    rc, ran, rec = w.run()                                     # the fork is kept: the rerun resumes at normalize and then goes on
    assert (rc, rec["verdict"]) == (0, "READY") and ran[0] == "normalize" and "g0" in ran


def test_a_fork_carries_the_run_id_of_its_gate_folder_and_ot_delete_is_told(tmp_path, monkeypatch):
    """OWN-FORK 12-25: the id is in GATE-FORK.json for the life of the fork; a fork of an earlier runtime has none and gets no release"""
    said = []
    monkeypatch.setattr(RG.subprocess, "run", lambda argv, **k: said.append(argv[1:]) or type("P", (), dict(returncode=0))())
    t = tmp_path / "tree"
    t.mkdir()
    (t / ".fork.json").write_text("{}")
    RG.ot_delete(t, tmp_path / "log")
    RG.fork_state_write(tmp_path, "k", "d", "fork", run="a" * 32)
    RG.fork_state_write(tmp_path, "k", "d", "fork", failed_step="bind")
    RG.ot_delete(t, tmp_path / "log")
    (t / ".fork.json").unlink()
    RG.ot_delete(t, tmp_path / "log")
    assert RG.fork_run(tmp_path) == "a" * 32
    assert said == [[str(t)], ["--own-fork", str(t), "a" * 32, str(t)], [str(t)]]


def test_a_finished_gate_deletes_its_fork_through_the_real_ot_delete(tmp_path, monkeypatch):
    """the whole way: ot-tree-fork writes the id, the gate names it, ot-delete compares; a second fork made by hand from the same source stays"""
    real = RG.ot_delete                                                       # World() replaces it with a stand-in
    w = World(tmp_path, monkeypatch, sealed=True)
    install(w.env, monkeypatch.setattr)
    monkeypatch.setenv("OT_TREE_FORK_GUARD_GB", "0")
    monkeypatch.setenv("OT_TREE_FORK_GUARD_PCT", "0")
    monkeypatch.setenv("OT_TREE_FORK_FLOOR_GB", "0")                           # a few files: the fork must not ask for 50 GB free where the tests run (/dev/shm)
    tool = tmp_path / "ot-delete"
    tool.write_text("#!%s -I\nimport importlib.machinery as M, importlib.util as U, sys\nl = M.SourceFileLoader('od', %r)\nm = U.module_from_spec(U.spec_from_loader('od', l)); l.exec_module(m)\n"
                    "class G:\n    refuse = lambda s, t, p=None, sealed_ok=False: None if sealed_ok else 'sealed source tree'\n    live_usage_refusal = lambda s, *a, **k: None\n"
                    "sys.exit(m.main(sys.argv[1:], guard=G()))\n" % (sys.executable, str(REPO / "tools/fleet/ot-delete")))
    tool.chmod(0o755)
    monkeypatch.setattr(RG, "OT_DELETE", [str(tool)])
    monkeypatch.setattr(RG, "ot_delete", real)
    for k in ("OT_MARKER_REFUSAL_LOG", "OT_MARKER_RELEASE_LOG"):
        monkeypatch.setenv(k, str(tmp_path / k))
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "mf"))
    rc, _ran, r = w.run()
    log = (w.out / "logs/gate.log").read_text()
    assert rc == 0 and r["tree_deleted"] and not (w.out / "tree").exists() and not (w.out / "launch").exists() and log.count("\nDELETED ") + log.startswith("DELETED ") == 2, log[-1500:]
    other = tmp_path / "mine"
    import subprocess
    subprocess.run([sys.executable, "-I", str(w.rt / "tools/fleet/ot-tree-fork"), str(w.src), str(other)], check=True, capture_output=True)
    RG.ot_delete(other, w.out / "logs/gate.log")
    assert other.is_dir()
