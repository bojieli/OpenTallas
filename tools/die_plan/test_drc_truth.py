"""drc_truth: class A / class B artifacts are waved through only when the geometry proves it; a planted real violation per class stays real"""
import json
import re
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


@pytest.mark.parametrize("layer", ["M6", "M7"])
@pytest.mark.parametrize("width,gap,expect", [
    (160, 36, "REAL-CANDIDATE"), (32, 36, "ARTIFACT-C"),
    (160, 72, "ARTIFACT-C"), (160, 71, "REAL-CANDIDATE"),
])
def test_class_c_noncorner_still_requires_spacing_table(layer, width, gap, expect):
    def orient(a, b, c, d):
        return [a, b, c, d] if layer == "M6" else [b, a, d, c]
    a = orient(0, 160 - width, 1000, 160)
    b = orient(0, 160 + gap, 1000, 192 + gap)
    marker = mk("Corner Spacing", orient(200, 160, 210, 160 + gap), layer,
                ["net:a", "net:b"], [(a, "a"), (b, "b")])
    assert T.judge(marker)[0] == expect


@pytest.mark.parametrize("layer", ["M6", "M7"])
@pytest.mark.parametrize("gap,artifact", [(48, False), (71, False), (72, True)])
def test_class_b_staggered_stripe_invariant(layer, gap, artifact):
    def orient(a, b, c, d):
        return [a, b, c, d] if layer == "M6" else [b, a, d, c]
    tiled = [orient(i * 64, i * 32, i * 64 + 768, i * 32 + 32) for i in range(5)]
    redundant = orient(256, 0, 768, 160)
    stub = orient(320, 160 + gap, 640, 192 + gap)
    for stripe in (tiled, tiled[::-1], tiled + [redundant], [redundant]):
        for a, b in ((stripe, [stub]), ([stub], stripe)):
            assert T.table_ok(a, b, layer, 32) == artifact
        marker = mk("Metal Spacing", orient(320, 160, 640, 160 + gap), layer,
                    ["net:a", "net:b"], [(r, "a") for r in stripe] + [(stub, "b")])
        assert T.judge(marker)[0] == ("ARTIFACT-B" if artifact else "REAL-CANDIDATE")


def test_wide_union_keeps_holes_and_is_independent_of_grid_origin():
    # Random small exact grids, compared with brute force 2 x 2 squares.
    import random
    rng = random.Random(588)
    for _ in range(100):
        cells = {(x, y) for x in range(-3, 3) for y in range(-3, 3) if rng.random() < .7}
        rects = [[20*x, 20*y, 20*x+20, 20*y+20] for x, y in cells]
        expected = {(x, y) for x, y in cells if {(x+1, y), (x, y+1), (x+1, y+1)} <= cells}
        observed = {(x, y) for a, b, c, d in T._wide_rectangles(rects)
                    for x in range(a//20, c//20-1) for y in range(b//20, d//20-1)}
        assert observed == expected


# Exact final DRT box and matching DEF rectangles from kv3_hgi_v7,
# ODB 57f831116cf6 / DEF c63f9db52435. Dimensions in nm.
def test_class_b_hgi7_wide_supply_gap():
    reset = "cland_raw_reset_out[0]"
    near = [([6516, 326208, 1488396, 326496], "VDD"),
            ([271621, 326544, 271675, 326576], reset),
            ([271632, 326544, 271720, 326576], reset),
            ([271681, 326544, 271727, 326576], reset)]
    marker = mk("Metal Spacing", [271621, 326496, 271727, 326544],
                "M6", ["net:VDD", "net:" + reset], near)
    assert T.judge(marker)[0] == "REAL-CANDIDATE"
    result = T.classify([marker])
    assert result["class_b"] == 0 and result["real_candidates"] == 1


@pytest.mark.parametrize("layer", ["M6", "M7"])
@pytest.mark.parametrize("width,gap,artifact", [
    (32, 31, False), (32, 32, True), (32, 48, True),
    (33, 48, False), (160, 71, False), (160, 72, True),
    (288, 48, False), (288, 72, True),
])
@pytest.mark.parametrize("run", [40, 106])
def test_class_b_stack13_spacing(layer, width, gap, artifact, run):
    # A 40 nm marker tests the merged-pad shortcut, 106 nm the table path.
    def orient(a, b, c, d):
        return [a, b, c, d] if layer == "M6" else [b, a, d, c]
    for owners in (["net:a", "net:b"], ["net:b", "net:a"]):
        m = mk("Metal Spacing", orient(100, 500, 100 + run, 500 + gap), layer, owners,
               [(orient(0, 500 - width, 1200, 500), "a"),
                (orient(0, 500 + gap, 1200, 532 + gap), "b")])
        assert T.judge(m)[0] == ("ARTIFACT-B" if artifact else "REAL-CANDIDATE")


def test_class_b_upper_metal_uses_merged_width_and_stricter_override():
    # The wide strip is split along its width into two narrow rectangles.
    wide = [[0, 0, 500, 32], [0, 32, 500, 64]]
    slim = [[0, 112, 500, 144]]
    assert not T.table_ok(wide, slim, "M6", 32)
    assert not T.table_ok(wide, [[0, 136, 500, 168]], "M6", 73)
    assert not T.table_ok(wide, [[520, 84, 800, 116]], "M6", 32)


def test_class_b_pad_measured_alone_is_artifact_b():
    v, why = T.judge(mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR), historical=True)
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
    mk("Min Width", A_GAP, "M5", ["net:n1"], []),                                             # narrow shape, no own metal joined
    mk("Corner Spacing", A_GAP, "M5", ["net:n1"], []),                                        # no geometry: never waved through
    mk("Cut Spacing", A_GAP, "V4", ["net:n1"], A_OWN),                                        # cut layer
    mk("Metal Spacing", A_GAP, "V5", ["net:n1"], A_OWN),
    dict(rule="Metal Spacing", box=None, layer=None, srcs=[], near=[]),                       # unreadable
])
def test_everything_else_is_real_never_waved_through(m):
    assert T.judge(m)[0] == "REAL-CANDIDATE"


def test_totals_and_rule_by_rule_split():
    marks = [mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN), mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR),
             mk("Short", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR), mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN[:2])]
    r = T.classify(marks, historical=True)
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


def test_stage1_truth_uses_writable_record_scratch_and_cleans_up(tmp_path, monkeypatch):
    """A container may own the ODB directory. Only the Stage 1 output permits scratch writes."""
    import signoff as S
    import test_signoff_stage1 as T1

    disc = T1._disc(tmp_path, drc=0)
    out = tmp_path / "stage1"
    odb = Path(disc["odb"])
    sha = T.sha256_file(odb)
    calls = []

    def docker(cmd, **kw):
        assert f"{odb.parent}:/d:ro" in cmd
        scratch = Path(next(s[:-3] for s in cmd if s.endswith(":/w")))
        calls.append(scratch)
        assert scratch.parent == out
        assert "read_db /d/6_final.odb" in (scratch / "c.tcl").read_text()
        (scratch / "c.rpt").write_text("")

    def scan(*args):
        return dict(verdict="PASS", shorts=0, odb_sha256=sha, shapes=10)

    monkeypatch.setattr(T.subprocess, "check_call", docker)
    monkeypatch.delenv("OT_STAGE1_DRC_TRUTH", raising=False)
    rec = S.stage1_record(disc, out, scan=scan, pg=T1._pg())
    truth = rec["checks"]["drc_truth"]
    assert truth["count_rule_ok"] is True and truth["odb_sha256"] == sha
    assert len(calls) == 1 and not calls[0].exists()

    def failed(cmd, **kw):
        docker(cmd, **kw)
        raise PermissionError("fixture: cannot write geometry")

    monkeypatch.setattr(T.subprocess, "check_call", failed)
    rec = S.stage1_record(disc, out, scan=scan, pg=T1._pg())
    truth = rec["checks"]["drc_truth"]
    assert truth["verdict"] == "NOT MEASURED" and not truth["count_rule_ok"]
    assert "PermissionError" in truth["error"] and "real_candidates" not in truth
    assert len(calls) == 2 and not calls[1].exists()
    assert list(odb.parent.iterdir()) == [odb]


