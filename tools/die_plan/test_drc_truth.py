"""drc_truth: class A / class B artifacts are waved through only when the geometry proves it; a planted real violation per class stays real"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_truth as T  # noqa: E402


def form_step(cmd, nets=None):
    """the wire form scan of a faked docker: writes its result (default: no such wire) and says whether cmd was that step"""
    if not any(str(x).endswith("/wire_form.py") for x in cmd):
        return False
    scratch = Path(next(x[:-3] for x in cmd if str(x).endswith(":/w")))
    nets = dict(dict.fromkeys(("wrong_layer", "unread_patch"), 0), **(nets or {}))
    first = [dict(net="n1", findings=1, kind=k, after_via="VIA67", layer="M6", read_as="M7" if k == "wrong_layer" else None, at=[1, 2]) for k, n in nets.items() if n]
    (scratch / "wire_form.json").write_text(json.dumps(dict(wires=3, nets=nets, first=first)))
    return True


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
        if form_step(cmd):
            return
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
        if form_step(cmd):
            return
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
        if form_step(cmd):
            return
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


FILL_BOXES = {1: [2000, 28930, 2010, 28948], 2: [3985, 28930, 3995, 28948], 3: [2987, 28930, 2997, 28948]}      # one on a line of each grid, far from the lines of the others


def lbm(rule, layer, box):
    return dict(rule=rule, layer=layer, box=list(box), srcs=["net:a", "net:b"], near=[])


def fill(n):
    """a marker on a line of grid n only: a moved grid with no marker at all is read as a pass that did not run; this one is no anomaly (it lies on its own
    grid's line) and never matches a row near 100 nm"""
    return lbm("Metal Spacing", "M9", FILL_BOXES[n])


ON_LINE = [2003, 1200, 2003, 1218]    # 3 nm from the x line 2000 of G1, 1195 nm from the nearest line of G2
OFF_LINE = [1000, 1200, 1000, 1218]   # 772 nm from the lines of G1, 995 nm from those of G2


def test_each_filler_lies_on_its_own_grids_line_and_far_from_the_others():
    for n, g in ((1, G1), (2, G2), (3, G3)):
        assert T.load_box_dist(FILL_BOXES[n], g) <= T.LB_TOL
        assert all(T.load_box_dist(FILL_BOXES[n], o) > 500 for o in (G1, G2, G3) if o is not g)


def test_load_box_lines_are_window_edge_plus_minus_2000():
    assert T.load_box_dist([2000, 500, 2010, 520], G1) == 0 and T.load_box_dist([1985, 500, 1988, 520], G1) == 2
    assert T.load_box_dist([7975, 1200, 7985, 1218], G1) == 772                       # the window edge (7980) itself is NOT a line
    assert T.load_box_dist(ON_LINE, G2) >= 1000 and T.load_box_dist(ON_LINE, G1) == 3
    assert T.parse_grid("[INFO DRT-0176] GCELLGRID X 0 DO 560 STEP 570 ;\n[INFO DRT-0177] GCELLGRID Y 1995 DO 559 STEP 570 ;") == (0, 570, 1995, 570)
    assert T.parse_grid("no grid here") is None


def test_marker_on_a_line_absent_in_both_moved_grids_is_artefact_and_every_variation_stays_real():
    m = lbm("Lef58EolKeepOut", "M2", ON_LINE)
    k = ("Lef58EolKeepOut", "M2", tuple(ON_LINE))
    J = lambda *p: T.load_box_judge(list(p))[0][k][0]          # noqa: E731
    assert J((G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])) == "ARTEFACT"
    assert J((G1, [m]), (G2, [fill(2)])) == "UNDECIDED" and J((G1, [m])) == "UNDECIDED"          # fewer than three grids prove nothing
    assert J((G1, [m]), (G2, [m]), (G3, [fill(3)])) == "REAL" and J((G1, [m]), (G2, [fill(2)]), (G3, [m])) == "REAL"       # two grids report it: real
    assert J((G1, [m]), (G2, [m]), (G3, [m])) == "REAL"
    near = lbm("Metal Spacing", "M2", [2050, 1200, 2060, 1218])                          # another marker in a moved grid does not rescue or condemn this one
    assert J((G1, [m]), (G2, [near]), (G3, [fill(3)])) == "ARTEFACT"
    off = lbm("Lef58EolKeepOut", "M2", OFF_LINE)
    v, anomalies = T.load_box_judge([(G1, [off]), (G2, [off]), (G3, [off])])
    assert v[("Lef58EolKeepOut", "M2", tuple(OFF_LINE))][0] == "REAL" and not anomalies


def test_a_shifted_copy_or_a_marker_within_100_nm_in_a_moved_grid_keeps_the_row_undecided():
    m = lbm("Lef58EolKeepOut", "M2", ON_LINE)
    k = ("Lef58EolKeepOut", "M2", tuple(ON_LINE))
    J = lambda g2, g3: T.load_box_judge([(G1, [m]), (G2, g2 + [fill(2)]), (G3, g3 + [fill(3)])])[0][k][0]          # noqa: E731
    copy = lbm("Lef58EolKeepOut", "M2", [ON_LINE[0] + 1, ON_LINE[1], ON_LINE[2] + 1, ON_LINE[3]])               # the same violation, 1 nm off
    assert J([], []) == "ARTEFACT"
    assert J([copy], []) == "UNDECIDED" and J([], [copy]) == "UNDECIDED"
    other = lbm("Lef58EolKeepOut", "M2", [ON_LINE[0] + 50, ON_LINE[1], ON_LINE[2] + 50, ON_LINE[3]])           # a different marker 50 nm away
    assert J([other], []) == "UNDECIDED"
    far = lbm("Lef58EolKeepOut", "M2", [ON_LINE[0] + 150, ON_LINE[1], ON_LINE[2] + 150, ON_LINE[3]])           # 150 nm: no guard
    assert J([far], []) == "ARTEFACT"
    assert J([lbm("Lef58EolKeepOut", "M3", copy["box"])], []) == "ARTEFACT" and J([lbm("Metal Spacing", "M2", copy["box"])], []) == "ARTEFACT"        # other layer / rule


