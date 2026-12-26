"""PLAN-SCOPE 12-24 (COORD): a kit generated with OT_PLAN_VALIDATE_SCOPE=type carries DO_NOT_COUNT_PLAN_ERRORS.  Everything that counts must refuse it; one test per place:
  1 stage-1 tally (tally_marks: the plan_errors MARK, bound by database sha via lanes/KIT-MARKERS.tsv; full publish path)
  2 stage-1 backfill (stage1_backfill.state -> PLAN-ERRORS, never NEEDS)
  3 signoff.py verdict (evaluate: check plan_errors FAIL -> NOT SIGNED) and the sign-off's own export spool (auto_export_enqueue)
  4 export for count (auto_export.unit, also counted=True, and auto_export.enqueue)
  5 die bind (die_bound.add: the database of such a kit is never pinned as the counted one)"""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import kit_marker_label as K  # noqa: E402
import test_stage1_tally as T  # noqa: E402

MARK = "DO_NOT_COUNT_PLAN_ERRORS"
DB = "ab" * 32
OTHER = "cd" * 32
SRC = "x:/ECTLK/q3__302.4x172.8/signoff.json"


def put(coord, lines):
    lanes = Path(coord) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    (lanes / K.NAME).write_text("\n".join(lines) + "\n")


def krow(sha, marker=MARK):
    return "\t".join([sha, marker, "ef" * 32, "/srv/x/kit", "epyc7", "alice (file owner)", "2026-12-24T10:00:00Z (file mtime)"])


# 1 tally -------------------------------------------------------------------------------------------------------------------------------
def test_tally_marks_the_row_through_the_real_publish_path(tmp_path):
    base, _ = T._publish(tmp_path / "before", [T.item("mod_d", src=SRC, odb_sha256=DB)])
    (tmp_path / "after").mkdir()
    put(tmp_path / "after", [krow(DB)])
    rows, lanes = T._publish(tmp_path / "after", [T.item("mod_d", src=SRC, odb_sha256=DB)])
    d, b = T.by_unit(rows)["d"], T.by_unit(base)["d"]
    import tally_marks as M
    assert MARK in d["plan_errors"] and M.is_marked(d) and ("plan-errors", d["plan_errors"]) in M.mark_classes(d)
    assert b["plan_errors"] == "" and not M.is_marked(b)
    tsv = (lanes / "STAGE1-TALLY.tsv").read_text()
    assert "plan_errors" in tsv.splitlines()[1].split("\t") and MARK in tsv


def test_plan_gate_mark_reaches_the_published_tally_without_a_count_change(tmp_path):
    """GATE-SCOPE 12-25: from the tier row of the cited record; also for a unit credited through its alias"""
    import stage1_tally as ST
    import tally_marks as M
    text = "PLAN GATE PARTLY UNJUDGED (plan ab): findings on glue were not judged"
    base, _ = T._publish(tmp_path / "a", [T.item("mod_d", src=SRC, odb_sha256=DB)])
    rows, lanes = T._publish(tmp_path / "b", [T.item("mod_d", src=SRC, odb_sha256=DB, plan_unjudged=text)])
    b, d = T.by_unit(base)["d"], T.by_unit(rows)["d"]
    assert d["plan_unjudged"] == text and M.is_marked(d) and ("plan-gate-partly-unjudged", text) in M.mark_classes(d) and not M.is_marked(b)
    assert (d["stage1"], d["signed"], d["basis"]) == (b["stage1"], b["signed"], b["basis"]) and M.CLASS_FIX["plan-gate-partly-unjudged"]
    assert text in (lanes / "STAGE1-TALLY.tsv").read_text()
    rep = dict(d, die="KV", unit="r", record="x")
    twin = dict(d, die="KV", unit="t", stage1="no", basis="", record="", plan_unjudged="")
    if d["basis"] == ST.EVIDENCE:
        ST.apply_aliases([rep, twin], {("KV", "t"): "r"})
        assert twin["plan_unjudged"] == text
    else:
        raise AssertionError(d["basis"])


def test_tally_other_markers_and_other_databases_are_not_plan_errors(tmp_path):
    put(tmp_path, [krow(DB, "LAYER_PROBE"), krow(OTHER)])
    rows, _ = T._publish(tmp_path, [T.item("mod_d", src=SRC, odb_sha256=DB)])
    assert T.by_unit(rows)["d"]["plan_errors"] == ""


# 2 backfill ----------------------------------------------------------------------------------------------------------------------------
def _kit(tmp_path):
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "a" / "b" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_text("x")
    (kit / "config.mk").write_text("")
    return kit, base