def test_stage1_preserves_late_short_examples_without_changing_prefix_or_count(tmp_path, monkeypatch):
    import signoff as S
    import test_signoff_stage1 as T1

    marks = [mk("Corner Spacing", B_MARK, "M2", ["obstruction:"], [])] * 21
    marks += [mk("Short", B_MARK, "M5", ["net:n1", "net:n2"], []),
              mk("Short", A_GAP, "M5", ["net:n3"], []),
              mk("Short", A_GAP, "M6", ["net:n4"], [])]
    full = T.classify(marks)
    assert len(full["real_first"]) == 20
    monkeypatch.setattr(T, "run", lambda *a, **k: dict(full, odb_sha256=T1.SHA))
    monkeypatch.setenv("OT_STAGE1_DRC_TRUTH", "1")
    S.stage1_record(T1._disc(tmp_path, drc=0), tmp_path / "s", scan=T1._scan(), pg=T1._pg())
    rec = json.loads((tmp_path / "s/signoff.json").read_text())
    t = rec["checks"]["drc_truth"]
    assert t["real_first"] == full["real_first"][:5]
    assert rec["tier"] == "ROUTED" and not t["count_rule_ok"] and t["real_candidates"] == 24
    assert t["real_rule_layers_omitted"] == 0
    examples = t["real_rule_layer_examples"]
    assert [(r["rule"], r["layer"]) for r in examples] == [("Short", "M5"), ("Short", "M6"), ("Corner Spacing", "M2")]
    assert examples[0]["box"] == B_MARK and examples[0]["nets"] == ["n1", "n2"]


def test_bounded_real_examples_prioritize_shorts_and_exclude_artifacts():
    marks = [mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN)]
    marks += [mk("Corner Spacing", A_GAP, "M%d" % n, ["obstruction:"], []) for n in range(35)]
    marks += [mk("Short", B_MARK, "M5", ["net:n1", "net:n2"], [])]
    t = T.classify(marks)
    examples = t["real_rule_layer_examples"]
    assert len(examples) == 32 and t["real_rule_layers_omitted"] == 4
    assert examples[0]["rule"] == "Short"
    assert all(r["verdict"] == "REAL-CANDIDATE" for r in examples)
    assert t["class_a"] == 1 and t["real_candidates"] == 36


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


# ---- DRC-TRUTH classify.py v2: every case is a real marker site (wing, flat h9r1 pv387d6579, repaired pv11dcdcd2) or a planted twin
def S(box, kind, owner):
    return dict(box=box, kind=kind, owner=owner)


def M(rule, layer, box, srcs, near):
    return dict(rule=rule, layer=layer, box=box, srcs=srcs, near=near)

CASES = [
 # A: gap between two via pads of one net, filled by its own wire (wing net455 M5)
 ("ARTIFACT-A", M("Lef58EolKeepOut", "M5", [496764, 95355, 496788, 95377], ["net:n455"], [S([496764, 95301, 496788, 95355], "via", "n455"), S([496764, 95316, 496788, 95412], "wire", "n455"), S([496764, 95377, 496788, 95423], "via", "n455")])),
 # A twin: wire removed -> the gap is real
 ("REAL-CANDIDATE", M("Lef58EolKeepOut", "M5", [496764, 95355, 496788, 95377], ["net:n455"], [S([496764, 95301, 496788, 95355], "via", "n455"), S([496764, 95377, 496788, 95423], "via", "n455")])),
 # B: 40 nm VIA34 pad on its own long wire, neighbour track at 24 nm (wing net105/net186)
 ("ARTIFACT-B", M("Metal Spacing", "M4", [496717, 86004, 496757, 86028], ["net:a", "net:b"], [S([494328, 85980, 498420, 86004], "wire", "a"), S([496284, 86028, 496749, 86052], "wire", "b"), S([496717, 86028, 496757, 86052], "via", "b")])),
 # B twin: the pad has no wire -> real 40 nm run at 24 nm
 ("REAL-CANDIDATE", M("Metal Spacing", "M4", [496717, 86004, 496757, 86028], ["net:a", "net:b"], [S([494328, 85980, 498420, 86004], "wire", "a"), S([496717, 86028, 496757, 86052], "via", "b")])),
 # B diagonal: pad corner against a neighbour whose merged column runs alongside (flat387 clock nets M5)
 ("ARTIFACT-B", M("Metal Spacing", "M5", [1354596, 434879, 1354620, 434885], ["net:c4", "net:c5"], [S([1354572, 434885, 1354596, 434939], "via", "c4"), S([1354572, 434900, 1354596, 434964], "wire", "c4"), S([1354572, 434929, 1354596, 434975], "via", "c4"), S([1354620, 434833, 1354644, 434879], "via", "c5"), S([1354620, 434844, 1354644, 435052], "wire", "c5")])),
 # C: pad corner that is on the long edge of its own wire (flat387 M2)
 ("ARTIFACT-C", M("Corner Spacing", "M2", [117023, 17946, 117031, 17964], ["net:p", "net:q"], [S([97452, 17964, 117054, 17982], "wire", "p"), S([117031, 17964, 117059, 17982], "via", "p"), S([115092, 17928, 117018, 17946], "wire", "q"), S([116995, 17928, 117023, 17946], "via", "q")])),
 # C twin: two true tips on adjacent M4 tracks 32 nm apart = deck M4.S.3 (pv11 net117234 / net117272)
 ("REAL-CANDIDATE", M("Corner Spacing", "M4", [302321, 173556, 302353, 173580], ["net:p", "net:q"], [S([301353, 173580, 302313, 173604], "wire", "p"), S([302281, 173580, 302321, 173604], "via", "p"), S([302353, 173532, 302393, 173556], "via", "q"), S([302361, 173532, 308388, 173556], "wire", "q")])),
 # corner marker naming an instance: never waved (pv11 DFF RESETN pin against the cell's own obstruction)
 ("REAL-CANDIDATE", M("Corner Spacing", "M2", [599064, 53856, 599071, 53874], ["net:n", "inst:ff"], [S([598844, 53838, 599279, 53856], "ipin", "ff/RESETN(DFF) net=n"), S([599071, 53838, 599099, 53856], "via", "n"), S([598387, 53874, 599064, 53892], "obs", "OBS:ff(DFF)")])),
 # D: 9 nm extension patch on a via pad (flat387 net105419 M3); the marker box is the patch
 ("ARTIFACT-D", M("Min Width", "M3", [656136, 109715, 656154, 109724], ["net:n"], [S([656136, 109647, 656154, 109710], "wire", "n"), S([656136, 109687, 656154, 109715], "via", "n")])),
 # D twin: narrow shape with no own metal joined
 ("REAL-CANDIDATE", M("Min Width", "M3", [656136, 109720, 656154, 109729], ["net:n"], [S([656136, 109647, 656154, 109710], "wire", "n"), S([656136, 109687, 656154, 109715], "via", "n")])),
 # short on the net's own macro pin under a blanket obstruction: never waved (pv387 u_e8)
 ("REAL-CANDIDATE", M("Short", "M5", [588492, 1157637, 588516, 1157691], ["inst:u_e8", "net:n"], [S([518508, 959052, 635148, 1157772], "obs", "OBS:u_e8(m)"), S([588492, 1157580, 588516, 1157772], "ipin", "u_e8/xb(m) net=n"), S([588492, 1157637, 588516, 1157691], "via", "n")])),
]
# E needs its class-D patch in the same report (flat387: Min Width patch + keep-out drawn from the patch side); M4 twin stays real
E_SET = [M("Min Width", "M3", [524412, 21929, 524430, 21944], ["net:b"], [S([524412, 21402, 524430, 21924], "wire", "b"), S([524412, 21901, 524430, 21929], "via", "b")]),
         M("Lef58EolKeepOut", "M3", [524394, 21943, 524412, 21943], ["net:a", "net:b"], [S([524376, 21943, 524394, 21977], "via", "a"), S([524376, 21951, 524394, 23004], "wire", "a"), S([524412, 21402, 524430, 21924], "wire", "b"), S([524412, 21901, 524430, 21929], "via", "b")]),
         M("Min Width", "M4", [1187028, 579084, 1187041, 579108], ["net:d"], [S([1187041, 579084, 1187087, 579108], "via", "d"), S([1187052, 579084, 1199865, 579108], "wire", "d")]),
         M("Lef58EolKeepOut", "M4", [1187029, 579108, 1187029, 579132], ["net:c", "net:d"], [S([1186945, 579132, 1186991, 579156], "via", "c"), S([1187041, 579084, 1187087, 579108], "via", "d"), S([1187052, 579084, 1199865, 579108], "wire", "d")])]
E_WANT = ["ARTIFACT-D", "ARTIFACT-E", "ARTIFACT-D", "REAL-CANDIDATE"]


@pytest.mark.parametrize("want, m", CASES)
def test_real_site_and_planted_twin(want, m):
    got = T.classify([m], historical=True)
    key = {"ARTIFACT-A": "class_a", "ARTIFACT-B": "class_b", "ARTIFACT-C": "class_c", "ARTIFACT-D": "class_d", "ARTIFACT-E": "class_e"}.get(want)
    if want == "REAL-CANDIDATE":
        assert got["real_candidates"] == 1, got["by_rule"]
    else:
        assert got[key] == 1 and got["real_candidates"] == 0, got["by_rule"]


def test_e_needs_its_class_d_patch_and_never_above_m3():
    got = T.classify(E_SET)
    assert got["real_rule_layer_examples"] == got["real_first"]
    assert [got["class_d"], got["class_e"], got["real_candidates"]] == [2, 1, 1]      # D, E, and the M4 twin stays real
    alone = T.classify([E_SET[1]])                                                   # without the patch in the report: real
    assert alone["class_e"] == 0 and alone["real_candidates"] == 1