def test_a_moved_grid_with_no_marker_at_all_dismisses_nothing():
    m = lbm("Lef58EolKeepOut", "M2", ON_LINE)
    k = ("Lef58EolKeepOut", "M2", tuple(ON_LINE))
    assert T.load_box_judge([(G1, [m]), (G2, []), (G3, [fill(3)])])[0][k][0] == "UNDECIDED"
    assert T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [])])[0][k][0] == "UNDECIDED"


@pytest.mark.parametrize("layer", ["M%d" % i for i in range(1, 10)])
def test_every_control_layer_m1_to_m9_is_dismissed(layer):
    m = lbm("Lef58EolKeepOut", layer, ON_LINE)
    assert T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])])[0][("Lef58EolKeepOut", layer, tuple(ON_LINE))][0] == "ARTEFACT"


@pytest.mark.parametrize("name,box,want", [
    ("left 1 nm", [2002, 1200, 2002, 1218], "UNDECIDED"), ("right 1 nm", [2004, 1200, 2004, 1218], "UNDECIDED"),
    ("down 1 nm", [2003, 1199, 2003, 1217], "UNDECIDED"), ("up 1 nm", [2003, 1201, 2003, 1219], "UNDECIDED"),
    ("right 100", [2103, 1200, 2103, 1218], "UNDECIDED"), ("right 101", [2104, 1200, 2104, 1218], "ARTEFACT"),
    ("left 100", [1903, 1200, 1903, 1218], "UNDECIDED"), ("left 101", [1902, 1200, 1902, 1218], "ARTEFACT"),
    ("up 100", [2003, 1318, 2003, 1336], "UNDECIDED"), ("up 101", [2003, 1319, 2003, 1337], "ARTEFACT"),
    ("down 100", [2003, 1082, 2003, 1100], "UNDECIDED"), ("down 101", [2003, 1081, 2003, 1099], "ARTEFACT"),
    ("x overlap, y gap 150", [2003, 1368, 2003, 1386], "ARTEFACT"), ("y overlap, x gap 150", [2153, 1200, 2153, 1218], "ARTEFACT")])
@pytest.mark.parametrize("grid", [2, 3])
def test_shifted_copy_in_every_direction_and_the_100_nm_edge(name, box, want, grid):
    m = lbm("Lef58EolKeepOut", "M2", ON_LINE)
    k = ("Lef58EolKeepOut", "M2", tuple(ON_LINE))
    c = lbm("Lef58EolKeepOut", "M2", box)
    g2, g3 = ([c], []) if grid == 2 else ([], [c])
    assert T.load_box_judge([(G1, [m]), (G2, g2 + [fill(2)]), (G3, g3 + [fill(3)])])[0][k][0] == want, name


def test_receipt_image_id_is_the_docker_inspect_answer_or_none(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": FILL_RPT2, "lb_997_997": FILL_RPT3}, LB_GEO, []))
    monkeypatch.setattr(T.subprocess, "check_output", lambda cmd, **kw: "sha256:feedbeef\n")
    assert T.run(odb)["load_box"]["image_id"] == "sha256:feedbeef"
    def boom(cmd, **kw):
        raise OSError("no docker")
    monkeypatch.setattr(T.subprocess, "check_output", boom)
    assert T.run(odb)["load_box"]["image_id"] is None


@pytest.mark.parametrize("layer,want", [("M1", "ARTEFACT"), ("M9", "ARTEFACT"), ("M10", "UNDECIDED"), ("M11", "UNDECIDED"), ("M13", "UNDECIDED"), ("V4", "UNDECIDED"), ("Pad", "UNDECIDED")])
def test_only_layers_with_planted_controls_are_dismissed(layer, want):
    m = lbm("Lef58EolKeepOut", layer, ON_LINE)
    assert T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])])[0][("Lef58EolKeepOut", layer, tuple(ON_LINE))][0] == want


@pytest.mark.parametrize("x,want", [(2060, "UNDECIDED"), (2061, "STOP")])
def test_the_61_nm_boundary_a_row_beyond_60_nm_that_other_grids_miss_stops_the_run(x, want):
    box = [x, 9000, x, 9018]
    m = lbm("Lef58EolKeepOut", "M4", box)
    v, anomalies = T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])])
    if want == "STOP":
        assert len(anomalies) == 1
    else:
        assert not anomalies and v[("Lef58EolKeepOut", "M4", tuple(box))][0] == "UNDECIDED"


def test_a_row_two_grids_report_is_real_even_when_both_have_a_line_beside_it():
    box = [2003, 3990, 2003, 4008]                                    # x line of grid 1, y line of grid 2
    assert T.load_box_dist(box, G1) <= 45 and T.load_box_dist(box, G2) <= 45
    m = lbm("Lef58EolKeepOut", "M3", box)
    k = ("Lef58EolKeepOut", "M3", tuple(box))
    assert T.load_box_judge([(G1, [m]), (G2, [m]), (G3, [fill(3)])])[0][k][0] == "REAL"
    assert T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])])[0][k][0] == "ARTEFACT"


@pytest.mark.parametrize("x,want", [(2045, "ARTEFACT"), (2046, "UNDECIDED"), (2060, "UNDECIDED")])
def test_the_dismissal_limit_is_45_nm_from_a_line_of_the_reporting_grid(x, want):
    box = [x, 9000, x, 9018]
    d = T.load_box_dist(box, G1)
    assert d == x - 2000
    m = lbm("Lef58EolKeepOut", "M4", box)
    assert T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])])[0][("Lef58EolKeepOut", "M4", tuple(box))][0] == want