def test_backfill_state_is_plan_errors_and_never_needs(tmp_path):
    import stage1_backfill as B
    kit, base = _kit(tmp_path)
    loc = B.locate(str(kit))
    assert B.state(loc)[0] == "NEEDS"
    (kit / MARK).write_text("x\n")
    assert B.state(B.locate(str(kit)))[0] == "PLAN-ERRORS"
    assert B.state(B.locate(str(base)))[0] == "PLAN-ERRORS"
    assert B.main(["plan", str(kit)]) == 0


# 3 signoff -----------------------------------------------------------------------------------------------------------------------------
def test_signoff_evaluate_is_not_signed_with_the_marker(tmp_path):
    import signoff as SO
    kit = tmp_path / "kit"
    kit.mkdir()
    def ev():
        rec = {"corners": {}, "inputs": {"kit": str(kit)}}
        SO.evaluate(rec)
        return rec
    assert "plan_errors" not in ev()["checks"]
    (kit / MARK).write_text("x\n")
    rec = ev()
    assert rec["checks"]["plan_errors"]["verdict"] == "FAIL" and rec["verdict"] == "NOT SIGNED" and any(r.startswith("plan_errors: FAIL") for r in rec["reasons"])


def _rec():
    return dict(name="x", generated="2026-11-18T12:00:00+00:00", host=None, profile="minimal", verdict="SIGNED", inputs=dict(odb=None, kit=None),
                checks=dict(setup_tt=dict(wns_ps=-1.0), hold_ff=dict(wns_ps=0.0)))


def test_signoff_own_export_spool_skips_the_marker(tmp_path, monkeypatch):
    import signoff as SO
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "sp"))
    kit = tmp_path / "kit"
    (kit / "signoff").mkdir(parents=True)
    so = kit / "signoff" / "signoff.json"
    so.write_text("{}")
    assert SO.auto_export_enqueue(so, _rec()) is not None            # positive control: the same record spools without the marker
    (kit / MARK).write_text("x\n")
    assert SO.auto_export_enqueue(so, _rec()) is None
    assert len(list((tmp_path / "sp").iterdir())) == 1


# 4 export for count --------------------------------------------------------------------------------------------------------------------
def test_export_unit_refuses_a_marked_kit_also_for_a_counted_record(tmp_path):
    import auto_export as A
    kit = tmp_path / "kit"
    (kit / "signoff").mkdir(parents=True)
    so = kit / "signoff" / "signoff.json"
    so.write_text("{}")
    assert not str(A.plan_errors_defect(str(so)))
    (kit / MARK).write_text("x\n")
    assert A.plan_errors_defect(str(so)).endswith(MARK)
    # unit() runs on the build hosts inside PROBE (a script that reads its job on start, so it cannot be exec'd whole): the embedded text must carry the
    # function and unit() must ask it first, before the counted shortcut
    P = A.PROBE
    assert "def plan_errors_defect(so):" in P
    body = P[P.index("def unit(so, hint=None, counted=False, scan_hold=False):"):]
    first = body.index("if plan_errors_defect(so):")
    assert first < body.index("if not counted and marker_defect(so)") and "counted" not in body[:first].split("plan_errors_defect")[0].split("\n", 6)[-1]
    ns = {"os": os}
    exec(A.inspect.getsource(A.plan_errors_defect), ns)
    assert ns["plan_errors_defect"](str(so)).endswith(MARK)


def test_export_enqueue_refuses_a_marked_kit(tmp_path, monkeypatch):
    import auto_export as A
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "sp"))
    kit = tmp_path / "kit"
    (kit / "signoff").mkdir(parents=True)
    so = kit / "signoff" / "signoff.json"
    so.write_text(json.dumps(_rec()))
    assert A.enqueue(str(so), die="s81") is not None                # positive control
    (kit / MARK).write_text("x\n")
    assert A.enqueue(str(so), die="s81") is None
    assert len(list((tmp_path / "sp").iterdir())) == 1


# 5 die bind ----------------------------------------------------------------------------------------------------------------------------
def test_die_bound_add_refuses_the_database_of_a_marked_kit(tmp_path):
    import die_bound as D
    lanes = tmp_path / "lanes"
    put(tmp_path, [krow(DB)])
    args = dict(die="KV", unit="kv3_x", db=DB, record="12" * 32, evidence="x " * 15)
    with pytest.raises(ValueError, match="DO_NOT_COUNT_PLAN_ERRORS"):
        D.add(lanes, args["die"], args["unit"], args["db"], args["record"], args["evidence"], write=False)
    try:                                                   # another database is not affected by the marker (it may stop on the evidence file, not on the marker)
        D.add(lanes, args["die"], args["unit"], OTHER, args["record"], args["evidence"], write=False)
    except ValueError as e:
        assert MARK not in str(e)
