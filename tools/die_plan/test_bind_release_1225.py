"""BIND-RELEASE 12-25: a released plan is bound on the released files only, after a pre-check in which every class ran.
C3X-LEPE's T28 bind: old schema.py, PRE-INPUT-STOP, OT_PLAN_GATE_PRE=warn, 0 errors."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B
import bind_release as R

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
OLD = "bind: plan_gate_pre "


@pytest.fixture
def rel(tmp_path, monkeypatch):
    """a tree, a plan with landing table and as-built file in native_bind, and its release file"""
    for v in ("OT_PLAN_GATE_PRE", "OT_BIND_TRIAL", "OT_PLAN_GATE_SKIP", "OT_TREE_PRECHECK", "OT_PRE_INPUT_STOP"):
        monkeypatch.delenv(v, raising=False)
    t = tmp_path / "tree"
    nb = t / "physical/die_plan/s81/native_bind"
    for d in ("rtl", "tools/die_plan/__pycache__", "physical/x"):
        (t / d).mkdir(parents=True)
    nb.mkdir(parents=True)
    (t / "rtl/a.sv").write_text("module a; endmodule\n")
    (t / "physical/x/b.sv").write_text("module b; endmodule\n")
    (t / "tools/die_plan/schema.py").write_text("new\n")
    (t / "tools/die_plan/__pycache__/schema.pyc").write_text("x")
    plan = nb / "t29.json"
    plan.write_text(json.dumps({"die": {"name": "s81"}, "partition_types": {}}))
    (nb / "landing.json").write_text("{}")
    (nb / "asbuilt.json").write_text(json.dumps({"base": str(t), "clock_landing_table": "physical/die_plan/s81/native_bind/landing.json"}))
    # DIE-S81's own command
    subprocess.run("find rtl tools physical -type f ! -path '*/__pycache__/*' ! -path '*/native_bind/*' -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > "
                   + str(nb / "t29.tree.sha256"), shell=True, cwd=t, check=True)
    r = dict(schema_py=sha(t / "tools/die_plan/schema.py"), landing=sha(nb / "landing.json"), asbuilt=sha(nb / "asbuilt.json"), plan=sha(plan),
             tree=sha(nb / "t29.tree.sha256"))
    (nb / "t29.release.json").write_text(json.dumps(r))
    monkeypatch.setattr(B.E, "REPO", t)
    a = argparse.Namespace(plan=str(plan), asbuilt=str(nb / "asbuilt.json"), out=str(tmp_path / "out"), trial=False, cmd="bind", types=None)
    a.tree, a.nb, a.rel = t, nb, r
    a.release_sha = sha(nb / "t29.release.json")
    return a


def write(a, **kw):
    (a.nb / "t29.release.json").write_text(json.dumps({**a.rel, **kw}))
    a.release_sha = sha(a.nb / "t29.release.json")


def test_the_released_files_pass(rel, capsys):
    assert B._bind_release(rel) == 0
    assert "3 files checked" in capsys.readouterr().out
    r = json.loads((Path(rel.out) / "bind_release.json").read_text())
    assert r["verdict"] == "RELEASED" and r["release_sha256"] == rel.release_sha == r["named_sha256"] and r["content"] == rel.rel


def test_the_release_file_itself_is_the_named_one(rel, monkeypatch, capsys):
    good, rel.release_sha = rel.release_sha, "0" * 64
    assert B._bind_release(rel) == 2 and "the bind command names" in capsys.readouterr().out
    assert json.loads((Path(rel.out) / "bind_release.json").read_text())["verdict"] == "STOP"
    rel.release_sha = None
    assert B._bind_release(rel) == 2
    rel.trial = True
    assert B._bind_release(rel) == 0 and "not compared, no --release-sha" in capsys.readouterr().out
    rel.trial = False
    monkeypatch.setenv("OT_BIND_RELEASE_SHA", good)
    assert B._bind_release(rel) == 0


def test_moved_taps_are_no_finding_when_the_base_is_the_released_plan(rel, tmp_path, monkeypatch):
    import plan_gate_pre as G
    seen = []
    monkeypatch.setattr(G, "check_taprebind", lambda p, b: seen.append(b) or ["X"])
    skip = tuple(c for c in G.CLASSES if c != "TAPREBIND")
    copy, other = tmp_path / "copy.json", tmp_path / "t28.json"
    copy.write_text(Path(rel.plan).read_text())
    other.write_text(json.dumps({"die": {"name": "s81"}, "partition_types": {}, "x": 1}))
    run = lambda b: [x for x in G.check(rel.tree, rel.plan, asbuilt=rel.asbuilt, skip=skip, remap=b) if " TAPREBIND" in x[:15] or x == "X"]
    assert run(str(copy)) == [f"LIST TAPREBIND 0 changed type(s): --remap-base {copy} is the plan itself"] and not seen
    assert run(str(other)) == ["X"] and seen == [str(other)]            # another base is still compared
    seen.clear()
    assert run(None) == ["X"] and seen == [None]                        # no base at all: still "not checked"


@pytest.mark.parametrize("change,word", [
    (lambda a: (a.tree / "tools/die_plan/schema.py").write_text("old\n"), "RELEASE-SHA schema_py"),
    (lambda a: (a.nb / "landing.json").write_text("{} "), "RELEASE-SHA landing"),
    (lambda a: Path(a.asbuilt).write_text(Path(a.asbuilt).read_text() + " "), "RELEASE-SHA asbuilt"),
    (lambda a: Path(a.plan).write_text(Path(a.plan).read_text() + " "), "RELEASE-SHA plan"),
    (lambda a: (a.nb / "t29.tree.sha256").write_text("x"), "the release names"),
    (lambda a: (write(a, tree=sha(a.plan)), (a.nb / "t29.tree.sha256").write_text(Path(a.plan).read_text())), "not `sha256sum` output"),
    (lambda a: (a.tree / "rtl/a.sv").write_text("other"), "rtl/a.sv differs"),
    (lambda a: (a.tree / "physical/x/b.sv").unlink(), "physical/x/b.sv is missing"),
    (lambda a: (a.tree / "rtl/stale.sv").write_text("x"), "not in the released list: rtl/stale.sv"),
    (lambda a: write(a, schema_py="abc"), "no full sha256"),
    (lambda a: write(a, not_run_ok={"TAPREBIND": " "}), "must give a reason"),
    (lambda a: (a.nb / "t29.release.json").write_text("{"), "can't be read"),
])
@pytest.mark.parametrize("trial", [False, True])
def test_any_other_file_stops_on_warn_and_in_a_trial_too(rel, monkeypatch, capsys, change, word, trial):
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")
    rel.trial = trial
    change(rel)
    assert B._bind_release(rel) == 2
    assert word in capsys.readouterr().out and (Path(rel.out) / "BIND_RELEASE_REFUSED.txt").is_file()


def test_an_extra_file_under_physical_is_only_named(rel, capsys):
    (rel.tree / "physical/x/kit.tcl").write_text("x")
    assert B._bind_release(rel) == 0
    assert "physical/x/kit.tcl" in capsys.readouterr().out


def test_without_a_release_file_only_a_counting_s81_bind_stops(rel, monkeypatch, capsys):
    (rel.nb / "t29.release.json").unlink()
    assert B._bind_release(rel) == 2
    rel.trial = True
    assert B._bind_release(rel) == 0 and "not tied to released files" in capsys.readouterr().out
    rel.trial = False
    monkeypatch.setenv("OT_BIND_TRIAL", "1")
    assert B._bind_release(rel) == 0
    monkeypatch.delenv("OT_BIND_TRIAL")
    Path(rel.plan).write_text(json.dumps({"die": {"name": "kv3"}}))
    assert B._bind_release(rel) == 0


@pytest.mark.parametrize("var", ["OT_PLAN_GATE_PRE", "OT_TREE_PRECHECK"])
def test_a_released_plan_can_not_switch_the_pre_check_off(rel, monkeypatch, var):
    monkeypatch.setenv(var, "off")
    assert B._bind_release(rel) == 2


# lines of real gate logs: C3X-O bind_c28uj (T28, epyc9), C1X-A bind_c1xe3, slice_station t12
STOPPED = "LIST PRE-INPUT-STOP 15 missing-input finding(s) above; the slow classes were not run (fix the tree: re-fork or copy the missing files)"
NO_BASE = "FAIL TAPREBIND-UNCHECKED plan /x/plan_c1xe3.json: no base (no override receipt, no remap base): tap names not compared"
NO_OUT = "WARN RESETID not checked: no bind OUT (--elab-dir with bind_report.json): the captured reset tree is unknown"
OLD_KEY = "WARN SCHEMA-KEYS $.compose_drop_list x1 unknown to gate tree /x schema.py fa371bfc0f20: the launch rt /y schema.py db50 knows it"
FINDING = "FAIL ADV-SITE-OFF-OUTLINE slice_station__t41: 1 object(s) outside the 1442.88x1226.88 outline"
COUNTS = "LIST SCHEMA-KEYS gate tree schema.py fa371bfc0f20: 0 unknown key(s); launch rt = gate tree schema.py fa371bfc0f20: 0"
TIME = "LIST PRE-TIME 61 s: SCHEMA 48s, INPUT 8s"


def test_real_gate_lines(rel):
    bad = lambda *x: R.incomplete(rel.plan, x)
    assert bad(FINDING, COUNTS, TIME, NO_OUT, NO_OUT.replace("RESETID", "REPORT-ONLY RESETID"), "FAIL REPORT-ONLY") == []
    assert len(bad("FAIL PRE-INPUT-STOP 1 finding")) == 1
    for x in (STOPPED, NO_BASE, OLD_KEY, "WARN DEADIN check not run: KeyError: 'x'", "WARN REPORT-ONLY DEADIN check not run: KeyError: 'x'",
              "WARN SCHEMA-KEYS not checked against the gate tree: schema probe timed out"):
        assert len(bad(x, FINDING)) == 1, x
    assert R.incomplete(rel.plan, [], "relaysink") and not R.incomplete(rel.plan, [], "")
    write(rel, not_run_ok={"TAPREBIND": "first plan of its line, DIE-S81"})
    assert bad(NO_BASE) == [] and bad(STOPPED)


class Gate:
    CLASSES = ()

    def __init__(self, lines):
        self.lines, self.ran = lines, 0

    def check(self, *a, remap=None, **k):
        self.ran += 1
        if isinstance(self.lines, Exception):
            raise self.lines
        return list(self.lines)


def gate(a, monkeypatch, lines, mode="warn"):
    monkeypatch.setenv("OT_PLAN_GATE_PRE", mode)
    monkeypatch.setitem(sys.modules, "plan_gate_pre", g := Gate(lines))
    return B._plan_gate_pre(a), g


def test_a_class_that_did_not_run_stops_a_released_plan_on_warn(rel, monkeypatch, capsys):
    assert gate(rel, monkeypatch, [FINDING, STOPPED])[0] == 2
    assert "PRE-INPUT-STOP" in capsys.readouterr().out
    assert gate(rel, monkeypatch, [FINDING, NO_OUT])[0] == 0            # a finding of a class that ran: warn goes on
    assert gate(rel, monkeypatch, [FINDING], mode="refuse")[0] == 2
    (Path(rel.out) / "plan_gate_pre.json").unlink()
    assert gate(rel, monkeypatch, ValueError("x"))[0] == 2
    (rel.nb / "t29.release.json").unlink()
    assert gate(rel, monkeypatch, [FINDING, STOPPED])[0] == 0           # other plans as before
    assert "PRECHECK-INCOMPLETE" in capsys.readouterr().out


def test_a_stamp_of_an_incomplete_run_is_not_reused_for_a_released_plan(rel, monkeypatch):
    f = (rel.nb / "t29.release.json").read_text()
    (rel.nb / "t29.release.json").unlink()
    assert gate(rel, monkeypatch, [STOPPED])[0] == 0
    assert gate(rel, monkeypatch, [STOPPED])[1].ran == 0                # as before: the stamp answers
    (rel.nb / "t29.release.json").write_text(f)
    rc, g = gate(rel, monkeypatch, [STOPPED])
    assert rc == 2 and g.ran == 1
    (rel.nb / "t29.release.json").unlink()                              # the same with a finding: the warn stamp
    (Path(rel.out) / "plan_gate_pre.json").unlink()
    assert gate(rel, monkeypatch, [FINDING, STOPPED])[0] == 0
    (rel.nb / "t29.release.json").write_text(f)
    rc, g = gate(rel, monkeypatch, [FINDING, STOPPED])
    assert rc == 2 and g.ran == 1


def test_the_pre_check_before_the_elab_stops_on_an_unknown_key(rel, monkeypatch):
    import tree_precheck
    monkeypatch.setenv("OT_TREE_PRECHECK", "on")
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")
    lines = [COUNTS]
    monkeypatch.setattr(tree_precheck, "findings", lambda *a, **k: list(lines))
    assert B._tree_precheck(rel) == 0
    lines.append(OLD_KEY)
    assert B._tree_precheck(rel) == 2

    def boom(*a, **k):
        raise KeyError("x")
    monkeypatch.setattr(tree_precheck, "findings", boom)
    assert B._tree_precheck(rel) == 2


def test_the_bind_command_calls_it(rel, monkeypatch, capsys):
    monkeypatch.setenv("OT_TEST_BIND_RELEASE", "1")
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")
    (rel.tree / "tools/die_plan/schema.py").write_text("old\n")
    rc = B.main(["bind", rel.plan, "--asbuilt", rel.asbuilt, "--out", rel.out])
    assert rc == 2 and "STOP RELEASE-SHA schema_py" in capsys.readouterr().out


def with_reference(a, prefer, made_for):
    """the as-built file with this source list and a split-lane reference made for that one; the release names it"""
    import split_source_guard as SSG
    from types import SimpleNamespace as NS
    p = a.nb / "asbuilt.json"
    ab = dict(json.loads(p.read_text()), prefer=prefer, split_lane_reference="physical/die_plan/s81/native_bind/ref.json")
    p.write_text(json.dumps(ab))
    (a.nb / "ref.json").write_text(json.dumps({"source_rules_sha256": SSG.source_rules_fingerprint(NS(ab=dict(ab, prefer=made_for), base=a.tree))}))
    write(a, asbuilt=sha(p))


def test_a_reference_made_for_these_source_lists_passes(rel, capsys):
    with_reference(rel, ["rtl/a.sv", "rtl/x_ldx.sv"], ["rtl/a.sv", "rtl/x_ldx.sv"])
    assert B._bind_release(rel) == 0, capsys.readouterr().out


@pytest.mark.parametrize("trial", [False, True])
def test_a_reference_of_an_older_source_list_stops_before_the_elab(rel, capsys, trial):
    """KV's t10 (12-25): one file of `prefer` was replaced by its _ldx form, the reference stayed; every sha of the release was right"""
    with_reference(rel, ["rtl/a.sv", "rtl/x_ldx.sv"], ["rtl/a.sv", "rtl/x.sv"])
    rel.trial = trial
    assert B._bind_release(rel) == 2
    assert "STOP RELEASE-REFERENCE" in capsys.readouterr().out