def test_ctl10_to_13_planted_controls_replayed_row_by_row():
    """SEAM-REVIEW's planted controls CTL10 (M4-M6 EOL), CTL11 (M2/M3 corner spacing), CTL12 (M2 same net), CTL13 (M1/M8/M9), 863 rows measured on the
    real checker over three grids (origins 0 / 1995 / 997, step 570); a sample of every pattern of reporting grids, layer and rule is kept in testdata.
    Rows reported by one grid within 45 nm of its line are ARTEFACT, rows two or more grids report are REAL.  The judge, fed the rows with the reporting grid
    first, must agree with every row."""
    rows = [l.split("\t") for l in (LB_DATA.parent / "three_grid_ctl.tsv").read_text().splitlines()[1:]]
    grids = (G1, G2, G3)
    assert len(rows) > 80 and {r[1] for r in rows} == {"ARTEFACT", "REAL"} and {r[3] for r in rows} >= {"M1", "M2", "M3", "M4", "M8", "M9"}
    for first, verdict, rule, layer, box, dist, rep in rows:
        box = [int(x) for x in box.split(",")]
        rep = [c == "Y" for c in rep]
        order = [int(first) - 1] + [i for i in range(3) if i != int(first) - 1]
        m = lbm(rule, layer, box)
        assert [T.load_box_dist(box, g) for g in grids] == [int(x) for x in dist.split(";")], (rule, layer, box)
        if sum(rep) == 1:
            j = rep.index(True)
            order = [j] + [i for i in range(3) if i != j]
        passes = [(grids[i], ([m] if rep[i] else []) + [fill(i + 1)]) for i in order]
        v, anomalies = T.load_box_judge(passes)
        assert not anomalies, (rule, layer, box)
        assert rep[order[0]]
        got = v[(rule, layer, tuple(box))][0]
        assert got == verdict, (rule, layer, box, rep, got, verdict)


def test_a_marker_with_full_context_missing_in_another_pass_is_an_anomaly():
    off = lbm("Metal Spacing", "M4", OFF_LINE)
    assert len(T.load_box_judge([(G1, [off]), (G2, [])])[1]) == 1                                 # hidden in pass 2: stop
    assert T.load_box_dist(off["box"], G1) > T.LB_TOL and T.load_box_dist(off["box"], G2) > T.LB_TOL
    assert len(T.load_box_judge([(G1, []), (G2, [off])])[1]) == 1                                 # hidden in pass 1: stop
    assert not T.load_box_judge([(G1, [off]), (G2, [off])])[1]


@pytest.mark.parametrize("rule", ["Min Cut", "MinCut", "Lef58MinCut", "min-cut", "Minimum Cut"])
def test_min_cut_is_never_dismissed(rule):
    m = lbm(rule, "V8", ON_LINE)
    assert T.load_box_judge([(G1, [m]), (G2, []), (G3, [])])[0][(rule, "V8", tuple(ON_LINE))][0] == "NEVER"


@pytest.mark.parametrize("length,want", [(1000, "ARTEFACT"), (1001, "NEVER")])
def test_a_box_longer_than_1000_nm_is_never_dismissed(length, want):
    # a long box crosses load-box lines in every pass: it stays real whatever the passes say
    x0, y0 = ON_LINE[0], ON_LINE[1]
    box = [x0, y0, x0 + 20, y0 + length]
    m = lbm("Metal Spacing", "M4", box)
    v = T.load_box_judge([(G1, [m]), (G2, [fill(2)]), (G3, [fill(3)])])[0][("Metal Spacing", "M4", tuple(box))][0]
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


def _fake_docker(tmp_path, reports, geo, calls, shapes=None, grids=None):
    """reports: {'c': text of pass 1, 'lb_<x0>_<y0>': text of a moved pass}; the log of every check names its grid"""
    def docker(cmd, **kwargs):
        if form_step(cmd):
            return
        scratch = Path(next(s[:-3] for s in cmd if s.endswith(":/w")))
        calls.append(cmd)
        if "-python" in cmd and any(s.endswith("drc_truth_geo.py") for s in cmd):
            (scratch / "geo.json").write_text(json.dumps(geo))
        elif "-python" in cmd:
            env = dict(s.split("=", 1) for s in cmd if "=" in s and s.split("=", 1)[0] in ("OUT", "X0", "SX", "Y0", "SY"))
            (scratch / Path(env["OUT"]).name).write_bytes(b"copy")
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
def fill_rpt(n):
    b = FILL_BOXES[n]
    return "violation type: Metal Spacing\n srcs: net:f1 net:f2\n bbox = (%.4f, %.4f) - (%.4f, %.4f) on Layer M9\n" % tuple(v / 1000 for v in b)


FILL_RPT2, FILL_RPT3 = fill_rpt(2), fill_rpt(3)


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