def test_def_rect_patches_are_read_with_their_path_point():
    import drc_truth_def as D
    net = "- n1 ( u0 A ) + ROUTED M3 ( 100 200 ) ( 100 * ) RECT ( -9 0 9 5 ) VIA23 NEW M4 ( 50 60 ) ( * 90 ) VIA34 RECT ( -12 -5 12 5 ) ;"
    assert D.parse_net(net) == [("M3", [91, 200, 109, 205]), ("M4", [38, 85, 62, 95])]
    lines = ["VERSION 5.8 ;", "NETS 2 ;", net, "- n2 ( u0 B ) + ROUTED M2 ( 0 0 ) ( 10 0 ) ;", "END NETS"]
    assert D.parse_def_rects(lines, lambda layer, box: layer == "M3") == [("M3", [91, 200, 109, 205], "n1")]
    assert D.parse_def_rects(["NETS 1 ;", "END NETS"], lambda *a: True) == []


# ---- two-net Lef58EolKeepOut on M4-M7 (HEAD-DRC-REPAIR 12-16): measured on the counted databases hd_turn_b 4acee67e5567, hd_host_e 3bc2808210f1, qfd_tile_nk_a0c 5a5bf603105a:
# 21 of 21 such markers (M4-M6) have a merged-metal EOL edge whose keep-out window holds other-net metal; none is an artifact.  The rule only names the geometry
# (CONFIRMED) or refuses (UNJUDGED); the verdict stays REAL-CANDIDATE either way.
EOL_M6 = M("Lef58EolKeepOut", "M6", [7247, 556592, 7249, 556624], ["net:a", "net:b"],        # hd_turn_b net5236 / net8366: a's via pad ends at x 7247, b's pad starts at 7249 one track below (gap 32 < side 32.25)
           [S([5904, 556560, 7288, 556592], "wire", "b"), S([6160, 556688, 7336, 556720], "wire", "c"), S([6200, 556624, 7240, 556656], "wire", "a"),
            S([7201, 556624, 7247, 556656], "via", "a"), S([7249, 556560, 7295, 556592], "via", "b"), S([7297, 556688, 7343, 556720], "via", "c")])
EOL_M5 = M("Lef58EolKeepOut", "M5", [182520, 381045, 182544, 381045], ["net:a", "net:b"],   # qfd_tile_nk_a0c, a vertical layer (the geometry is transposed)
           [S([182496, 381045, 182520, 381099], "via", "a"), S([182496, 381060, 182520, 381276], "wire", "a"), S([182544, 380947, 182568, 380988], "rect", "b"),
            S([182544, 380965, 182568, 381011], "via", "b"), S([182544, 380976, 182568, 381020], "wire", "b"), S([182544, 380981, 182568, 381035], "via", "b"),
            S([182544, 381035, 182568, 381046], "rect", "b"), S([182592, 381045, 182616, 381061], "rect", "c")])


def _shift(m, owner, dy):
    n = dict(m)
    n["near"] = [dict(s, box=[s["box"][0], s["box"][1] + dy, s["box"][2], s["box"][3] + dy]) if s["owner"] == owner else s for s in m["near"]]
    return n


def _mirror(m):          # the same site seen in a mirrored die: the EOL edge becomes a LEFT edge
    n = dict(m, box=[-m["box"][2], m["box"][1], -m["box"][0], m["box"][3]])
    n["near"] = [dict(s, box=[-s["box"][2], s["box"][1], -s["box"][0], s["box"][3]]) for s in m["near"]]
    return n


@pytest.mark.parametrize("m", [EOL_M6, EOL_M5, _mirror(EOL_M6)])
def test_m4_m7_two_net_eol_is_confirmed_on_the_real_markers_and_stays_real(m):
    got = T.classify([m])
    assert got["real_candidates"] == 1 and got["eol_m4_m7_confirmed"] == 1 and got["eol_m4_m7_unjudged"] == 0
    assert got["class_a"] == got["class_b"] == got["class_c"] == got["class_d"] == got["class_e"] == 0
    assert "CONFIRMED" in T.judge(m)[1]


def test_m6_blocker_moved_out_of_the_window_is_not_confirmed():
    far = _shift(_shift(EOL_M6, "b", -2), "c", 2)     # b and the track above (c) moved 2 nm away: the gaps of 34 nm are outside the 32.25 nm side extension -> nothing in the window
    v, why = T.judge(far)
    assert v == "REAL-CANDIDATE" and "UNJUDGED" in why and "CONFIRMED" not in why
    assert T.classify([far])["eol_m4_m7_unjudged"] == 1


def test_a_blocker_that_only_touches_the_window_or_sits_at_another_edge_is_not_confirmed():
    far = _shift(_shift(EOL_M6, "b", -100), "c", 100)             # nothing near the marker ...
    touch = dict(far, near=far["near"] + [S([7295, 556600, 7341, 556660], "wire", "d")])     # ... a shape that only touches the window edge x = 7295 (7247 + 48)
    other_edge = dict(far, near=far["near"] + [S([6200, 556600, 6240, 556620], "wire", "d")])     # ... a shape in the window of net a's OTHER end (x 6200), not the marker's
    for m in (far, touch, other_edge):
        assert T.eol_keepout_check(m)[0] == "UNJUDGED", T.eol_keepout_check(m)


@pytest.mark.parametrize("m", [
    dict(EOL_M6, near=[]),                                                         # no geometry dump
    dict(EOL_M6, near=[s for s in EOL_M6["near"] if s["owner"] != "b"]),           # a net of the marker has no shape
    dict(EOL_M6, srcs=["net:a", "net:b", "inst:u1"]),                              # an instance source: never judged here
    dict(EOL_M6, srcs=["net:a"]),                                                  # one net
    dict(EOL_M6, layer="M8"),                                                      # layer without a rule here
])
def test_the_eol_rule_refuses_when_it_cannot_decide(m):
    v, why = T.judge(m)
    assert v == "REAL-CANDIDATE" and "CONFIRMED" not in why
    assert T.eol_keepout_check(m)[0] == "UNJUDGED"


# dsdv_eng_rr_e M6. The return wire above the via belongs to the same net but
# is disjoint from the via's right edge. The 32 nm gap to the other net falls
# inside the 32.25 nm keep-out. Reflecting the clip exercises left edges too.
_RETURN = r"u_win.u_map.g_sel\[3\].u_b/net17303"
EOL_RETURN = mk("Lef58EolKeepOut", [78755, 229408, 78757, 229440], "M6",
                ["net:net15673", "net:" + _RETURN], [
                    ([78044, 229440, 78796, 229472], "net15673"),
                    ([78764, 229440, 81484, 229472], "net15673"),
                    ([78757, 229440, 78803, 229472], "net15673"),
                    ([75116, 229376, 78748, 229408], _RETURN),
                    ([78709, 229376, 78755, 229408], _RETURN),
                    ([78716, 229504, 86092, 229536], _RETURN),
                    ([78709, 229504, 78755, 229536], _RETURN),
                ])


@pytest.mark.parametrize("m", [EOL_RETURN, _mirror(EOL_RETURN)])
def test_disjoint_return_leaves_eol_exposed(m):
    for shapes in (m["near"], list(reversed(m["near"]))):
        clip = dict(m, near=shapes)
        verdict, why = T.judge(clip)
        assert verdict == "REAL-CANDIDATE"
        assert "CONFIRMED" in why and "net15673" in why and _RETURN in why
        result = T.classify([clip])
        assert result["real_candidates"] == result["eol_m4_m7_confirmed"] == 1
        assert result["eol_m4_m7_unjudged"] == 0


@pytest.mark.parametrize("lo, hi, expected", [
    (11, 13, [(0, 10)]), (10, 13, [(0, 10)]), (-3, 0, [(0, 10)]),
    (-3, 3, [(3, 10)]), (7, 10, [(0, 7)]), (4, 6, [(0, 4), (6, 10)]),
    (0, 10, []),
])
def test_cover_stops_at_edge_end(lo, hi, expected):
    rectangles = [(0, 0, 3, 10), (3, lo, 5, hi), (3, 15, 5, 16)]
    got = [(a, b) for x, a, b in T._exposed(rectangles, True) if x == 3]
    assert got == expected


def test_exposed_matches_union_of_integer_cells():
    import random

    rng = random.Random(8108)
    for _ in range(500):
        rects = []
        cells = set()
        for _ in range(rng.randrange(1, 10)):
            x, u = sorted(rng.sample(range(-5, 7), 2))
            y, v = sorted(rng.sample(range(-5, 7), 2))
            rects.append((x, y, u, v))
            cells.update((i, j) for i in range(x, u) for j in range(y, v))
        for right in (False, True):
            step = 1 if right else -1
            edges = {(x + int(right), y) for x, y in cells if (x + step, y) not in cells}
            expected = []
            for x, y in sorted(edges):
                if (x, y - 1) in edges:
                    continue
                end = y + 1
                while (x, end) in edges:
                    end += 1
                expected.append((x, y, end))
            assert sorted(T._exposed(rects, right)) == expected
            assert sorted(T._exposed(rects[::-1], right)) == expected