def test_a_named_reference_that_is_missing_stops(rel, capsys):
    with_reference(rel, ["rtl/a.sv"], ["rtl/a.sv"])
    (rel.nb / "ref.json").unlink()
    assert B._bind_release(rel) == 2
    assert "STOP RELEASE-REFERENCE can't be compared" in capsys.readouterr().out


def test_the_snapshot_run_is_told_and_goes_on(rel, capsys, monkeypatch):
    """split_reference_carry.py snapshot reads the set the new reference is made for; every other released sha still stops it"""
    import split_reference_carry as C
    with_reference(rel, ["rtl/a.sv", "rtl/x_ldx.sv"], ["rtl/a.sv", "rtl/x.sv"])
    import split_source_guard as SSG
    monkeypatch.setattr(R, "SNAPSHOT_RUN", False)                      # all three put back after the test
    monkeypatch.setattr(SSG, "validate_guard", SSG.validate_guard)
    monkeypatch.setattr(sys, "argv", sys.argv)
    rc = []
    monkeypatch.setattr(B, "main", lambda: rc.append(B._bind_release(rel)))
    argv = [str(Path(rel.out) / "s.json"), "--", "bind", rel.plan, "--asbuilt", rel.asbuilt]
    assert C._snapshot_main(argv) == 3 and rc == [0]                   # 3: this stand-in never reaches the lanes
    assert "LIST RELEASE-REFERENCE" in capsys.readouterr().out
    write(rel, asbuilt="0" * 64)
    C._snapshot_main(argv)
    assert rc == [0, 2]
