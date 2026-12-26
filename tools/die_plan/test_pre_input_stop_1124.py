"""PRE-INPUT-STOP-1124 (COORD; FAM-S81-COL-H9R0 epyc7: 3.5 h of PRE, then FAIL INPUT-MISSING x5 svc sources missing from the fork):
the presence checks run first and a missing input ends PRE before any slow class; LIST PRE-TIME names where the time went."""
import json
import sys
import types
from types import SimpleNamespace as types_ns
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pytest  # noqa: E402

import bind  # noqa: E402
import plan_gate_pre as G  # noqa: E402


def _tree(tmp, missing=True):
    (tmp / "tools/die_plan").mkdir(parents=True)
    (tmp / "tools/die_plan/schema.py").write_text("SCHEMA = {}\ndef validate_structure(o):\n    return []\n")
    (tmp / "rtl").mkdir()
    (tmp / "rtl/a.sv").write_text("")
    files = ["rtl/a.sv"] + (["s81_svc_r8_j8_sources/dsdv_svc_rs_fv_j8_hi.sv"] if missing else [])
    plan = tmp / "plan.json"
    plan.write_text(json.dumps({"partition_types": {}, "asbuilt": {"base": ".", "files": files}}))
    return plan


def test_missing_input_stops_before_slow_classes(tmp_path, monkeypatch):
    plan = _tree(tmp_path)
    slow = []
    monkeypatch.setattr(G, "check_tools", lambda *a, **k: slow.append("TOOLS") or [])
    monkeypatch.setattr(G, "check_istprice", lambda *a, **k: slow.append("ISTPRICE") or [])
    monkeypatch.setattr(G, "check_gendry", lambda *a, **k: slow.append("GENDRY") or [])
    f = G.check(str(tmp_path), str(plan), skip=["TREEPRE"], gendry=True)
    assert any(x.startswith("FAIL INPUT-MISSING files x1") for x in f), f
    assert f[-2].startswith("LIST PRE-INPUT-STOP 1 missing-input") and f[-1].startswith("LIST PRE-TIME")
    assert slow == []


def test_stop_can_be_turned_off_and_clean_tree_runs_all(tmp_path, monkeypatch):
    plan = _tree(tmp_path)
    ran = []
    monkeypatch.setattr(G, "check_istprice", lambda *a, **k: ran.append(1) or [])
    monkeypatch.setenv("OT_PRE_INPUT_STOP", "0")
    f = G.check(str(tmp_path), str(plan), skip=["TREEPRE"])
    assert ran and not any("PRE-INPUT-STOP" in x for x in f)
    assert f[-1].startswith("LIST PRE-TIME ") and f[-1].count("s, ") == 9          # the ten slowest classes


def test_input_stop_triggers():
    assert G.input_stop(["WARN TREE-SOURCES OUT/bind.f x2 missing (base /t): /t/a.sv"], env={}).startswith("FAIL PRE-INPUT-STOP")
    assert G.input_stop(["FAIL SCHEMA-UNKNOWN-KEY 'read_lockup' x1 ..."], env={})
    assert G.input_stop(["WARN TREE-SOURCES *_sources folder x1 missing: /t/x_sources"], env={}) is None   # heuristic stays WARN
    assert G.input_stop(["WARN TREE-FRESH FORK-STALE source ..."], env={}) is None
    assert G.input_stop(["FAIL INPUT-MISSING files x1"], env={"OT_PRE_INPUT_STOP": "0"}) is None


def test_bind_refuses_before_elab_on_missing_source(tmp_path, monkeypatch, capsys):
    import bind
    plan = _tree(tmp_path)
    monkeypatch.setattr(bind.E, "REPO", tmp_path)
    monkeypatch.setenv("OT_TREE_PRECHECK", "on")
    monkeypatch.setenv("OT_TREE_PRECHECK_RAN", "0")
    a = types.SimpleNamespace(plan=str(plan), asbuilt=None, out=str(tmp_path / "out"))
    assert bind._tree_precheck(a) == 2
    assert "REFUSED before the elab: FAIL PRE-INPUT-STOP" in capsys.readouterr().out
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")
    assert bind._tree_precheck(a) == 0