@pytest.mark.parametrize("tech", [False, True], ids=["def-via", "tech-via"])
def test_special_wire_via_supplies_actual_pad_and_cut_geometry(tmp_path, monkeypatch, tech):
    """A 14 by 30 nm M4 corner gap to a supply via remains a real candidate."""
    import runpy
    from types import SimpleNamespace as Obj

    def box(layer, x1, y1, x2, y2):
        return Obj(xMin=lambda: x1, yMin=lambda: y1, xMax=lambda: x2, yMax=lambda: y2,
                   getTechLayer=lambda: Obj(getName=lambda: layer))

    # The M5 pad is wider than the M4 pad. Treating the envelope as M4
    # would erase the actual M4 corner. Neither cut covers the via center.
    shapes = [box("M4", -52, -12, 52, 12), box("M5", -60, -23, 60, 23),
              box("V4", -41, -12, -17, 12), box("V4", 17, -12, 41, 12)]
    via = Obj(getBoxes=lambda: shapes)
    pad = box(None, 10836, 116887, 10956, 116933)
    pad.isVia = lambda: True
    pad.getViaXY = lambda: [10896, 116910]
    pad.getTechVia = lambda: via if tech else None
    pad.getBlockVia = lambda: None if tech else via
    far = box(None, 30000, 30000, 30120, 30046)
    far.isVia = lambda: True  # No via lookup should be needed outside all windows.
    data = box("M4", 10962, 116844, 11581, 116868)
    data.isVia = lambda: False

    def net(owner, boxes):
        return Obj(getWire=lambda: None, getName=lambda: owner,
                   getSWires=lambda: [Obj(getWires=lambda: boxes)])

    block = Obj(getNets=lambda: [net("VDD", [pad, far]), net("data", [data])],
                getBTerms=lambda: [], getInsts=lambda: [])
    db = Obj(getChip=lambda: Obj(getBlock=lambda: block))
    monkeypatch.setitem(sys.modules, "odb", Obj(dbDatabase=Obj(create=lambda: db), read_db=lambda *_: None))
    report, out = tmp_path / "markers.rpt", tmp_path / "geo.json"
    report.write_text(
        "violation type: Corner Spacing\n    srcs: net:VDD net:data\n"
        "    bbox = (10.948, 116.868) - (10.962, 116.898) on Layer M4\n"
        "violation type: Short\n    srcs: net:VDD net:data\n"
        "    bbox = (10.855, 116.898) - (10.879, 116.922) on Layer V4\n"
        "violation type: Short\n    srcs: net:VDD net:data\n"
        "    bbox = (10.895, 116.900) - (10.897, 116.902) on Layer V4\n"
    )
    for key, value in dict(ODB="fake.odb", RPT=report, OUT=out, GEO_DEF=0, HALO=0).items():
        monkeypatch.setenv(key, str(value))
    runpy.run_path(str(Path(__file__).with_name("drc_truth_geo.py")))
    corner, cut, center = json.loads(out.read_text())
    assert corner["near"] == [
        dict(box=[10844, 116898, 10948, 116922], kind="via", owner="VDD"),
        dict(box=[10962, 116844, 11581, 116868], kind="swire", owner="data"),
    ]
    assert T.judge(corner) == ("REAL-CANDIDATE", "true corner to corner dx 14 dy 30")
    assert cut["near"] == [dict(box=[10855, 116898, 10879, 116922], kind="via", owner="VDD")]
    assert center["near"] == []
    assert T.judge(cut)[0] == T.judge(center)[0] == "REAL-CANDIDATE"


def _measured(layer, prl=False):
    narrow = [25, 25, 24, 24, 24] if prl else [24] * 5
    return dict(layer=layer, dbu=1000, widths=[24, 25, 26, 120], runs=[20, 43, 44, 106, 1632],
                spacing=[narrow[:], narrow[:], [72] * 5, [72] * 5])


@pytest.mark.parametrize("layer", ["M4", "M5"])
@pytest.mark.parametrize("prl", [True, False])
@pytest.mark.parametrize("gap,width,legal", [(48, 120, False), (24, 120, False), (72, 120, True),
                                             (24, 24, True), (48, 25, True), (48, 26, False)])
@pytest.mark.parametrize("rule,run", [("Metal Spacing", 1656), ("Metal Spacing", 40), ("Corner Spacing", 10)])
def test_measured_width_row(layer, prl, gap, width, legal, rule, run):
    # OpenROAD reports (2508,1044)-(4164,1068) between the 120 nm supply
    # stripe and 24 nm wire. Transpose to test the M5 preferred direction.
    def orient(a, b, c, d):
        return [a, b, c, d] if layer == "M4" else [b, a, d, c]
    rail = orient(2120, 1068 - gap - width, 4552, 1068 - gap)
    wire = orient(2508, 1068, 4164, 1092)
    left = 3000 if rule == "Corner Spacing" else 2508
    m = mk(rule, orient(left, 1068 - gap, left + run, 1068), layer,
           ["net:VDD", "net:signal"], [(rail, "VDD"), (wire, "signal")])
    m["spacing_probe"] = _measured(layer, prl)
    result = T.classify([m])
    assert result["spacing_probes"] == {layer: m["spacing_probe"]}
    assert result["real_candidates"] == int(not legal)


@pytest.mark.parametrize("layer", ["M4", "M5"])
def test_measured_stagger_diagonal_and_partial_probe(layer):
    def marker(gap):
        # A full-width 120 nm by 120 nm common region exists in the staggered union.
        near = [([i*4, i*24, i*4+160, i*24+24], "a") for i in range(5)]
        near += [([176+gap, 120+gap, 376+gap, 144+gap], "b")]
        return mk("Metal Spacing", [176, 120, 176+gap, 120+gap], layer, ["net:a", "net:b"], near)
    m = marker(30)
    assert T.judge(m, historical=True)[0] == "ARTIFACT-B"
    assert T.judge(m)[0] == "REAL-CANDIDATE"
    m["spacing_probe"] = _measured(layer)
    assert T.judge(m)[0] == "REAL-CANDIDATE"
    m = marker(60)
    valid = _measured(layer)
    m["spacing_probe"] = valid
    assert T.judge(m)[0] == "ARTIFACT-B"
    for bad in (None, {}, dict(valid, layer="M3"), dict(valid, dbu=2000), dict(valid, runs=[20]),
                dict(valid, spacing=[[24]*5]*4), dict(valid, dbu=1000.0)):
        m["spacing_probe"] = bad
        assert T.judge(m)[0] == T.judge(m, historical=True)[0] == "REAL-CANDIDATE"
    with pytest.raises(ValueError, match="inconsistent"):
        T.classify([dict(m, spacing_probe=valid), dict(m, spacing_probe=_measured(layer, True))])


@pytest.mark.parametrize("bad", [False, True])
def test_fresh_truth_cannot_drop_or_unprofile_m4_marker(tmp_path, monkeypatch, bad):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    text = ("violation type: Metal Spacing\n srcs: net:n1 net:n2\n"
            " bbox = (0.1000, 1.0000) - (0.1400, 1.0240) on Layer M4\n")
    m = mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR)

    def docker(cmd, **kwargs):
        scratch = Path(next(s[:-3] for s in cmd if s.endswith(":/w")))
        if "-python" in cmd:
            (scratch / "geo.json").write_text(json.dumps([] if bad else [m]))
        else:
            (scratch / "c.rpt").write_text(text)
    monkeypatch.setattr(T.subprocess, "check_call", docker)
    if bad:
        with pytest.raises(ValueError, match="raw DRC markers"):
            T.run(odb)
    else:
        assert T.run(odb)["real_candidates"] == 1


@pytest.mark.parametrize("layer", ["M4", "M5"])
@pytest.mark.parametrize("run,gap", [(32, 24), (43, 24), (44, 24), (32, 25)])
@pytest.mark.parametrize("prl", [True, False])
def test_measured_noncorner_checks_short_prl(layer, run, gap, prl):
    def orient(a, b, c, d):
        return [a, b, c, d] if layer == "M4" else [b, a, d, c]
    a = orient(0, 0, 108, 24)
    b = orient(108-run, 24+gap, 208, 48+gap)
    m = mk("Corner Spacing", orient(80, 24, 100, 24+gap), layer,
           ["net:a", "net:b"], [(a, "a"), (b, "b")])
    m["spacing_probe"] = _measured(layer, prl)
    expect = "REAL-CANDIDATE" if prl and run < 44 and gap < 25 else "ARTIFACT-C"
    assert T.judge(m)[0] == expect
    assert T.judge(m, need=30)[0] == "REAL-CANDIDATE"