def test_switch_on_dismisses_only_with_a_clean_moved_pass_and_writes_the_receipt(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    calls = []
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": FILL_RPT2, "lb_997_997": FILL_RPT3}, LB_GEO, calls))
    r = T.run(odb)
    assert r["real_candidates"] == 0 and r["class_l"] == 1 and r["by_rule"] == {"ARTIFACT-L Lef58EolKeepOut M4": 1}
    lb = r["load_box"]
    assert [p["origin"] for p in lb["passes"]] == [[0, 0], [1995, 1995], [997, 997]] and lb["basis"] == "three-grid/1" and lb["passes"][0]["step"] == [570, 570]
    assert lb["real_before"] == 1 and lb["dismissed"] == 1 and lb["real_after"] == 0 and lb["undecided_kept_real"] == 0
    import hashlib
    assert lb["image"] == "openroad/orfs:asap7lock-ot6" and len(lb["pass_odb_sha256"]) == 3 and lb["pass_odb_sha256"][1:] == [hashlib.sha256(b"copy").hexdigest()] * 2
    assert lb["pass_odb_sha256"][0] == r["odb_sha256"] and "image_id" in lb
    assert lb["dismiss_nm"] == 45 and lb["mtsafedist_nm"] == 2000 and lb["grids"] == 3
    assert lb["rows"] == [dict(rule="Lef58EolKeepOut", layer="M4", box=[2003, 9000, 2003, 9018], nets=["n1", "n2"], verdict="ARTEFACT", nm_to_lines=lb["rows"][0]["nm_to_lines"], reported=[True, False, False])]
    assert lb["dismissed_markers"][0]["box"] == [2003, 9000, 2003, 9018] and lb["dismissed_markers"][0]["nm_to_lines"][0] == 3
    assert T.main(["--odb", str(odb)]) == 0
    assert not list(tmp_path.glob("**/lb_*.odb"))                                                 # the private copy is removed
    # the moved pass reports it too: real, exit 1
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": LB_RPT, "lb_997_997": LB_RPT}, LB_GEO, calls))
    r = T.run(odb)
    assert r["real_candidates"] == 1 and r["class_l"] == 0 and r["load_box"]["dismissed"] == 0
    assert T.main(["--odb", str(odb)]) == 1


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
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": hidden, "lb_997_997": FILL_RPT3}, LB_GEO, []))
    with pytest.raises(T.LoadBoxStop):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 2

    def broken(cmd, **kwargs):
        if form_step(cmd):
            return
        if any(s.startswith("OUT=") for s in cmd):
            raise T.subprocess.CalledProcessError(137, cmd)
        return _fake_docker(tmp_path, {"c": LB_RPT}, LB_GEO, [])(cmd, **kwargs)
    monkeypatch.setattr(T.subprocess, "check_call", broken)
    assert T.main(["--odb", str(odb)]) == 3


def test_switch_on_third_pass_decides_and_an_undecided_marker_stays_real(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    rpt = "violation type: Lef58EolKeepOut\n srcs: net:n1 net:n2\n bbox = (2.0030, 3.9900) - (2.0030, 4.0080) on Layer M4\n"   # x line of pass 1, y line of pass 2
    geo = [dict(LB_GEO[0], box=[2003, 3990, 2003, 4008])]
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    seen = []

    def docker(cmd, **kwargs):
        if form_step(cmd):
            return
        scratch = Path(next(s[:-3] for s in cmd if s.endswith(":/w")))
        seen.append(sorted(p.name for p in scratch.glob("lb_*.odb")))                              # private copies alive when the next step starts
        return _fake_docker(tmp_path, {"c": case[0], "lb_1995_1995": FILL_RPT2, "lb_997_997": FILL_RPT3}, case[1], [])(cmd, **kwargs)
    monkeypatch.setattr(T.subprocess, "check_call", docker)
    case = [rpt, geo]
    r = T.run(odb)
    assert [p["origin"] for p in r["load_box"]["passes"]] == [[0, 0], [1995, 1995], [997, 997]]
    assert r["real_candidates"] == 0 and r["class_l"] == 1 and r["load_box"]["undecided_kept_real"] == 0
    assert seen[-2:] == [[], ["lb_997_997.odb"]] and ["lb_1995_1995.odb", "lb_997_997.odb"] not in seen   # each copy is removed before the next
    # 50 nm from the line of grid 1: not within 45 nm, so undecided and kept real
    rpt50 = rpt.replace("2.0030", "2.0500")
    case[:] = [rpt50, [dict(geo[0], box=[2050, 3990, 2050, 4008])]]
    r = T.run(odb)
    assert r["real_candidates"] == 1 and r["class_l"] == 0 and r["load_box"]["undecided_kept_real"] == 1 and len(r["load_box"]["passes"]) == 3
    assert T.main(["--odb", str(odb)]) == 1


# ---- PR #680 review (SEAM-REVIEW C3, C4): guards that had no red test, and the proof that a moved pass loaded the same metal ----
def _lb_run(tmp_path, monkeypatch, **kw):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": FILL_RPT2, "lb_997_997": FILL_RPT3}, LB_GEO, [], **kw))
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


def test_a_moved_pass_that_printed_an_error_line_fails_and_dismisses_nothing(tmp_path, monkeypatch):
    odb = _lb_run(tmp_path, monkeypatch, shapes={"lb_997_997": SHAPES + "[ERROR DRT-0001] something broke\n"})
    with pytest.raises(ValueError, match="printed an error line"):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 3


def test_a_moved_pass_with_an_empty_report_dismisses_nothing(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT, "lb_1995_1995": FILL_RPT2, "lb_997_997": ""}, LB_GEO, []))
    r = T.run(odb)
    assert r["real_candidates"] == 1 and r["class_l"] == 0 and r["load_box"]["undecided_kept_real"] == 1
    assert T.main(["--odb", str(odb)]) == 1


def test_pass_1_without_shape_counts_cannot_dismiss(tmp_path, monkeypatch):
    odb = _lb_run(tmp_path, monkeypatch, shapes={"c": "", "lb_1995_1995": FILL_RPT2})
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
        if form_step(cmd):
            return
        inner(cmd, **kwargs)
        if cmd[-1].endswith("lb_1995_1995.tcl"):
            odb.write_bytes(b"changed")
    monkeypatch.setattr(T.subprocess, "check_call", docker)
    with pytest.raises(ValueError, match="changed while it was checked"):
        T.run(odb)
    odb.write_bytes(b"test")
    assert T.main(["--odb", str(odb)]) == 3


def test_a_line_through_the_box_counts_as_distance_0():
    assert T.load_box_dist([1900, 500, 2100, 520], G1) == 0                        # both ends 90 to 100 nm from the lines, the lines inside
    assert T.load_box_dist([1500, 500, 1600, 2500], G1) == 0                       # crossed in y
    assert T.load_box_dist([3800, 1200, 4200, 1218], G2) == 0                      # holds the lines 3985 / 3995 of the moved pass


def test_only_real_candidates_are_relabelled(tmp_path):
    rows = [dict(rule="Lef58EolKeepOut", layer="M4", box=list(ON_LINE), nets=["a", "b"], verdict="ARTIFACT-A", why="class a"),
            dict(rule="Metal Spacing", layer="M4", box=list(OFF_LINE), nets=["a", "b"], verdict="REAL-CANDIDATE", why="x")]
    marks = [lbm(r["rule"], r["layer"], r["box"]) for r in rows]
    called = []
    rec = T.load_box_apply(rows, marks, G1, lambda g: called.append(g) or [marks[1]])
    assert rows[0]["verdict"] == "ARTIFACT-A" and rows[1]["verdict"] == "REAL-CANDIDATE"
    assert called == [] and rec["dismissed"] == 0 and len(rec["passes"]) == 1      # a class A row on a line asks for no extra pass
    rows[1].update(box=list(ON_LINE), rule="Corner Spacing")
    marks[1] = lbm("Corner Spacing", "M4", ON_LINE)
    rec = T.load_box_apply(rows, marks, G1, lambda g: called.append(g) or [fill(2 if g[0] == 1995 else 3)])
    assert [r["verdict"] for r in rows] == ["ARTIFACT-A", "ARTIFACT-L"] and rec["dismissed"] == 1 and rec["real_before"] == 1