def test_bind_presence_stops_for_only_scoped_active_clock_inventory(tmp_path, monkeypatch, capsys):
    import bind

    plan = _tree(tmp_path, missing=False)
    raw = json.loads(plan.read_text())
    raw.update(die={}, partitions=[], partition_types={
        "active": {"clock": {"tap_mode": "grid+explicit", "sink_bins_file": "active.json"}},
        "other": {"clock": {"tap_mode": "density", "sink_bins_file": "other.json"}},
        "grid": {"clock": {"tap_mode": "grid", "sink_bins_file": "inactive.json"}},
    })
    plan.write_text(json.dumps(raw))
    monkeypatch.setattr(bind.E, "REPO", tmp_path)
    monkeypatch.setenv("OT_TREE_PRECHECK", "on")
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "refuse")
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "active")
    a = types.SimpleNamespace(plan=str(plan), asbuilt=None, out=str(tmp_path / "out"))
    assert bind._tree_precheck(a) == 2
    output = capsys.readouterr().out
    assert "REFUSED before the elab" in output
    assert "active.json" in output
    assert "other.json" not in output
    assert "inactive.json" not in output


def test_timer_line(capsys):
    t = G.PreTimer()
    t.mark("A")
    t.mark("B")
    t.mark(None)
    starts = [x for x in capsys.readouterr().err.splitlines() if x.startswith("PRE-TIME START ")]
    assert [x.split()[2] for x in starts] == ["A", "B"]                       # the class that runs now is always the last START line
    assert t.line().startswith("LIST PRE-TIME ") and "A " in t.line()


# ---------------------------------------------------------------- PRE-STOP-PASS 12-25 (SVC-LO-A): a stopped check with --types ended as PASS, exit 0, and was stored
def _stopped(tmp_path, monkeypatch, lines, types=None):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"A": {}, "B": {}}}))
    monkeypatch.setattr(G, "_check_unscoped", lambda *a, **k: list(lines))
    return plan, G.check(str(tmp_path), str(plan), types=types)


OTHER = ["FAIL INPUT-MISSING B: x.lef", "LIST PRE-INPUT-STOP 1 missing-input finding(s) above; the slow classes were not run"]


def test_a_stop_caused_by_another_type_still_fails(tmp_path, monkeypatch):
    _plan, f = _stopped(tmp_path, monkeypatch, OTHER, types="A")
    assert [x.split()[1] for x in f if x.startswith("FAIL ")] == ["PRE-INPUT-STOP"]
    _plan, f = _stopped(tmp_path, monkeypatch, OTHER)                       # one FAIL line per cause, as before
    assert [x.split()[1] for x in f if x.startswith("FAIL ")] == ["INPUT-MISSING"]
    _plan, f = _stopped(tmp_path, monkeypatch, ["WARN GEOM A x"], types="A")   # not stopped: no FAIL appears
    assert not [x for x in f if x.startswith("FAIL ")]