def test_measured_diagonal_respects_stricter_minimum():
    a = [0, 0, 108, 24]
    b = [128, 44, 208, 68]
    m = mk("Metal Spacing", [108, 24, 128, 44], "M4",
           ["net:a", "net:b"], [(a, "a"), (b, "b")])
    m["spacing_probe"] = _measured("M4", True)
    assert T.judge(m)[0] == "ARTIFACT-B"
    assert T.judge(m, need=30)[0] == "REAL-CANDIDATE"


# ---- load-box passes (QC-DRC-CLASS + SEAM-REVIEW 12-22): default off; dismiss only what a pass with distant lines does not report ----
LB_DATA = Path(__file__).resolve().parent / "testdata" / "drc_truth_load_box"
G1 = (0, 570, 0, 570)                 # lines at 1990 / 2000 modulo 3990
G2 = (1995, 570, 1995, 570)           # origin moved by half a window: lines at 3985 / 3995 modulo 3990
G3 = (997, 570, 997, 570)             # origin moved by a quarter window


def lbm(rule, layer, box):
    return dict(rule=rule, layer=layer, box=list(box), srcs=["net:a", "net:b"], near=[])


ON_LINE = [2003, 1200, 2003, 1218]    # 3 nm from the x line 2000 of G1, 1195 nm from the nearest line of G2
OFF_LINE = [1000, 1200, 1000, 1218]   # 772 nm from the lines of G1, 995 nm from those of G2


def test_load_box_lines_are_window_edge_plus_minus_2000():
    assert T.load_box_dist([2000, 500, 2010, 520], G1) == 0 and T.load_box_dist([1985, 500, 1988, 520], G1) == 2
    assert T.load_box_dist([7975, 1200, 7985, 1218], G1) == 772                       # the window edge (7980) itself is NOT a line
    assert T.load_box_dist(ON_LINE, G2) >= T.LB_CLEAR and T.load_box_dist(ON_LINE, G1) == 3
    assert T.parse_grid("[INFO DRT-0176] GCELLGRID X 0 DO 560 STEP 570 ;\n[INFO DRT-0177] GCELLGRID Y 1995 DO 559 STEP 570 ;") == (0, 570, 1995, 570)
    assert T.parse_grid("no grid here") is None


def test_marker_on_a_line_absent_in_the_moved_pass_is_artefact_and_every_variation_stays_real():
    m = lbm("Lef58EolKeepOut", "M2", ON_LINE)
    k = ("Lef58EolKeepOut", "M2", tuple(ON_LINE))
    assert T.load_box_judge([(G1, [m]), (G2, [])])[0][k][0] == "ARTEFACT"
    assert T.load_box_judge([(G1, [m])])[0][k][0] == "UNDECIDED"                                  # one pass proves nothing
    assert T.load_box_judge([(G1, [m]), (G2, [m])])[0][k][0] == "REAL"                            # reported with full context
    near = lbm("Metal Spacing", "M2", [2050, 1200, 2060, 1218])                                   # another marker 47 nm away in pass 2
    assert T.load_box_judge([(G1, [m]), (G2, [near])])[0][k][0] == "UNDECIDED"                    # the spot is not clean there: not dismissed
    other_layer = lbm("Metal Spacing", "M3", [2050, 1200, 2060, 1218])
    assert T.load_box_judge([(G1, [m]), (G2, [other_layer])])[0][k][0] == "ARTEFACT"              # only the same layer counts as "there"
    off = lbm("Lef58EolKeepOut", "M2", OFF_LINE)
    v, anomalies = T.load_box_judge([(G1, [off]), (G2, [off])])
    assert v[("Lef58EolKeepOut", "M2", tuple(OFF_LINE))][0] == "REAL" and not anomalies


def test_a_marker_with_full_context_missing_in_another_pass_is_an_anomaly():
    off = lbm("Metal Spacing", "M4", OFF_LINE)
    assert len(T.load_box_judge([(G1, [off]), (G2, [])])[1]) == 1                                 # hidden in pass 2: stop
    assert T.load_box_dist(off["box"], G1) > T.LB_TOL and T.load_box_dist(off["box"], G2) > T.LB_TOL
    assert len(T.load_box_judge([(G1, []), (G2, [off])])[1]) == 1                                 # hidden in pass 1: stop
    assert not T.load_box_judge([(G1, [off]), (G2, [off])])[1]


def test_spot_near_lines_of_both_passes_needs_the_third_pass():
    box = [2003, 3990, 2003, 4008]                                                               # x line of G1, y line of G2 (3985 / 3995)
    assert T.load_box_dist(box, G1) <= T.LB_TOL and T.load_box_dist(box, G2) < T.LB_CLEAR
    m = lbm("Lef58EolKeepOut", "M3", box)
    k = ("Lef58EolKeepOut", "M3", tuple(box))
    assert T.load_box_judge([(G1, [m]), (G2, [])])[0][k][0] == "UNDECIDED"
    assert T.load_box_dist(box, G3) >= T.LB_CLEAR
    assert T.load_box_judge([(G1, [m]), (G2, []), (G3, [])])[0][k][0] == "ARTEFACT"


def test_thick_layers_need_1100_nm_clearance_for_spacing_but_not_for_one_shape_rules():
    box = list(ON_LINE)
    g_mid = (500, 570, 500, 570)                                                                  # lines at 2500 / 2490: 487 nm from the spot
    assert T.LB_CLEAR <= T.load_box_dist(box, g_mid) < T.LB_CLEAR_HI
    sp = lbm("Metal Spacing", "M8", box)
    assert T.load_box_judge([(G1, [sp]), (g_mid, [])])[0][("Metal Spacing", "M8", tuple(box))][0] == "UNDECIDED"
    assert T.load_box_judge([(G1, [sp]), (G2, [])])[0][("Metal Spacing", "M8", tuple(box))][0] == "ARTEFACT"     # 1195 nm >= 1100
    ms = lbm("Min Step", "M8", box)
    assert T.load_box_judge([(G1, [ms]), (g_mid, [])])[0][("Min Step", "M8", tuple(box))][0] == "ARTEFACT"
    m7 = lbm("Metal Spacing", "M7", box)
    assert T.load_box_judge([(G1, [m7]), (g_mid, [])])[0][("Metal Spacing", "M7", tuple(box))][0] == "ARTEFACT"


@pytest.mark.parametrize("rule", ["Min Cut", "MinCut", "Lef58MinCut", "min-cut", "Minimum Cut"])
def test_min_cut_is_never_dismissed(rule):
    m = lbm(rule, "V8", ON_LINE)
    assert T.load_box_judge([(G1, [m]), (G2, [])])[0][(rule, "V8", tuple(ON_LINE))][0] == "NEVER"


@pytest.mark.parametrize("length,want", [(1000, "ARTEFACT"), (1001, "NEVER")])
def test_a_box_longer_than_1000_nm_is_never_dismissed(length, want):
    # a long box crosses load-box lines in every pass: it stays real whatever the passes say
    x0, y0 = ON_LINE[0], ON_LINE[1]
    box = [x0, y0, x0 + 20, y0 + length]
    m = lbm("Metal Spacing", "M4", box)
    v = T.load_box_judge([(G1, [m]), (G2, [])])[0][("Metal Spacing", "M4", tuple(box))][0]
    assert v == want


def _plant():
    marks = T.parse_report((LB_DATA / "plant_full570.rpt").read_text())
    meta = json.loads((LB_DATA / "plant.json").read_text())
    return marks, meta


def test_planted_violations_on_and_beside_the_lines_are_never_dismissed():
    """180 planted true violations (5 kinds x M2..M7 x 6 positions, 68 of them on or 30 nm beside a load-box line of grid 570), reports of the
    real checker on grid 570 and on grid 650 (identical): not one of their markers may become ARTEFACT, with two or with three passes"""
    marks, meta = _plant()
    assert len(marks) == 444 and len(meta) == 180
    assert T.parse_report((LB_DATA / "plant_full650.rpt").read_text()) == marks
    on_line = [m for m in marks if T.load_box_dist(m["box"], G1) <= T.LB_TOL]
    assert len(on_line) >= 100                                                                    # the hard cases are really in the set
    for passes in ([(G1, marks), ((0, 650, 0, 650), marks)], [(G1, marks), (G2, marks), (G3, marks)]):
        verdicts, anomalies = T.load_box_judge(passes)
        assert not anomalies
        assert collections_counter(v for v, _ in verdicts.values()).get("ARTEFACT", 0) == 0
        assert all(v == "REAL" for v, _ in verdicts.values()) or passes[1][0][1] == 650


def collections_counter(it):
    out = {}
    for x in it:
        out[x] = out.get(x, 0) + 1
    return out


def test_a_planted_violation_that_one_pass_loses_stops_the_run():
    marks, _ = _plant()
    victim = next(m for m in marks if T.load_box_dist(m["box"], G1) > T.LB_TOL)
    assert T.load_box_judge([(G1, marks), (G2, [m for m in marks if m is not victim])])[1]


