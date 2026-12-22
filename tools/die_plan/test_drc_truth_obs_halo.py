"""PG-strap obstruction halo (class H, default OFF, OT_DRC_TRUTH_OBS_HALO=1): real geometry of two measured markers of slw_fe_v1__clfe325744__cl08d14f0d
(db sha256 bbef4a64f1d0...) and a planted 64 nm control.  The rule is NOT accepted by the owner: nothing is credited on it."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_truth as T  # noqa: E402


def S(box, kind, owner):
    return dict(box=box, kind=kind, owner=owner)


# marker 1: strap VDD above the wire; the obstruction is the strap + 16 nm below + 48 nm above (the wire is BELOW the strap's halo? no: ABOVE it: wire y 771536..771568)
# strap VDD 771168-771456, obstruction 771152-771504 (16 below, 48 above); wire starts at 771536: gap to obstruction 32 (the marker), to strap 80 (rule 72)
UP = dict(rule="Metal Spacing", layer="M6", box=[6661, 771504, 6767, 771536], srcs=["net:clknet_a", "obstruction:"],
          near=[S([6516, 771152, 615756, 771504], "bobs", "BLOCK-OBS"), S([6516, 771168, 615756, 771456], "swire", "VDD"),
                S([6672, 771536, 6760, 771568], "wire", "clknet_a")])
# marker 2: obstruction 896016-896368 (48 below... measured: strap VSS 896064-896352) the wire is BELOW it (y 895952..895984)
DOWN = dict(rule="Metal Spacing", layer="M6", box=[205136, 895984, 254255, 896016], srcs=["net:clk_b", "obstruction:"],
            near=[S([6324, 896016, 617712, 896368], "bobs", "BLOCK-OBS"), S([6324, 896064, 617712, 896352], "swire", "VSS"),
                  S([205136, 895952, 254248, 895984], "wire", "clk_b")])


def planted(m, nm=64):
    """the same wire moved so that its gap to the STRAP is nm (a true violation at 64 < 72)"""
    m = copy.deepcopy(m)
    strap = [n for n in m["near"] if n["kind"] == "swire"][0]["box"]
    w = [n for n in m["near"] if n["kind"] == "wire"][0]
    h = w["box"][3] - w["box"][1]
    if w["box"][1] > strap[3]:
        w["box"][1] = strap[3] + nm; w["box"][3] = w["box"][1] + h
    else:
        w["box"][3] = strap[1] - nm; w["box"][1] = w["box"][3] - h
    return m


def verdict(m, on=True):
    return T.classify([m], historical=True, obs_halo=on)


@pytest.mark.parametrize("m", [UP, DOWN])
def test_measured_markers_are_class_h_only_with_the_switch(m):
    assert verdict(m, False)["real_candidates"] == 1 and "class_h" not in verdict(m, False)
    on = verdict(m)
    assert on["class_h"] == 1 and on["real_candidates"] == 0 and on["obs_halo"]["dismissed"][0]["box"] == m["box"]


def test_default_is_off_and_env_switch(monkeypatch):
    monkeypatch.delenv(T.OBS_HALO_ENV, raising=False)
    assert not T.obs_halo_enabled() and T.classify([UP], historical=True)["real_candidates"] == 1
    monkeypatch.setenv(T.OBS_HALO_ENV, "0")
    assert not T.obs_halo_enabled()
    monkeypatch.setenv(T.OBS_HALO_ENV, "1")
    assert T.obs_halo_enabled() and T.classify([UP], historical=True)["class_h"] == 1


@pytest.mark.parametrize("m", [UP, DOWN])
def test_planted_64nm_control_stays_real(m):                       # criterion (c): spacing recomputed against real metal alone
    p = planted(m)
    assert verdict(p)["real_candidates"] == 1 and verdict(p)["class_h"] == 0
    assert T.halo_judge(planted(m, 72))[0] and not T.halo_judge(planted(m, 71))[0]      # exact edge of the 72 nm rule


def _rm(m, kind):
    m = copy.deepcopy(m); m["near"] = [n for n in m["near"] if n["kind"] != kind]; return m


def test_a_every_part_of_the_obstruction_must_be_proven():
    assert not T.halo_judge(_rm(UP, "bobs"))[0] and not T.halo_judge(_rm(UP, "swire"))[0]            # no obstruction / no strap
    for margins in ((40, 16), (48, 24), (48, 48), (16, 16), (0, 0), (48, 0), (16, 48), (48, 16)):                        # not the fixed halo
        m = copy.deepcopy(UP); o = m["near"][0]["box"]; s = m["near"][1]["box"]
        o[1] = s[1] - margins[0]; o[3] = s[3] + margins[1]
        y0 = max(o[3] + 32, s[3] + 80)                                                               # keep marker at the obstruction and the real gap legal:
        m["box"] = [6661, o[3], 6767, y0]; m["near"][2]["box"] = [6672, y0, 6760, y0 + 32]           # only the margin pair can make this real
        assert T.halo_judge(m)[0] == (margins in ((48, 16), (16, 48))), margins
    m = copy.deepcopy(UP); m["near"][0]["box"][2] += 4                                               # longer than the strap
    assert not T.halo_judge(m)[0]
    m = copy.deepcopy(UP)                                                                            # a 30 nm strap (the 72 nm row would not apply)
    m["near"][1]["box"][3] = 771198; m["near"][0]["box"][3] = 771246; m["box"] = [6661, 771246, 6767, 771278]; m["near"][2]["box"] = [6672, 771278, 6760, 771310]
    assert not T.halo_judge(m)[0]
    m["near"][1]["box"][3] = 771202; m["near"][0]["box"][3] = 771250; m["box"] = [6661, 771250, 6767, 771282]; m["near"][2]["box"] = [6672, 771282, 6760, 771314]
    assert T.halo_judge(m)[0]                                                                        # 34 nm: the same geometry is accepted (the gate is the width)
    m = copy.deepcopy(UP); m["near"].append(S([6516, 771152, 615756, 771505], "bobs", "BLOCK-OBS"))   # two different obstructions
    assert not T.halo_judge(m)[0]
    m = copy.deepcopy(UP); m["near"].append(S([6516, 771168, 615756, 771456], "swire", "VSS"))       # two candidate straps
    assert not T.halo_judge(m)[0]


@pytest.mark.parametrize("kind", ["wire", "via", "rect", "swire", "bterm", "ipin", "obs"])
@pytest.mark.parametrize("m", [UP, DOWN])
def test_b_any_metal_in_the_halo_blocks(m, kind):
    obs = [n for n in m["near"] if n["kind"] == "bobs"][0]["box"]; strap = [n for n in m["near"] if n["kind"] == "swire"][0]["box"]
    strip = [obs[0], obs[1], obs[2], strap[1]] if strap[1] - obs[1] == 48 else [obs[0], strap[3], obs[2], obs[3]]
    x = (m["box"][0] + m["box"][2]) // 2
    q = copy.deepcopy(m); q["near"].append(S([x, strip[1], x + 10, strip[3]], kind, "other"))
    assert not T.halo_judge(q)[0]
    t = copy.deepcopy(m); t["near"].append(S([x, strip[1] - 10, x + 10, strip[1]], kind, "other"))   # only touching the halo edge: no area
    assert T.halo_judge(t)[0]


def test_c_a_wire_that_overlaps_the_strap_or_halo_of_a_marker_on_the_strap_is_real():
    m = copy.deepcopy(UP); m["box"] = [6661, 771400, 6767, 771440]                                   # a marker over the strap itself
    assert not T.halo_judge(m)[0]


@pytest.mark.parametrize("field,value", [("rule", "Short"), ("rule", "Corner Spacing"), ("rule", "Lef58EolKeepOut"), ("layer", "M7"), ("layer", "M5"),
                                         ("srcs", ["net:a", "net:b"]), ("srcs", ["net:clknet_a", "inst:u", "obstruction:"]), ("srcs", ["net:clknet_a"]),
                                         ("srcs", ["obstruction:"]), ("box", None)])
def test_only_one_net_spacing_marker_on_m6_against_one_obstruction(field, value):
    m = copy.deepcopy(UP); m[field] = value
    assert not T.halo_judge(m)[0] and T.classify([m], historical=True, obs_halo=True)["real_candidates"] == 1


def test_a_signal_wire_shaped_like_a_strap_is_not_a_strap_and_a_vertical_strap_is_not_judged():
    m = copy.deepcopy(UP); m["near"][1]["kind"] = "wire"
    assert not T.halo_judge(m)[0]
    v = copy.deepcopy(UP); v["near"][0]["box"] = [771152, 6516, 771504, 615756]; v["near"][1]["box"] = [771168, 6516, 771456, 615756]
    assert not T.halo_judge(v)[0]


def test_an_identical_duplicate_obstruction_is_one_constraint_a_different_one_is_not():
    m = copy.deepcopy(UP); m["near"].append(copy.deepcopy(m["near"][0]))        # slw_fe_v2__cle312294d: every obstruction box is in the database twice
    assert T.halo_judge(m)[0]
    m["near"].append(S([6516, 771152, 615756, 771510], "bobs", "BLOCK-OBS"))      # a second, different box at the marker
    assert not T.halo_judge(m)[0]


def test_no_metal_of_the_net_or_marker_away_from_the_obstruction_is_real():
    assert not T.halo_judge(_rm(UP, "wire"))[0]                         # nothing to recompute the spacing on: never waved through
    m = copy.deepcopy(UP); m["box"] = [6661, 771800, 6767, 771832]       # the marker is not at the obstruction
    assert not T.halo_judge(m)[0]


def test_the_real_report_lists_one_obstruction_token_per_loaded_object():
    m = copy.deepcopy(UP); m["srcs"] = ["net:clknet_a"] + ["obstruction:"] * 6                  # as in the measured reports (slw_fe_v2__cle312294d: six)
    assert T.halo_judge(m)[0]
    m["srcs"].append("inst:u1")
    assert not T.halo_judge(m)[0]


def test_default_off_result_is_identical():
    a = T.classify([UP, DOWN], historical=True)
    b = T.classify([UP, DOWN], historical=True, obs_halo=False)
    assert a == b and not any(k in a for k in ("class_h", "obs_halo"))


def test_geo_dump_filters_obstruction_flags():
    src = (Path(__file__).with_name("drc_truth_geo.py")).read_text()
    for need in ("getInstance() is not None", "isSlotObstruction()", "isFillObstruction()", "hasMinSpacing()", "hasEffectiveWidth()", 'OBS_HALO")=="1"'):
        assert need in src


# real geometry dumped by drc_truth_geo.py (OBS_HALO=1) from slw_fe_v2__cle312294d (db sha256 ad1a053eb525...): the diagonal end-of-wire marker, and two plain ones
REAL_DATA = Path(__file__).resolve().parent / "testdata" / "drc_truth_obs_halo_slw_fe_v2_cle312294d.json"


def _real():
    import json
    return json.loads(REAL_DATA.read_text())


@pytest.mark.parametrize("i", [0, 1, 2])
def test_real_dumped_markers_are_class_h_with_the_switch_and_real_without(i):
    m = _real()[i]
    assert len(m["srcs"]) > 2 and any(n["kind"] == "bobs" for n in m["near"])           # six obstruction tokens, duplicate obstruction boxes
    assert T.classify([m])["real_candidates"] == 1
    assert T.classify([m], obs_halo=True)["class_h"] == 1


@pytest.mark.parametrize("i", [0, 1, 2])
def test_real_dumped_markers_planted_halo_metal_or_64nm_wire_stay_real(i):
    m = _real()[i]
    obs = sorted({tuple(n["box"]) for n in m["near"] if n["kind"] == "bobs" and T._oh_touch(n["box"], m["box"])})[0]
    strap = [n["box"] for n in m["near"] if n["kind"] == "swire" and T._oh_strap(list(obs), n["box"])][0]
    q = copy.deepcopy(m)
    if strap[1] - obs[1] < obs[3] - strap[3]:
        strip = [obs[0], strap[3], obs[2], obs[3]]
    else:
        strip = [obs[0], obs[1], obs[2], strap[1]]
    x = max(m["box"][0], obs[0]) + 10
    q["near"].append(S([x, strip[1], x + 20, strip[3]], "rect", "other"))                              # a RECT patch of any net inside the 48 nm halo
    assert T.classify([q], obs_halo=True)["class_h"] == 0
    net = [s[4:] for s in m["srcs"] if s.startswith("net:")][0]
    p = copy.deepcopy(m)
    for n in p["near"]:
        if n["kind"] in ("wire", "rect", "via") and n["owner"] == net:
            h = n["box"][3] - n["box"][1]
            n["box"][1] = (strap[3] + 64) if n["box"][1] >= strap[3] else (strap[1] - 64 - h)
            n["box"][3] = n["box"][1] + h
            w = n["box"][2] - n["box"][0]
            n["box"][0] = max(n["box"][0], strap[0] + 100); n["box"][2] = n["box"][0] + w      # make it face the strap along its run
    assert T.classify([p], obs_halo=True)["class_h"] == 0


# ---- PR-REVIEW 12-22: run() must hand the switch to the geometry dump, and the margin set is exactly two pairs ----
def _run_with(monkeypatch, tmp_path, flag):
    import json
    import test_drc_truth as TT
    calls = []
    rpt = "violation type: Metal Spacing\n srcs: net:clknet_a obstruction:\n bbox = (6.6610, 771.5040) - (6.7670, 771.5360) on Layer M6\n"
    geo = [dict(rule="Metal Spacing", srcs=["net:clknet_a", "obstruction:"], box=UP["box"], layer="M6", near=UP["near"])]
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    monkeypatch.delenv(T.OBS_HALO_ENV, raising=False)
    monkeypatch.delenv(T.LOAD_BOX_ENV, raising=False)
    monkeypatch.setattr(T.subprocess, "check_call", TT._fake_docker(tmp_path, dict(c=rpt), geo, calls))
    res = T.run(odb, obs_halo=flag)
    geo_calls = [c for c in calls if any(s.endswith("drc_truth_geo.py") for s in c)]
    return res, geo_calls


def test_run_hands_the_switch_to_the_geometry_dump_only_when_on(monkeypatch, tmp_path):
    res, geo = _run_with(monkeypatch, tmp_path, True)
    assert len(geo) == 1 and "OBS_HALO=1" in geo[0] and res["class_h"] == 1 and res["real_candidates"] == 0
    res, geo = _run_with(monkeypatch, tmp_path, False)
    assert len(geo) == 1 and not any(s.startswith("OBS_HALO") for s in geo[0]) and "class_h" not in res and res["real_candidates"] == 1


def test_run_reads_the_env_switch(monkeypatch, tmp_path):
    import test_drc_truth as TT
    monkeypatch.setenv(T.OBS_HALO_ENV, "1")
    calls = []
    monkeypatch.setattr(T.subprocess, "check_call", TT._fake_docker(tmp_path, dict(c="violation type: Short\n srcs: net:a net:b\n bbox = (1.0, 1.0) - (1.1, 1.1) on Layer M1\n"), [dict(rule="Short", srcs=["net:a", "net:b"], box=[1000, 1000, 1100, 1100], layer="M1", near=[])], calls))
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"test")
    T.run(odb)
    assert any("OBS_HALO=1" in c for c in calls)


def test_the_margin_set_is_exactly_two_pairs_and_a_third_pair_is_refused():
    assert T.OH_MARGINS == ((48, 16), (16, 48))
    for extra in ((32, 32), (64, 0), (0, 64), (24, 24), (48, 48)):                  # an additional pair that is not a measured halo
        m = copy.deepcopy(UP); o = m["near"][0]["box"]; s = m["near"][1]["box"]
        o[1] = s[1] - extra[0]; o[3] = s[3] + extra[1]
        y0 = max(o[3] + 32, s[3] + 80)
        m["box"] = [6661, o[3], 6767, y0]; m["near"][2]["box"] = [6672, y0, 6760, y0 + 32]
        assert not T.halo_judge(m)[0], extra
