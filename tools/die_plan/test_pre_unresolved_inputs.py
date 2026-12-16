"""PRE-UNRESOLVED-FAIL-1216 (KV-HUBC 12-16): plan_gate_pre printed PASS for a plan placed outside its source tree while its sidecar, RTL
roots, bind models and netlist were never checked (WARN INPUT-NO-ASBUILT, WARN START-SETTLE not run, LIST TAPREBIND no base).  A check
whose inputs cannot be resolved FAILs; only an explicit --skip (ASBUILT / STARTSETTLE / TAPREBIND) runs without them."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan_gate_pre as G  # noqa: E402
from test_plan_gate_pre import mk_tree, plan as mk_plan  # noqa: E402

WAIVE = ("ASBUILT", "STARTSETTLE", "TAPREBIND")


def _outside(tmp_path):
    """a tree, and a plan placed OUTSIDE it (no as-built section, no bind_of_record, nothing plan-relative next to it)"""
    tree = mk_tree(tmp_path / "t")
    out = tmp_path / "elsewhere" / "work"
    out.mkdir(parents=True)
    p = Path(mk_plan(tmp_path))
    q = out / "plan.json"
    q.write_text(p.read_text())
    return tree, q


def _fail_kinds(lines):
    return sorted({x.split()[1] for x in lines if x.startswith("FAIL ")})


def test_plan_outside_its_tree_fails(tmp_path):
    tree, p = _outside(tmp_path)
    fs = G.check(tree, str(p))
    kinds = _fail_kinds(fs)
    assert "INPUT-NO-ASBUILT" in kinds and "TAPREBIND-UNCHECKED" in kinds, kinds
    line = next(x for x in fs if x.startswith("FAIL INPUT-NO-ASBUILT"))
    assert "outside its source tree" in line and "--skip ASBUILT" in line


def test_plan_outside_its_tree_cli_exits_nonzero_and_skip_waives(tmp_path):
    tree, p = _outside(tmp_path)
    me = HERE / "plan_gate_pre.py"
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(p)], capture_output=True, text=True)
    assert r.returncode != 0 and "PLAN-GATE-PRE FAIL" in r.stdout and "INPUT-NO-ASBUILT" in r.stdout, r.stdout[-2000:]
    args = [a for c in WAIVE for a in ("--skip", c)]
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(p)] + args, capture_output=True, text=True)
    assert r.returncode == 0 and "PLAN-GATE-PRE PASS" in r.stdout, r.stdout[-2000:]
    assert "WARN INPUT-NO-ASBUILT" in r.stdout                                    # waived, still said


def test_as_built_found_next_to_the_plan_is_used(tmp_path):
    """resolve_asbuilt's plan-dir search counts: a plan in its tree with plan_of_record/native_bind/asbuilt_run*.json has an as-built"""
    tree, p = _outside(tmp_path)
    nb = p.parent / "plan_of_record" / "native_bind"
    nb.mkdir(parents=True)
    (nb / "asbuilt_run1.json").write_text(json.dumps({"base": str(tree)}))
    assert "INPUT-NO-ASBUILT" not in _fail_kinds(G.check_inputs(tree, str(p)))


def test_start_settle_without_a_sidecar_fails_unless_skipped(tmp_path):
    tree, p = _outside(tmp_path)
    raw = json.loads(p.read_text())
    raw.setdefault("reset", {})["release"] = "wavefront"
    p.write_text(json.dumps(raw))
    f = G.check_startsettle(tree, str(p))
    assert len(f) == 1 and f[0].startswith("FAIL START-SETTLE-UNCHECKED no landing sidecar") and "--skip STARTSETTLE" in f[0]
    raw["reset"]["release"] = "flat"
    p.write_text(json.dumps(raw))
    assert G.check_startsettle(tree, str(p))[0].startswith("PASS START-SETTLE n/a")        # not a wavefront plan: nothing to check
    assert "STARTSETTLE" in G.CLASSES and "ASBUILT" in G.CLASSES                           # --skip accepts them (argparse choices)


# ------------------------------------------------------------------------------------------------- code review round 1
def test_another_dies_as_built_in_the_tree_does_not_count(tmp_path):
    """the tree-wide asbuilt glob must not judge a plan copied out of its tree on ANOTHER die's as-built"""
    tree, p = _outside(tmp_path)
    nb = Path(tree) / "physical" / "die_plan" / "other_die" / "plan_of_record" / "native_bind"
    nb.mkdir(parents=True)
    (nb / "asbuilt_run7.json").write_text(json.dumps({"base": str(tree)}))
    assert "INPUT-NO-ASBUILT" in _fail_kinds(G.check_inputs(tree, str(p)))


def test_damaged_as_built_next_to_the_plan_is_a_named_fail(tmp_path):
    tree, p = _outside(tmp_path)
    nb = p.parent / "plan_of_record" / "native_bind"
    nb.mkdir(parents=True)
    (nb / "asbuilt_run1.json").write_text('{"base": "half-writ')
    f = [x for x in G.check_inputs(tree, str(p)) if x.startswith("FAIL")]
    assert len(f) == 1 and f[0].startswith("FAIL INPUT-NO-ASBUILT") and "cannot be read" in f[0]
    raw = json.loads(p.read_text())
    raw.setdefault("reset", {})["release"] = "wavefront"
    p.write_text(json.dumps(raw))
    assert G.check_startsettle(tree, str(p))[0].startswith("FAIL START-SETTLE-UNCHECKED the as-built found")


def test_plans_own_asbuilt_section_gives_start_settle_its_sidecar(tmp_path):
    tree, p = _outside(tmp_path)
    sc = tmp_path / "side.json"
    sc.write_text(json.dumps({"collector": {}}))
    raw = json.loads(p.read_text())
    raw.setdefault("reset", {})["release"] = "wavefront"
    raw["asbuilt"] = {"base": str(tree), "clock_landing_table": str(sc)}
    p.write_text(json.dumps(raw))
    f = G.check_startsettle(tree, str(p))
    assert not any("no landing sidecar" in x for x in f), f                    # the embedded as-built names the sidecar


def test_live_pre_recheck_keeps_unchecked_for_a_missing_sidecar(tmp_path):
    import live_pre_recheck as LPR
    p = tmp_path / "plan.json"
    p.write_text("{}")
    line = "FAIL START-SETTLE-UNCHECKED no landing sidecar (--sidecar or as-built clock_landing_table): x"
    v, _ = LPR.recheck_die("kv", {"plan": str(p)}, check=lambda *a: [line])
    assert v == "UNCHECKED"
    v, _ = LPR.recheck_die("kv", {"plan": str(p)}, check=lambda *a: ["FAIL START-SETTLE root settle 64 < bound 1734"])
    assert v == "FAIL"