SHAPES = "[INFO DRT-0033] M4 shape region query size = 746278.\n[INFO DRT-0033] V4 shape region query size = 12.\n"


def _fake_docker(tmp_path, reports, geo, calls, shapes=None, grids=None, windows=None, nowindone=False):
    """reports: {'c': text of pass 1, 'lb_<x0>_<y0>': text of a moved pass}; the log of every check names its grid"""
    def docker(cmd, **kwargs):
        scratch = Path(next(s[:-3] for s in cmd if s.endswith(":/w")))
        calls.append(cmd)
        if "-python" in cmd and any(s.endswith("drc_truth_geo.py") for s in cmd):
            (scratch / "geo.json").write_text(json.dumps(geo))
        elif "-python" in cmd:
            env = dict(s.split("=", 1) for s in cmd if "=" in s and s.split("=", 1)[0] in ("OUT", "X0", "SX", "Y0", "SY"))
            (scratch / Path(env["OUT"]).name).write_bytes(b"copy")
        elif Path(cmd[-1]).stem == "win":
            boxes = [tuple(int(v) for v in re.search(r"-box \{(.*?)\}", ln).group(1).split()) for ln in (scratch / "win.tcl").read_text().splitlines() if "-box" in ln]
            for i, wb in enumerate(boxes):
                text = "".join("violation type: %s\n srcs: net:a net:b\n bbox = (%.4f, %.4f) - (%.4f, %.4f) on Layer %s\n" % (r, b[0] / 1000, b[1] / 1000, b[2] / 1000, b[3] / 1000, ly)
                               for r, ly, b in (windows or []) if b[0] <= wb[2] and b[2] >= wb[0] and b[1] <= wb[3] and b[3] >= wb[1])
                (scratch / ("win_%d.rpt" % i)).write_text(text)
            kwargs["stdout"].write("WINDONE\n" if not nowindone else "")
        else:
            name = Path(cmd[-1]).stem
            (scratch / (name + ".rpt")).write_text(reports[name])
            x0, y0 = (0, 0) if name == "c" else map(int, name.split("_")[1:])
            if kwargs.get("stdout") not in (None, T.subprocess.DEVNULL):
                x0, y0 = (grids or {}).get(name, (x0, y0))
                kwargs["stdout"].write("[INFO DRT-0176] GCELLGRID X %d DO 560 STEP 570 ;\n[INFO DRT-0177] GCELLGRID Y %d DO 560 STEP 570 ;\n" % (x0, y0))
                kwargs["stdout"].write((shapes or {}).get(name, SHAPES))
    return docker


LB_RPT = ("violation type: Lef58EolKeepOut\n srcs: net:n1 net:n2\n bbox = (2.0030, 9.0000) - (2.0030, 9.0180) on Layer M4\n")
LB_GEO = [dict(rule="Lef58EolKeepOut", srcs=["net:n1", "net:n2"], box=[2003, 9000, 2003, 9018], layer="M4", near=[])]


def test_switch_off_is_the_default_and_changes_nothing(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    calls = []
    monkeypatch.delenv(T.LOAD_BOX_ENV, raising=False)
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, dict(c=LB_RPT), LB_GEO, calls))
    r = T.run(odb)
    assert r["real_candidates"] == 1 and "load_box" not in r and "class_l" not in r and len(calls) == 2
    for off in ("0", "", "true", "yes"):                                                          # only the exact value "1" switches it on
        monkeypatch.setenv(T.LOAD_BOX_ENV, off)
        assert "load_box" not in T.run(odb)
    assert T.main(["--odb", str(odb)]) == 1


# a marker A near a load-box line of pass 1, and a known marker K away from every line of both passes, 98 um away (the clean place lies between)
A_RPT = "violation type: Lef58EolKeepOut\n srcs: net:n1 net:n2\n bbox = (2.0030, 9.0000) - (2.0030, 9.0180) on Layer M4\n"
K_RPT = "violation type: Lef58EolKeepOut\n srcs: net:n3 net:n4\n bbox = (100.0000, 100.0000) - (100.0100, 100.0180) on Layer M4\n"
A_BOX, K_BOX = [2003, 9000, 2003, 9018], [100000, 100000, 100010, 100018]
A_GEO = dict(rule="Lef58EolKeepOut", srcs=["net:n1", "net:n2"], box=A_BOX, layer="M4", near=[])
K_GEO = dict(rule="Lef58EolKeepOut", srcs=["net:n3", "net:n4"], box=K_BOX, layer="M4", near=[])
AK_RPT = A_RPT + K_RPT
A_TRUE, K_TRUE = ("Lef58EolKeepOut", "M4", A_BOX), ("Lef58EolKeepOut", "M4", K_BOX)


def _lb_odb(tmp_path, monkeypatch, windows, pass2=K_RPT, rpt=AK_RPT, geo=(A_GEO, K_GEO), **kw):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    calls = []
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": rpt, "lb_1995_1995": pass2}, list(geo), calls, windows=windows, **kw))
    return odb, calls


def test_switch_on_dismisses_only_by_the_centred_window_with_controls_and_writes_the_receipt(tmp_path, monkeypatch):
    odb, calls = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE])          # the centred check does not report A, reports the known marker K
    r = T.run(odb)
    assert r["class_l"] == 1 and r["by_rule"]["ARTIFACT-L Lef58EolKeepOut M4"] == 1
    lb = r["load_box"]
    assert lb["basis"] == "centred-window/1" and [p["origin"] for p in lb["passes"]] == [[0, 0], [1995, 1995]]
    assert lb["real_before"] == 2 and lb["dismissed"] == 1 and lb["undecided_kept_real"] == 0 and lb["controls"]["ok"] is True
    assert lb["controls"]["known"] == [dict(rule="Lef58EolKeepOut", layer="M4", box=K_BOX, reported=True)] and lb["controls"]["clean"]["window_markers"] == 0
    row = lb["dismissed_markers"][0]
    assert row["box"] == A_BOX and row["centred"] == "absent" and row["nm_to_lines"][0] == 3 and len(row["nm_to_seams"]) == 2 and row["window_markers"] == 0
    assert lb["passes"][0]["seams"] == "origin + 7k*step"
    assert not list(tmp_path.glob("**/lb_*.odb"))
    # the window run covers the candidate, the control and the clean place, each +-10 um
    tcl = (list(tmp_path.glob("**/win.tcl")) or [None])[0]
    assert len(calls) >= 5


def test_a_marker_the_centred_window_reports_stays_real_whatever_the_far_pass_says(tmp_path, monkeypatch):
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[A_TRUE, K_TRUE])      # pass 2 does not report A (the old rule would dismiss it)
    r = T.run(odb)
    assert r["class_l"] == 0 and r["real_candidates"] == 2 and r["load_box"]["dismissed"] == 0
    assert r["load_box"]["candidates"][0]["centred"] == "reported"
    assert T.main(["--odb", str(odb)]) == 1


@pytest.mark.parametrize("name, windows, pass2", [
    ("known marker not reported by the centred check", [], K_RPT),
    ("clean place not clean", [("Metal Spacing", "M4", [-10**6, -10**6, 10**7, 10**7])], K_RPT),
    ("no known marker and no clean place", [], ""),
])
def test_a_control_that_fails_leaves_everything_real_and_undecided(tmp_path, monkeypatch, name, windows, pass2):
    only_a = dict(rpt=A_RPT, geo=(A_GEO,)) if pass2 == "" else {}
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=windows, pass2=pass2, **only_a)
    r = T.run(odb)
    assert r["class_l"] == 0 and r["load_box"]["dismissed"] == 0 and r["load_box"]["controls"]["ok"] is False, name
    assert r["load_box"]["undecided_kept_real"] == 1 and r["load_box"]["candidates"][0]["centred"].startswith("undecided")
    assert T.main(["--odb", str(odb)]) == 1


def test_a_centred_run_that_did_not_finish_or_lost_a_report_fails_and_dismisses_nothing(tmp_path, monkeypatch):
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE], nowindone=True)
    with pytest.raises(ValueError, match="did not finish"):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 3


def test_the_far_pass_alone_never_dismisses_the_pass_2_seam_case(tmp_path, monkeypatch):
    """PR-REVIEW-2 12-24 (slw_hc2__cldc737267): step 570, a marker on a pass-2 window seam is absent in pass 2 only because the seam cuts its check
    window; the old far-pass rule (a pass whose lines are >= 200 nm away reports nothing) called it ARTIFACT-L.  The centred check reports it"""
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[A_TRUE, K_TRUE], pass2=K_RPT)
    G2_ = (1995, 570, 1995, 570)
    assert T.seam_dist(A_BOX, (0, 570, 0, 570)) > T.LB_CLEAR and T.load_box_dist(A_BOX, G2_) >= T.LB_CLEAR      # the old far-pass test is satisfied ...
    assert T.run(odb)["class_l"] == 0                                                                        # ... and does not decide any more