def test_failed_line_names_step_and_status_and_summary_prints_class_l(tmp_path, monkeypatch, capsys):
    odb = _lb_run(tmp_path, monkeypatch)
    assert T.main(["--odb", str(odb)]) == 0
    assert "class_l 1 real 0" in capsys.readouterr().out

    def broken(cmd, **kwargs):
        if form_step(cmd):
            return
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


def test_zero_markers_record_pass_1_with_grid_and_shapes_else_no_pass(tmp_path, monkeypatch):
    """COORD 12-24: a clean block (0 markers) runs no moved pass; passes[0] proves pass 1 ran on a gcell grid and loaded metal.  No grid -> passes stays empty (tally refuses); shape counts only if the log prints them"""
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_output", lambda cmd, **kw: "sha256:feedbeef\n")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": ""}, [], []))
    lb = T.run(odb)["load_box"]
    assert lb["passes"] == [dict(origin=[0, 0], step=[570, 570], lines="origin + 7k*step - 2000 and + 2000", markers=0, shape_layers=2, shapes=746290)]
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": ""}, [], [], shapes={"c": "[INFO] nothing loaded\n"}))
    p0 = T.run(odb)["load_box"]["passes"][0]
    assert p0["origin"] == [0, 0] and "shape_layers" not in p0 and "shapes" not in p0      # no DRT-0033 lines -> pass 1 still recorded by its grid, without shape counts
    def nogrid(cmd, **kw):
        if form_step(cmd):
            return
        _fake_docker(tmp_path, {"c": ""}, [], [])(cmd, **kw)
        if kw.get("stdout") not in (None, T.subprocess.DEVNULL):
            kw["stdout"].truncate(0)
            kw["stdout"].write(SHAPES)
    monkeypatch.setattr(T.subprocess, "check_call", nogrid)
    assert T.run(odb)["load_box"]["passes"] == []                              # log names no gcell grid -> no pass


# ---- parallel shifted passes (TOOLFIX): default off, identical result, memory ask follows the flag, a failing thread fails the run ----
import subprocess as _sp          # noqa: E402
import threading                  # noqa: E402
import time                       # noqa: E402

PAR_REPORTS = {"c": LB_RPT, "lb_1995_1995": FILL_RPT2, "lb_997_997": FILL_RPT3}


def _par_docker(tmp_path, calls, reports=None, barrier=None, fail=None, slow=None, mems=None):
    """_fake_docker plus: every moved odb carries its grid in its bytes (the receipt lists their sha256), the moved pass named in `slow` finishes late,
    `barrier` makes the two moved check runs wait for each other (a serial run times out there), `fail` raises in that pass"""
    inner = _fake_docker(tmp_path, reports or PAR_REPORTS, LB_GEO, calls)
    seen = []

    def docker(cmd, **kw):
        if form_step(cmd):
            return
        if mems is not None:
            mems.append(cmd[cmd.index("--memory") + 1])
        name = Path(cmd[-1]).stem
        moved_check = name.startswith("lb_") and cmd[-1].endswith(".tcl")
        if moved_check:
            seen.append(name)
            if barrier is not None:
                barrier.wait(timeout=10)
            if slow and name == slow:
                time.sleep(0.4)
            if fail and name == fail:
                raise _sp.CalledProcessError(7, cmd)
        inner(cmd, **kw)
        if "-python" in cmd and not any(s.endswith("drc_truth_geo.py") for s in cmd):
            out = next(s for s in cmd if s.startswith("OUT=")).split("=", 1)[1]
            scratch = Path(next(s[:-3] for s in cmd if s.endswith(":/w")))
            (scratch / Path(out).name).write_bytes(Path(out).name.encode())            # distinct bytes per grid
    docker.seen = seen
    return docker


def _par_odb(tmp_path):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    return odb


def test_parallel_flag_is_off_by_default_and_exact(monkeypatch):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.delenv(T.PAR_ENV, raising=False)
    assert T.parallel_shifts_enabled() is False
    for v in ("0", "", "true", "yes"):
        monkeypatch.setenv(T.PAR_ENV, v)
        assert T.parallel_shifts_enabled() is False
    monkeypatch.setenv(T.PAR_ENV, "1")
    assert T.parallel_shifts_enabled() is True
    monkeypatch.delenv(T.LOAD_BOX_ENV)
    assert T.parallel_shifts_enabled() is False                                  # without the load-box switch there are no shifted passes
    assert T.parallel_shifts_enabled(True, True) is True and T.parallel_shifts_enabled(True) is False
    monkeypatch.delenv(T.PAR_ENV)
    assert T.parallel_shifts_enabled(None, True) is False


def test_default_run_is_serial_and_asks_32g(tmp_path, monkeypatch):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.delenv(T.PAR_ENV, raising=False)
    calls, mems = [], []
    barrier = threading.Barrier(2, timeout=0.5)                                  # would be passed by a parallel run only
    monkeypatch.setattr(T.subprocess, "check_call", _par_docker(tmp_path, calls, mems=mems))
    started = []
    orig = T.concurrent.futures.ThreadPoolExecutor
    monkeypatch.setattr(T.concurrent.futures, "ThreadPoolExecutor", lambda *a, **k: started.append(1) or orig(*a, **k))
    T.run(_par_odb(tmp_path))
    assert not started and set(mems) == {"32g"}


