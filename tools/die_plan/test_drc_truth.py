"""drc_truth: class A / class B artifacts are waved through only when the geometry proves it; a planted real violation per class stays real"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_truth as T  # noqa: E402


def mk(rule, box, layer, srcs, near):
    return dict(rule=rule, box=box, layer=layer, srcs=srcs, near=[dict(box=b, kind="wire", owner=o) for b, o in near])


# class A: the gap between two via pads of net1 (y 95301-95355 and 95377-95423) is filled by net1's own wire (95316-95412)
A_GAP = [100, 95355, 140, 95377]
A_OWN = [([100, 95301, 140, 95355], "n1"), ([100, 95377, 140, 95423], "n1"), ([90, 95316, 150, 95412], "n1")]


def test_class_a_gap_inside_own_wire_is_artifact_a():
    m = mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN)
    assert T.judge(m) == ("ARTIFACT-A", "inside own solid metal")


def test_planted_real_a_the_gap_is_not_filled():
    m = mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN[:2])        # the bridging wire is missing: a real end-of-line gap
    v, why = T.judge(m)
    assert v == "REAL-CANDIDATE" and "cover" in why
    m2 = mk("Metal Spacing", A_GAP, "M5", ["net:n1"], A_OWN[:2] + [([90, 95316, 150, 95360], "n1")])   # only partly filled
    assert T.judge(m2)[0] == "REAL-CANDIDATE"


# class B: one 40 nm VIA34 pad of net1 (x 100-140) against net2's track 24 nm above; both merged shapes run parallel 600 nm
B_MARK = [100, 1000, 140, 1024]
B_NEAR = [([100, 960, 140, 1000], "n1"), ([0, 970, 600, 1000], "n1"), ([0, 1024, 600, 1050], "n2")]


def test_class_b_pad_measured_alone_is_artifact_b():
    v, why = T.judge(mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR))
    assert v == "ARTIFACT-B" and "via pad" in why


def test_planted_real_b_a_true_short_run_stays_real():
    near = [([100, 960, 140, 1000], "n1"), ([100, 1024, 140, 1050], "n2")]     # both nets are only this one pad: the 40 nm run is real
    assert T.judge(mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], near))[0] == "REAL-CANDIDATE"
    tight = [([100, 960, 140, 1000], "n1"), ([0, 970, 600, 1000], "n1"), ([0, 1010, 600, 1050], "n2")]   # parallel but the gap is 10 nm
    assert T.judge(mk("Metal Spacing", [100, 1000, 140, 1010], "M4", ["net:n1", "net:n2"], tight))[0] == "REAL-CANDIDATE"


@pytest.mark.parametrize("m", [
    mk("Short", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR),                                  # a short is never an artifact
    mk("Short", A_GAP, "M5", ["net:n1"], A_OWN),                                              # not even inside own metal
    mk("Metal Spacing", B_MARK, "M4", ["net:n1", "inst:u0/A"], B_NEAR),                       # pin / instance source
    mk("Metal Spacing", B_MARK, "M4", ["net:n1", "obs:u0"], B_NEAR),                          # obstruction source
    mk("Corner Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR),
    mk("Corner Spacing", A_GAP, "M5", ["net:n1"], A_OWN),                                     # single net, covered by own metal: still real
    mk("Min Width", A_GAP, "M5", ["net:n1"], A_OWN),
    mk("Cut Spacing", A_GAP, "V4", ["net:n1"], A_OWN),                                        # cut layer
    mk("Metal Spacing", A_GAP, "V5", ["net:n1"], A_OWN),
    dict(rule="Metal Spacing", box=None, layer=None, srcs=[], near=[]),                       # unreadable
])
def test_everything_else_is_real_never_waved_through(m):
    assert T.judge(m)[0] == "REAL-CANDIDATE"


def test_totals_and_rule_by_rule_split():
    marks = [mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN), mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR),
             mk("Short", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR), mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN[:2])]
    r = T.classify(marks)
    assert (r["report_markers"], r["class_a"], r["class_b"], r["real_candidates"]) == (4, 1, 1, 2)
    assert sum(r["by_rule"].values()) == 4 and len(r["real_first"]) == 2


REPORT = """violation type: Metal Spacing
  srcs: net:n1 net:n2
  bbox = ( 0.100, 1.000 ) - ( 0.140, 1.024 ) on Layer M4
violation type: Short
  srcs: net:n1
  garbled