def test_seam_distance_measures_the_window_seams_not_the_load_box_lines():
    G = (1995, 570, 1995, 570)               # seams at 1995 + 3990k
    assert T.seam_dist([1995, 500, 2010, 520], G) == 0 and T.seam_dist([2019, 500, 2020, 520], G) == 24
    assert T.seam_dist([1900, 500, 2100, 520], G) == 0                                   # a seam through the box
    assert T.seam_dist([1000, 1000, 1010, 1010], G) == 985 and T.seam_dist([1000, 1980, 1010, 1990], G) == 5
    assert T.shifted((0, 570, 0, 570), (7, 2)) == (1995, 570, 1995, 570)


def test_switch_on_real_candidate_away_from_the_lines_costs_no_extra_pass(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    calls = []
    rpt = LB_RPT.replace("2.0030", "1.0000")
    geo = [dict(LB_GEO[0], box=[1000, 9000, 1000, 9018])]
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, dict(c=rpt), geo, calls))
    r = T.run(odb)
    assert r["real_candidates"] == 1 and len(r["load_box"]["passes"]) == 1 and len(calls) == 2


def test_switch_on_exit_2_on_a_hidden_marker_and_3_on_a_failed_pass(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    hidden = "violation type: Metal Spacing\n srcs: net:n3 net:n4\n bbox = (6.0000, 9.0000) - (6.0100, 9.0180) on Layer M4\n"
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": hidden}, LB_GEO, []))
    with pytest.raises(T.LoadBoxStop):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 2

    def broken(cmd, **kwargs):
        if any(s.startswith("OUT=") for s in cmd):
            raise T.subprocess.CalledProcessError(137, cmd)
        return _fake_docker(tmp_path, {"c": LB_RPT}, LB_GEO, [])(cmd, **kwargs)
    monkeypatch.setattr(T.subprocess, "check_call", broken)
    assert T.main(["--odb", str(odb)]) == 3


# ---- PR #680 review (SEAM-REVIEW C3, C4): guards that had no red test, and the proof that a moved pass loaded the same metal ----
def _lb_run(tmp_path, monkeypatch, **kw):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": "", "lb_997_997": ""}, LB_GEO, [], **kw))
    return odb


def test_a_moved_pass_on_another_grid_than_asked_fails(tmp_path, monkeypatch):
    odb = _lb_run(tmp_path, monkeypatch, grids={"lb_1995_1995": (0, 0)})          # the copy kept the grid of pass 1: nothing was moved
    with pytest.raises(ValueError, match="ran on grid"):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 3


@pytest.mark.parametrize("log", ["", "[INFO DRT-0033] M4 shape region query size = 746277.\n" + SHAPES.splitlines()[1] + "\n", SHAPES.splitlines()[0] + "\n"])
def test_a_moved_pass_that_loaded_other_metal_fails_and_dismisses_nothing(tmp_path, monkeypatch, log):
    # an empty report of a pass that loaded nothing, less, or other metal must never read as "clean"
    odb = _lb_run(tmp_path, monkeypatch, shapes={"lb_1995_1995": log})
    with pytest.raises(ValueError, match="did not load the same shapes"):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 3


def test_pass_1_without_shape_counts_cannot_dismiss(tmp_path, monkeypatch):
    odb = _lb_run(tmp_path, monkeypatch, shapes={"c": "", "lb_1995_1995": ""})
    assert T.main(["--odb", str(odb)]) == 3


def test_parse_shapes_and_two_grids_in_one_log():
    assert T.parse_shapes(SHAPES) == (("M4", 746278), ("V4", 12))
    one = "GCELLGRID X 0 DO 5 STEP 570 ;\nGCELLGRID Y 0 DO 5 STEP 570 ;\n"
    assert T.parse_grid(one) == (0, 570, 0, 570) and T.parse_grid(one + one) == (0, 570, 0, 570)
    assert T.parse_grid(one + "GCELLGRID X 1995 DO 5 STEP 570 ;\n") is None


def test_a_database_that_changes_during_the_run_fails(tmp_path, monkeypatch):
    odb = _lb_run(tmp_path, monkeypatch)
    inner = T.subprocess.check_call

    def docker(cmd, **kwargs):
        inner(cmd, **kwargs)
        if cmd[-1].endswith("lb_1995_1995.tcl"):
            odb.write_bytes(b"changed")
    monkeypatch.setattr(T.subprocess, "check_call", docker)
    with pytest.raises(ValueError, match="changed while it was checked"):
        T.run(odb)
    odb.write_bytes(b"test")
    assert T.main(["--odb", str(odb)]) == 3


@pytest.mark.parametrize("layer", ["M8", "M9", "Pad", "V8", "V9"])
def test_every_thick_layer_needs_1100_nm(layer):
    g_mid = (500, 570, 500, 570)
    rule = "Cut Spacing" if layer.startswith("V") else "Metal Spacing"
    m = lbm(rule, layer, ON_LINE)
    assert T.load_box_judge([(G1, [m]), (g_mid, [])])[0][(rule, layer, tuple(ON_LINE))][0] == "UNDECIDED"
    assert T.load_box_judge([(G1, [m]), (G2, [])])[0][(rule, layer, tuple(ON_LINE))][0] == "ARTEFACT"


def test_a_line_through_the_box_counts_as_distance_0():
    assert T.load_box_dist([1900, 500, 2100, 520], G1) == 0                        # both ends 90 to 100 nm from the lines, the lines inside
    assert T.load_box_dist([1500, 500, 1600, 2500], G1) == 0                       # crossed in y
    assert T.load_box_dist([3800, 1200, 4200, 1218], G2) == 0                      # holds the lines 3985 / 3995 of the moved pass


def test_only_real_candidates_are_relabelled(tmp_path):
    K = [100000, 100000, 100010, 100018]
    rows = [dict(rule="Lef58EolKeepOut", layer="M4", box=list(ON_LINE), nets=["a", "b"], verdict="ARTIFACT-A", why="class a"),
            dict(rule="Metal Spacing", layer="M4", box=list(OFF_LINE), nets=["a", "b"], verdict="REAL-CANDIDATE", why="x")]
    marks = [lbm(r["rule"], r["layer"], r["box"]) for r in rows]
    called, windows = [], []
    rec = T.load_box_apply(rows, marks, G1, lambda g: called.append(g) or [marks[1]], lambda probes: windows.append(probes) or [])
    assert rows[0]["verdict"] == "ARTIFACT-A" and rows[1]["verdict"] == "REAL-CANDIDATE"
    assert called == [] and windows == [] and rec["dismissed"] == 0 and len(rec["passes"]) == 1      # a class A row on a line asks for no extra pass, no window run
    rows[1].update(box=list(ON_LINE), rule="Corner Spacing")
    marks[1] = lbm("Corner Spacing", "M4", ON_LINE)
    rows.append(dict(rule="Corner Spacing", layer="M4", box=K, nets=["c", "d"], verdict="REAL-CANDIDATE", why="known"))
    marks.append(lbm("Corner Spacing", "M4", K))
    marks[1:2] = [marks[1]]
    kmark = marks[2]

    def centred(probes):
        windows.append(probes)
        return [{"markers": [kmark] if p["kind"] == "control" else []} for p in probes]
    rec = T.load_box_apply(rows, marks, G1, lambda g: called.append(g) or [kmark], centred)
    assert [r["verdict"] for r in rows] == ["ARTIFACT-A", "ARTIFACT-L", "REAL-CANDIDATE"] and rec["dismissed"] == 1 and rec["real_before"] == 2
    assert [p["kind"] for p in windows[0]] == ["cand", "control", "clean"]


def test_failed_line_names_step_and_status_and_summary_prints_class_l(tmp_path, monkeypatch, capsys):
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE])
    assert T.main(["--odb", str(odb)]) == 1                       # A is class L, the known marker K stays real
    assert "class_l 1 real 1" in capsys.readouterr().out

    def broken(cmd, **kwargs):
        if cmd[-1].endswith("lb_1995_1995.tcl"):
            raise T.subprocess.CalledProcessError(137, cmd)
        return _fake_docker(tmp_path, {"c": LB_RPT}, LB_GEO, [])(cmd, **kwargs)
    monkeypatch.setattr(T.subprocess, "check_call", broken)
    assert T.main(["--odb", str(odb)]) == 3
    assert "FAILED CalledProcessError: step lb_1995_1995.tcl exit 137" in capsys.readouterr().out
    monkeypatch.delenv(T.LOAD_BOX_ENV)
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT}, LB_GEO, []))
    T.main(["--odb", str(odb)])
    assert "class_l" not in capsys.readouterr().out                                 # default off: the summary line is as before