def test_parallel_result_is_identical_to_serial_and_the_passes_overlap(tmp_path, monkeypatch):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    odb = _par_odb(tmp_path)
    monkeypatch.setattr(T.subprocess, "check_call", _par_docker(tmp_path, []))
    serial = T.run(odb, parallel_shifts=False)
    (tmp_path / "p").mkdir()
    barrier = threading.Barrier(2, timeout=10)
    dk = _par_docker(tmp_path / "p", [], barrier=barrier, slow="lb_1995_1995")       # the first shifted pass ends LAST
    monkeypatch.setattr(T.subprocess, "check_call", dk)
    par = T.run(odb, parallel_shifts=True)
    assert sorted(dk.seen) == ["lb_1995_1995", "lb_997_997"]
    assert par == serial and len(par["load_box"]["pass_odb_sha256"]) == 3          # same verdicts, same receipt (incl. the order of the pass shas)
    assert par["load_box"]["pass_odb_sha256"][1:] == [hashlib_sha(b"lb_1995_1995.odb"), hashlib_sha(b"lb_997_997.odb")]


def hashlib_sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


def test_parallel_env_switch_runs_in_threads_with_50g_containers(tmp_path, monkeypatch):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setenv(T.PAR_ENV, "1")
    mems = []
    monkeypatch.setattr(T.subprocess, "check_call", _par_docker(tmp_path, [], barrier=threading.Barrier(2, timeout=10), mems=mems))
    r = T.run(_par_odb(tmp_path))
    assert set(mems) == {"50g"} and r["load_box"]["passes"][1:] and len(r["load_box"]["pass_odb_sha256"]) == 3


def test_shifted_passes_run_only_when_a_candidate_lies_near_a_line_also_in_parallel(tmp_path, monkeypatch):
    """pass 2 and 3 are fed to the judge together (it needs all three grids); like the serial run, none is made when no candidate is near a line"""
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    rpt = LB_RPT.replace("2.0030", "1.0000")
    geo = [dict(LB_GEO[0], box=[1000, 9000, 1000, 9018])]
    for par in (False, True):
        calls = []
        monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, dict(c=rpt), geo, calls))
        r = T.run(_par_odb(tmp_path), parallel_shifts=par)
        assert len(calls) == 2 and len(r["load_box"]["passes"]) == 1, par


@pytest.mark.parametrize("bad", ["lb_1995_1995", "lb_997_997"])
def test_a_failing_pass_in_a_thread_fails_the_run(tmp_path, monkeypatch, bad):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    calls = []
    dk = _par_docker(tmp_path, calls, fail=bad, slow="lb_1995_1995")
    monkeypatch.setattr(T.subprocess, "check_call", dk)
    with pytest.raises(_sp.CalledProcessError):
        T.run(_par_odb(tmp_path), parallel_shifts=True)
    assert sorted(dk.seen) == ["lb_1995_1995", "lb_997_997"]                     # the sibling was waited for, not abandoned
    monkeypatch.setenv(T.PAR_ENV, "1")
    assert T.main(["--odb", str(_par_odb(tmp_path))]) == 3                       # CLI: a pass failed = exit 3
    assert T.main(["--odb", str(_par_odb(tmp_path)), "--parallel-shifts"]) == 3


def test_parallel_failure_of_the_validation_inside_a_thread_is_not_swallowed(tmp_path, monkeypatch):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    reports = dict(PAR_REPORTS, lb_997_997=FILL_RPT3[:-30])                      # a moved pass with a cut-short report -> ValueError in the thread
    monkeypatch.setattr(T.subprocess, "check_call", _par_docker(tmp_path, [], reports=reports))
    with pytest.raises(ValueError):
        T.run(_par_odb(tmp_path), parallel_shifts=True)


def test_memory_ask_follows_the_flag():
    assert T.admission_gb(False) == 40 and T.admission_gb(True) == 80
    assert T.container_mem_gb(False, 32) == 32 and T.container_mem_gb(True, 32) == 50 and T.container_mem_gb(True, 64) == 64


def test_signoff_asks_the_admission_for_two_passes_only_with_the_flag(tmp_path, monkeypatch):
    import signoff as S
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"x")
    got = []
    monkeypatch.setattr(T, "run", lambda *a, **k: got.append((a, k)) or dict(odb_sha256=SHA, real_candidates=0))
    monkeypatch.setattr(S.Path, "is_file", lambda self: True)
    monkeypatch.setenv("OT_STAGE1_DRC_TRUTH", "1")
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    disc = dict(odb=str(odb), base=str(tmp_path))
    monkeypatch.delenv(T.PAR_ENV, raising=False)
    S.drc_truth_check(disc, SHA)
    monkeypatch.setenv(T.PAR_ENV, "1")
    S.drc_truth_check(disc, SHA)
    (a0, k0), (a1, k1) = got
    assert k0["docker"][:3] == ("/usr/local/bin/ot-heavy", "--mem", "40") and k0["mem"] == 32
    assert k1["docker"][:3] == ("/usr/local/bin/ot-heavy", "--mem", "80") and k1["mem"] == 50


def test_cli_flag_turns_the_parallel_mode_on_and_without_it_nothing_changes(tmp_path, monkeypatch):
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.delenv(T.PAR_ENV, raising=False)
    odb = _par_odb(tmp_path)
    for argv, want in (([], "32g"), (["--parallel-shifts"], "50g")):
        mems = []
        monkeypatch.setattr(T.subprocess, "check_call", _par_docker(tmp_path, [], mems=mems))
        T.main(["--odb", str(odb)] + argv)
        assert set(mems) == {want}, argv


# --- Min Step (a class only the comparison of all grids can judge) seen by ONE grid away from its lines: undecided, kept real, never a stop ---
def _ms(box, layer="M8", rule="Min Step"):
    return dict(rule=rule, srcs=["net:n7"], box=list(box), layer=layer)


MS_BOX = [10100, 9000, 10100, 9018]       # > 60 nm from the load-box lines of grids 1 and 2 (checked below)


def _ms_rpt(rule="Min Step", layer="M8"):
    return "violation type: %s\n srcs: net:n7\n bbox = (10.1000, 9.0000) - (10.1000, 9.0180) on Layer %s\n" % (rule, layer)


def test_minstep_box_is_off_the_lines_of_every_grid():
    assert all(T.load_box_dist(MS_BOX, g) > T.LB_TOL for g in (G1, G2, (997, 570, 997, 570)))