"""


def test_report_parsing_keeps_an_unreadable_entry_as_real():
    m = T.parse_report(REPORT)
    assert m[0]["box"] == [100, 1000, 140, 1024] and m[0]["layer"] == "M4" and m[0]["srcs"] == ["net:n1", "net:n2"]
    assert m[1]["box"] is None
    r = T.classify(m)
    assert r["real_candidates"] == 2                              # no geometry: neither is waved through


SHA, OTHER = "a" * 64, "b" * 64
GOOD = dict(real_candidates=0, class_a=3, class_b=1)


@pytest.mark.parametrize("args, ok, word", [
    ((0, SHA, SHA, GOOD), True, "0 real"),
    ((0, SHA, SHA, dict(GOOD, real_candidates=2)), False, "2 real"),
    ((1, SHA, SHA, GOOD), False, "router DRC 1"),
    ((0, OTHER, SHA, GOOD), False, "not bound"),
    ((0, None, SHA, GOOD), False, "not bound"),
    ((None, SHA, SHA, GOOD), False, "not recorded"),
    ((0, SHA, SHA, None), False, "no absolute"),
    ((0, SHA, SHA, dict(class_a=1)), False, "no absolute"),
])
def test_count_rule(args, ok, word):
    got, why = T.count_rule(*args)
    assert got is ok and word in why, why


def test_a_crash_or_timeout_is_not_measured_never_zero_real(tmp_path, monkeypatch):
    import subprocess
    import signoff as S
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"x")
    ok, why = T.count_rule(0, SHA, SHA, dict(error="TimeoutExpired: x", odb_sha256=SHA))
    assert ok is False and "NOT MEASURED" in why
    assert T.count_rule(0, SHA, SHA, dict(real_candidates=-1))[0] is False

    def boom(*a, **k):
        raise subprocess.TimeoutExpired("docker", 1)
    monkeypatch.setattr(T, "run", boom)
    monkeypatch.delenv("OT_STAGE1_DRC_TRUTH", raising=False)
    disc = dict(odb=str(odb), base=str(tmp_path))
    got = S.drc_truth_check(disc, SHA, default_on=True)
    assert "error" in got and "real_candidates" not in got and got["odb_sha256"] == SHA
    assert T.count_rule(0, SHA, SHA, got)[0] is False


def test_default_on_for_a_new_record_off_for_a_backfill_and_by_env(tmp_path, monkeypatch):
    import signoff as S
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"x")
    calls = []
    monkeypatch.setattr(T, "run", lambda *a, **k: calls.append(1) or dict(odb_sha256=SHA, real_candidates=0, class_a=0, class_b=0))
    disc = dict(odb=str(odb), base=str(tmp_path))
    monkeypatch.delenv("OT_STAGE1_DRC_TRUTH", raising=False)
    assert S.drc_truth_check(disc, SHA, default_on=True) is not None and len(calls) == 1          # a new record
    assert S.drc_truth_check(disc, SHA, default_on=False) is None and len(calls) == 1             # a backfill of a counted record: not retroactive
    monkeypatch.setenv("OT_STAGE1_DRC_TRUTH", "0")
    assert S.drc_truth_check(disc, SHA, default_on=True) is None and len(calls) == 1              # switched off
    monkeypatch.setenv("OT_STAGE1_DRC_TRUTH", "1")
    assert S.drc_truth_check(disc, SHA, default_on=False) is not None and len(calls) == 2         # explicit


def test_not_measured_leaves_the_record_routed_and_withholds_only_the_drc_tier(tmp_path, monkeypatch):
    """COORD 12-08 correction: a classifier crash may not drop a routed record out of the routed count"""
    import subprocess
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
    import routed_tier as RT
    import signoff as S
    import test_signoff_stage1 as T1

    def boom(*a, **k):
        raise subprocess.TimeoutExpired("docker", 1)
    monkeypatch.setattr(T, "run", boom)
    monkeypatch.delenv("OT_STAGE1_DRC_TRUTH", raising=False)
    rec = S.stage1_record(T1._disc(tmp_path, drc=0), tmp_path / "s", scan=T1._scan(), pg=T1._pg())
    assert rec["tier"] == "ROUTED" and not any("drc_truth" in r for r in rec["reasons"])
    t = rec["checks"]["drc_truth"]
    assert t["verdict"] == "NOT MEASURED" and t["count_rule_ok"] is False and "real_candidates" not in t
    import auto_export
    assert auto_export.routed_tier_pass(rec) is True                                     # still exported as routed
    x = RT.classify_record(rec, dict(die="s81", element="x", record="c" * 64, sha256=T1.SHA, status="ARCHIVED-BOTH", db="/a/6_final.odb"))
    assert x["routed"] is True and x["routed_drc"] is False and "withheld" in x["reason"], x["reason"]


def test_a_measured_zero_real_record_gets_the_drc_tier_and_an_old_record_is_unchanged(tmp_path, monkeypatch):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
    import routed_tier as RT
    import signoff as S
    import test_signoff_stage1 as T1
    monkeypatch.setattr(T, "run", lambda *a, **k: dict(odb_sha256=T1.SHA, real_candidates=0, class_a=2, class_b=1, report_markers=3))
    monkeypatch.delenv("OT_STAGE1_DRC_TRUTH", raising=False)
    rec = S.stage1_record(T1._disc(tmp_path, drc=0), tmp_path / "s", scan=T1._scan(), pg=T1._pg())
    assert rec["checks"]["drc_truth"]["count_rule_ok"] is True and rec["tier"] == "ROUTED"
    assert RT.drc_truth_gate(rec) == (True, "absolute DRC count: 0 real candidates")
    bad = dict(rec, checks=dict(rec["checks"], drc_truth=dict(rec["checks"]["drc_truth"], count_rule_ok=False, count_rule="2 real DRC candidate(s)")))
    assert RT.drc_truth_gate(bad)[0] is False
    old = {k: v for k, v in rec.items() if k != "checks"} | {"checks": {k: v for k, v in rec["checks"].items() if k != "drc_truth"}}
    assert RT.drc_truth_gate(old) == (True, None)                                        # counted before the classifier: untouched