# ---- COORD 12-22: a report cut short is never read as a smaller one (every pass) ----
def test_a_truncated_report_in_pass_one_or_a_moved_pass_is_exit_3_not_clean(tmp_path, monkeypatch):
    cut = LB_RPT[: LB_RPT.rindex("bbox")] + "bbox = (2.0"                       # killed mid-entry
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": cut}, LB_GEO, []))
    with pytest.raises(ValueError, match="pass 1 report is cut short"):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 3
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": cut}, LB_GEO, []))
    with pytest.raises(ValueError, match="cut short"):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 3


def test_report_complete_unit():
    assert T.report_complete("") and T.report_complete(LB_RPT)
    assert not T.report_complete(LB_RPT.rstrip("\n")) and not T.report_complete(LB_RPT + "violation type: Metal Spacing\n")


def test_real_all_has_every_real_box_and_leaves_the_judgement_unchanged():
    """COORD 12-24 (cl08d14f0d: 45 real, 39 matched, 6 unknown because real_first keeps 20): real_all lists every real candidate"""
    marks = [mk("Short", [i, 0, i + 5, 5], "M4", ["net:n1", "net:n2"], []) for i in range(0, 120, 5)] + [mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR)]
    r = T.classify(marks, historical=True)
    assert r["real_candidates"] == 24 and len(r["real_first"]) == 20            # the old sample is capped
    assert len(r["real_all"]) == r["real_candidates"]
    assert {tuple(x["box"]) for x in r["real_all"]} == {(i, 0, i + 5, 5) for i in range(0, 120, 5)}
    assert all(set(x) == {"rule", "layer", "box", "nets", "why"} and x["rule"] == "Short" and x["nets"] == ["n1", "n2"] for x in r["real_all"])
    assert r["real_all"][:20] == [{k: x[k] for k in ("rule", "layer", "box", "nets", "why")} for x in r["real_first"]]
    json.dumps(r)                                                                  # the json file takes it
    assert (r["report_markers"], r["class_b"]) == (25, 1)                           # counts unchanged


def test_embedding_callers_drop_real_all_like_real_first():
    base = Path(__file__).resolve().parent
    want = {"signoff.py": 1, "post_edit_drc.py": 1, "../physloop/actions/eco_reroute.py": 3}          # one strip per embedding site
    for f, n in want.items():
        t = (base / f).read_text()
        assert t.count('k not in ("real_first", "real_all")') == n, f
        assert 'if k != "real_first"' not in t, f                                                      # no site strips real_first alone


def test_without_a_known_marker_the_clean_place_alone_dismisses_nothing(tmp_path, monkeypatch):
    """both markers sit on a pass-1 line (no marker away from the lines, so no control), a clean place exists; nothing may be dismissed"""
    k2 = [101753, 9000, 101753, 9018]
    rpt = A_RPT + "violation type: Lef58EolKeepOut\n srcs: net:n3 net:n4\n bbox = (101.7530, 9.0000) - (101.7530, 9.0180) on Layer M4\n"
    geo = (A_GEO, dict(K_GEO, box=k2))
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[], pass2="", rpt=rpt, geo=geo)
    assert T.pick_controls([T.parse_report(rpt)[0]], [], (0, 570, 0, 570), (1995, 570, 1995, 570), {("Lef58EolKeepOut", "M4")}) == []
    r = T.run(odb)
    assert r["class_l"] == 0 and r["load_box"]["controls"]["known"] == [] and r["load_box"]["controls"]["clean"] is not None
    assert r["load_box"]["controls"]["ok"] is False and r["load_box"]["undecided_kept_real"] == 2


def test_every_control_must_pass_not_any(tmp_path, monkeypatch):
    """PR-REVIEW-2 #1: two known markers of the class, only one reported by its centred window: nothing is dismissed"""
    k2 = [60000, 100000, 60010, 100018]
    rpt = AK_RPT + "violation type: Lef58EolKeepOut\n srcs: net:n5 net:n6\n bbox = (60.0000, 100.0000) - (60.0100, 100.0180) on Layer M4\n"
    geo = (A_GEO, K_GEO, dict(K_GEO, box=k2, srcs=["net:n5", "net:n6"]))
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE], pass2=K_RPT + rpt.split(A_RPT)[1].split(K_RPT)[1], rpt=rpt, geo=geo)
    r = T.run(odb)
    assert len(r["load_box"]["controls"]["known"]) == 2 and r["class_l"] == 0 and r["load_box"]["controls"]["ok"] is False
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE, ("Lef58EolKeepOut", "M4", k2)], pass2=K_RPT + rpt.split(A_RPT)[1].split(K_RPT)[1], rpt=rpt, geo=geo)
    assert T.run(odb)["class_l"] == 1


def test_no_clean_place_in_a_routed_area_means_undecided(tmp_path, monkeypatch):
    """PR-REVIEW-2 #2/#5: the known markers are reported but no point has a pass-1 marker 40-80 um away and none within 40 um"""
    assert T.pick_clean([dict(box=[0, 0, 10, 10]), dict(box=[30000, 0, 30010, 10])]) is None            # everything within 40 um
    p = T.pick_clean([dict(box=[0, 0, 10, 10]), dict(box=[200000, 0, 200010, 10])])
    assert p and 40000 < min(max(b[0] - p["box"][0], p["box"][0] - b[2], 0) for b in ([0, 0, 10, 10], [200000, 0, 200010, 10])) <= 80000
    monkeypatch.setattr(T, "pick_clean", lambda marks: None)
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE])
    r = T.run(odb)
    assert r["class_l"] == 0 and r["load_box"]["undecided_kept_real"] == 1


def test_controls_are_matched_to_the_rule_and_layer_of_the_candidates():
    m = lambda rule, layer, x: dict(rule=rule, layer=layer, box=[x, 100000, x + 10, 100018], srcs=[], near=[])      # noqa: E731
    marks = [m("Metal Spacing", "M4", 100000), m("Lef58EolKeepOut", "M2", 200000)]
    g1, g2 = (0, 570, 0, 570), (1995, 570, 1995, 570)
    got = T.pick_controls(marks, marks, g1, g2, {("Lef58EolKeepOut", "M2")})
    assert [(c["rule"], c["layer"]) for c in got] == [("Lef58EolKeepOut", "M2")]
    assert T.pick_controls(marks, marks, g1, g2, {("Lef58EolKeepOut", "M3")}) == []                       # no known marker of that class


def test_window_hit_needs_the_same_layer_and_rule():
    p = dict(kind="control", rule="Lef58EolKeepOut", layer="M4", box=[100, 100, 110, 118])
    same = dict(rule="Lef58EolKeepOut", layer="M4", box=[105, 100, 106, 118])
    assert T.window_hit(p, [same])
    assert not T.window_hit(p, [dict(same, layer="M5")]) and not T.window_hit(p, [dict(same, rule="Metal Spacing")])
    assert not T.window_hit(p, [dict(same, box=[500, 500, 510, 518])])


def test_a_class_without_known_markers_is_undecided_even_when_another_class_has_controls(tmp_path, monkeypatch):
    other = "violation type: Metal Spacing\n srcs: net:n3 net:n4\n bbox = (100.0000, 100.0000) - (100.0100, 100.0180) on Layer M4\n"
    geo = (A_GEO, dict(K_GEO, rule="Metal Spacing"))
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[("Metal Spacing", "M4", K_BOX)], pass2=other, rpt=A_RPT + other, geo=geo)
    r = T.run(odb)
    assert r["class_l"] == 0 and r["load_box"]["undecided_kept_real"] == 1


def test_a_clean_place_that_reports_a_marker_makes_the_control_fail(tmp_path, monkeypatch):
    """PR-REVIEW-2 / COORD: the known marker K is reported (control holds), the clean place is fixed at one point and the centred check finds a marker THERE"""
    pt = [50000, 50000, 50001, 50001]
    monkeypatch.setattr(T, "pick_clean", lambda marks: dict(kind="clean", rule=None, layer=None, box=list(pt)))
    near_pt = ("Lef58EolKeepOut", "M4", [50000, 50000, 50010, 50018])           # a real marker inside the clean window
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE, near_pt])
    r = T.run(odb)
    c = r["load_box"]["controls"]
    assert r["class_l"] == 0 and c["ok"] is False and c["clean"]["window_markers"] == 1 and all(k["reported"] for k in c["known"])
    odb, _ = _lb_odb(tmp_path, monkeypatch, windows=[K_TRUE])                    # same, nothing in the clean window: dismissed
    assert T.run(odb)["class_l"] == 1


def test_the_clean_place_band_upper_limit():
    ms = [dict(box=[0, 0, 10, 10]), dict(box=[100000, 0, 100010, 10])]
    p = T.pick_clean(ms, near=50000)                                           # x = 50000 is 49990 from the nearest marker: inside
    assert p and p["box"][0] == 50000
    assert T.pick_clean(ms, near=45000) is None                                # the nearest marker is farther than the limit everywhere in the band
    assert T.pick_clean(ms, guard=60000, near=80000) is None                   # the lower limit: everything is within 50 um