def test_judge_minstep_seen_by_one_grid_is_undecided_not_an_anomaly():
    for grids in ([(G1, [_ms(MS_BOX)]), (G2, []), ((997, 570, 997, 570), [])],            # grid 1 alone
                  [(G1, []), (G2, [_ms(MS_BOX)]), ((997, 570, 997, 570), [])]):           # a moved grid alone
        out, anomalies = T.load_box_judge(grids)
        assert anomalies == [] and [v for v, _ in out.values()] == ["UNDECIDED"]


def test_judge_minstep_in_two_or_three_grids_is_as_before():
    g3 = (997, 570, 997, 570)
    out, anomalies = T.load_box_judge([(G1, [_ms(MS_BOX)]), (G2, [_ms(MS_BOX)]), (g3, [_ms(MS_BOX)])])
    assert anomalies == [] and [v for v, _ in out.values()] == ["REAL"]
    out, anomalies = T.load_box_judge([(G1, [_ms(MS_BOX)]), (G2, [_ms(MS_BOX)]), (g3, [])])          # two of three: still the stop, as before
    assert len(anomalies) == 2 and [v for v, _ in out.values()] == ["ANOMALY"]


def test_judge_other_single_grid_classes_still_stop():
    for rule in ("Metal Spacing", "Corner Spacing", "Min Width"):
        _, anomalies = T.load_box_judge([(G1, [_ms(MS_BOX, rule=rule)]), (G2, []), ((997, 570, 997, 570), [])])
        assert len(anomalies) == 1, rule


@pytest.mark.parametrize("where", ["grid1", "grid2", "grid3"])
def test_minstep_in_one_grid_run_completes_writes_json_and_counts_real(tmp_path, monkeypatch, where):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    ms = _ms_rpt()
    reps = {"c": LB_RPT + (ms if where == "grid1" else ""), "lb_1995_1995": FILL_RPT2 + (ms if where == "grid2" else ""), "lb_997_997": FILL_RPT3 + (ms if where == "grid3" else "")}
    geo = LB_GEO + ([dict(rule="Min Step", srcs=["net:n7"], box=MS_BOX, layer="M8", near=[])] if where == "grid1" else [])
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, reps, geo, []))
    out = tmp_path / "res.json"
    assert T.main(["--odb", str(odb), "--out", str(out)]) == 1                       # run finished: json written, exit 1 (real / undecided), not 2
    r = json.loads(out.read_text())
    lb = r["load_box"]
    rows = [x for x in lb["rows"] if x["rule"] == "Min Step"]
    assert len(rows) == 1 and rows[0]["verdict"] == "UNDECIDED" and rows[0]["layer"] == "M8" and rows[0]["box"] == MS_BOX
    assert rows[0]["reported"] == [where == "grid1", where == "grid2", where == "grid3"]          # which grid(s) saw it; no unit data in the row
    assert lb["undecided_kept_real"] >= 1 and lb["dismissed"] == 1 and all(d["rule"] != "Min Step" for d in lb["dismissed_markers"])
    assert lb["real_after"] == lb["real_before"] - lb["dismissed"] == r["real_candidates"] == 1
    assert r["class_l"] == 1                                                         # the EOL row is still dismissed as before
    assert r["report_markers"] == lb["passes"][0]["markers"] + lb["shifted_only_undecided"] == sum(r[k] for k in ("class_a", "class_b", "class_c", "class_d", "class_e", "class_l", "real_candidates"))
    assert lb["shifted_only_undecided"] == (0 if where == "grid1" else 1)


def test_minstep_in_two_grids_unchanged_in_a_run(tmp_path, monkeypatch):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    ms = _ms_rpt()
    geo = LB_GEO + [dict(rule="Min Step", srcs=["net:n7"], box=MS_BOX, layer="M8", near=[])]
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT + ms, "lb_1995_1995": FILL_RPT2 + ms, "lb_997_997": FILL_RPT3 + ms}, geo, []))
    r = T.run(odb)                                                                    # all three grids: REAL, as before
    row = [x for x in r["load_box"]["rows"] if x["rule"] == "Min Step"][0]
    assert row["verdict"] == "REAL" and r["load_box"]["shifted_only_undecided"] == 0 and r["load_box"]["undecided_kept_real"] == 0
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT + ms, "lb_1995_1995": FILL_RPT2 + ms, "lb_997_997": FILL_RPT3}, geo, []))
    with pytest.raises(T.LoadBoxStop):                                                # two grids of three: the stop of before
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 2


# --- review 4: the guards of the Min Step exception, each with a test that turns red when the guard goes ---
def _off_all_lines(box):
    """shift a box (x and y alike) until it is more than LB_TOL from the lines of all three grids; -> (box, offset)"""
    for d in range(0, 4000, 10):
        b = [box[0] + d, box[1] + d, box[2] + d, box[3] + d]
        if all(T.load_box_dist(b, g) > T.LB_TOL for g in (G1, G2, G3)):
            return b, d
    raise AssertionError("no offset")


def test_single_grid_marker_of_another_rule_away_from_its_line_still_stops():
    for rule in ("Short", "Lef58EolKeepOut", "Metal Spacing", "Min Width", "Corner Spacing", "Min Area"):
        _, anomalies = T.load_box_judge([(G1, [_ms(MS_BOX, rule=rule)]), (G2, []), (G3, [])])
        assert len(anomalies) == 1, rule
        _, anomalies = T.load_box_judge([(G1, []), (G2, [_ms(MS_BOX, rule=rule)]), (G3, [])])
        assert len(anomalies) == 1, rule
    assert T.LB_ALLGRID_RULES == ("Min Step",)


@pytest.mark.parametrize("x,one_grid", [(2060, False), (2061, True)])
def test_minstep_boundary_exactly_at_lb_tol_takes_the_normal_path(x, one_grid):
    box = [x, 9000, x, 9018]
    assert T.load_box_dist(box, G1) == (60 if x == 2060 else 61)
    out, anomalies = T.load_box_judge([(G1, [_ms(box)]), (G2, [fill(2)]), (G3, [fill(3)])])
    v, det = out[("Min Step", "M8", tuple(box))]
    assert not anomalies and v == "UNDECIDED" and bool(det.get("one_grid")) is one_grid        # 60 nm: the 46..60 nm undecided of before; 61 nm: the new rule