def test_the_command_says_fail_and_stores_nothing(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_PRE_RECORD_DIR", str(tmp_path / "store"))
    plan, _f = _stopped(tmp_path, monkeypatch, OTHER)
    j = tmp_path / "pre.json"
    assert G.main(["check", "--tree", str(tmp_path), "--plan", str(plan), "--types", "A", "--json", str(j)]) == 1
    assert "PLAN-GATE-PRE FAIL" in capsys.readouterr().out and not (tmp_path / "store").exists()
    assert json.loads(j.read_text())["result"] == "FAIL" and json.loads(j.read_text())["pre_record"]["classes"] == []


def test_a_record_names_every_class_that_ran(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PRE_RECORD_DIR", str(tmp_path / "store"))
    plan, _f = _stopped(tmp_path, monkeypatch, [])
    rec = G.pre_record(plan, None, None, None, ("geom",), [])
    assert "GEOM" not in rec["classes"] and len(rec["classes"]) == len(set(G.CLASSES)) - 1 and G.record_complete(rec) and G.store_record(rec)
    for bad in ({k: v for k, v in rec.items() if k != "classes"}, dict(rec, classes=[]), dict(rec, classes=rec["classes"][1:]), dict(rec, skip=[])):
        assert not G.record_complete(bad) and G.store_record(bad) is None
    assert not G.record_complete(G.pre_record(plan, None, None, None, (), OTHER)) and not G.record_complete(None)


def test_the_bind_and_the_verify_step_refuse_a_record_without_the_list(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PRE_RECORD_DIR", str(tmp_path / "store"))
    plan, _f = _stopped(tmp_path, monkeypatch, [])
    a = types.SimpleNamespace(plan=str(plan), asbuilt=None, out=str(tmp_path / "o"), cmd="bind")
    p = G.store_record(G.pre_record(plan, None, None, None, (), []))
    rec = json.loads(p.read_text())
    assert bind._pre_record_find(a, None, G) is not None
    ok = {"plan_sha256": rec["plan_sha256"], "result": "PASS", "pre_record": rec}
    assert G.verify_record(ok, plan) == []
    del rec["classes"]
    p.write_text(json.dumps(rec))
    assert bind._pre_record_find(a, None, G) is None
    assert any("does not name every class" in x for x in G.verify_record(dict(ok, pre_record=rec), plan))


@pytest.mark.parametrize("types", ["A", None])
@pytest.mark.parametrize("own", [OTHER, [OTHER[0], OTHER[1].replace("LIST ", "FAIL ")]])
def test_a_stop_is_never_inherited_from_the_base(tmp_path, monkeypatch, capsys, types, own):
    import pre_diff as PD
    monkeypatch.setenv("OT_PRE_RECORD_DIR", str(tmp_path / "store"))
    plan, base_fails = _stopped(tmp_path, monkeypatch, own, types=types)       # the base stops at the same missing input
    monkeypatch.setattr(PD, "BaseRun", lambda *a, **k: types_ns(result=lambda: ([x for x in base_fails if x.startswith("FAIL ")], "test")))
    j = tmp_path / "pre.json"
    argv = ["check", "--tree", str(tmp_path), "--plan", str(plan), "--base", str(plan), "--json", str(j)] + (["--types", types] if types else [])
    assert G.main(argv) == 1
    r = json.loads(j.read_text())
    assert r["result"] == "FAIL" and r["pre_record"]["classes"] == [] and not (tmp_path / "store").exists()
    assert not [x for x in r["inherited"] if G.STOP_WORD in x] and [x.split()[1] for x in r["findings"]] == ["PRE-INPUT-STOP"] and "PLAN-GATE-PRE FAIL" in capsys.readouterr().out
    # a new finding of the row beside the inherited stop: still marked as not complete
    monkeypatch.setattr(G, "_check_unscoped", lambda *a, **k: [*own, "FAIL SCHEMA-UNKNOWN-KEY A new"])
    assert G.main(argv) == 1 and json.loads(j.read_text())["pre_record"]["classes"] == []


def test_an_ordinary_finding_is_still_inherited(tmp_path, monkeypatch):
    import pre_diff as PD
    monkeypatch.setenv("OT_PRE_RECORD_DIR", str(tmp_path / "store"))
    plan, _f = _stopped(tmp_path, monkeypatch, ["FAIL GEOM A old"])
    monkeypatch.setattr(PD, "BaseRun", lambda *a, **k: types_ns(result=lambda: (["FAIL GEOM A old"], "test")))
    j = tmp_path / "pre.json"
    assert G.main(["check", "--tree", str(tmp_path), "--plan", str(plan), "--base", str(plan), "--json", str(j)]) == 0
    r = json.loads(j.read_text())
    assert r["inherited"] == ["FAIL GEOM A old"] and G.record_complete(r["pre_record"])