def test_minstep_on_its_line_in_one_grid_is_judged_as_before():
    out, anomalies = T.load_box_judge([(G1, [_ms(ON_LINE)]), (G2, [fill(2)]), (G3, [fill(3)])])
    v, det = out[("Min Step", "M8", tuple(ON_LINE))]
    assert not anomalies and v == "ARTEFACT" and "one_grid" not in det                # near a line: the normal dismissal path, not the exception
    assert T.load_box_judge([(G1, [_ms(ON_LINE)]), (G2, []), (G3, [])])[0][("Min Step", "M8", tuple(ON_LINE))][0] == "UNDECIDED"   # empty moved grids: undecided as before


def _classd_geo(box):
    return dict(rule="Min Step", srcs=["net:n7"], box=box, layer="M3", near=[S([box[0], box[1] - 70, box[2], box[1] - 5], "wire", "n7"), S([box[0], box[1] - 30, box[2], box[1]], "via", "n7")])


def test_classd_minstep_in_one_grid_becomes_an_undecided_row_that_blocks_clean(tmp_path, monkeypatch):
    box, _ = _off_all_lines([656136, 109715, 656154, 109724])
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    rpt = "violation type: Min Step\n srcs: net:n7\n bbox = (%.4f, %.4f) - (%.4f, %.4f) on Layer M3\n" % tuple(v / 1000 for v in box)
    geo = LB_GEO + [_classd_geo(box)]
    monkeypatch.setenv(T.LOAD_BOX_ENV, "1")
    # control: all three grids report it -> class D as the geometry says, nothing undecided, clean
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": rpt, "lb_1995_1995": rpt, "lb_997_997": rpt}, [dict(_classd_geo(box))], []))
    # (no REAL-CANDIDATE near a line -> no moved pass at all: the receipt stays as without the exception)
    r0 = T.run(odb)
    assert r0["class_d"] == 1 and r0["real_candidates"] == 0
    # one grid only (grid 1), with a candidate near a line that starts the moved passes
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT + rpt, "lb_1995_1995": FILL_RPT2, "lb_997_997": FILL_RPT3}, geo, []))
    out = tmp_path / "res.json"
    assert T.main(["--odb", str(odb), "--out", str(out)]) == 1
    r = json.loads(out.read_text())
    lb = r["load_box"]
    assert r["class_d"] == 0 and r["class_l"] == 1 and r["real_candidates"] == 1 and lb["undecided_kept_real"] == 1 and lb["real_after"] == 1 and lb["real_before"] == 2
    row = [x for x in lb["rows"] if x["rule"] == "Min Step"][0]
    assert row["verdict"] == "UNDECIDED" and row["layer"] == "M3" and row["box"] == box and row["reported"] == [True, False, False]
    assert r["report_markers"] == lb["passes"][0]["markers"] and lb["shifted_only_undecided"] == 0
    # the same marker in two of three grids: the stop of main, unchanged
    monkeypatch.setattr(T.subprocess, "check_call", _fake_docker(tmp_path, {"c": LB_RPT + rpt, "lb_1995_1995": FILL_RPT2 + rpt, "lb_997_997": FILL_RPT3}, geo, []))
    with pytest.raises(T.LoadBoxStop):
        T.run(odb)
    assert T.main(["--odb", str(odb)]) == 2


# ---- wire form (12-25): wires that the router's DRC reads on another layer than the database holds ------------------------------------------
def _form_docker(cmds, nets=None, result=None):
    def docker(cmd, **kw):
        cmds.append(cmd)
        if form_step(cmd, nets):
            if result is not None:
                (Path(next(x[:-3] for x in cmd if str(x).endswith(":/w"))) / "wire_form.json").write_text(result)
            return
        scratch = Path(next(x[:-3] for x in cmd if str(x).endswith(":/w")))
        (scratch / "c.rpt").write_text("")
    return docker


@pytest.mark.parametrize("load_box", ["", "1"])
@pytest.mark.parametrize("kind,words", [("wrong_layer", "n1 after VIA67 on M6 read as M7"), ("unread_patch", "n1 after VIA67 on M6 patch not read")])
def test_misread_wire_stops_before_the_drc_and_names_net_and_layer(tmp_path, monkeypatch, capsys, load_box, kind, words):
    odb, cmds = tmp_path / "x.odb", []
    odb.write_bytes(b"db")
    monkeypatch.setenv(T.LOAD_BOX_ENV, load_box)
    monkeypatch.setattr(T.subprocess, "check_call", _form_docker(cmds, {kind: 1}))
    assert T.main(["--odb", str(odb), "--out", str(tmp_path / "r.json")]) == 2
    out = capsys.readouterr().out
    assert "NOT PROVABLE" in out and words in out and "no rebuild" in out
    assert len(cmds) == 1 and not (tmp_path / "r.json").exists()          # check_drc did not run, no count was written


@pytest.mark.parametrize("result", ["{}", '{"nets": {"wrong_layer": 0}, "wires": 1, "first": []}', ""])
def test_a_scan_without_a_whole_result_gives_no_count(tmp_path, monkeypatch, result):
    odb = tmp_path / "x.odb"
    odb.write_bytes(b"db")
    monkeypatch.setattr(T.subprocess, "check_call", _form_docker([], result=result))
    with pytest.raises((ValueError, KeyError)):
        T.run(odb)


def test_clean_scan_is_recorded_in_the_result(tmp_path, monkeypatch):
    odb = tmp_path / "x.odb"
    odb.write_bytes(b"db")
    monkeypatch.setattr(T.subprocess, "check_call", _form_docker([]))
    r = T.run(odb)
    assert r["real_candidates"] == 0 and r["wire_form"]["nets"] == {"wrong_layer": 0, "unread_patch": 0} and r["wire_form"]["wires"] == 3
