"""pin_track.py (PINTRACK-1219): placed hard-macro M6 / M7 signal pins on the track grid, plan gate and kit preflight.

    python3 -m pytest -q tools/die_plan/test_pin_track.py

One synthetic master, deliberately NOT square (W 10 = 0.016 mod 0.064, H 6.432 = 0.032 mod 0.064, so a W / H swap moves a pin's
phase): signal pin `a` on M6 centred at (0.25, 1.056) -- y = 0.032 + 16 x 0.064, its RECT written with a MASK prefix -- and `b` on
M7 centred at (2.080, 6.182) -- x = 0.032 + 32 x 0.064.  A VDD (POWER, M6) and a VSS (GROUND, M7) pin sit off track on purpose:
PG pins are not judged.  At R0 an origin on the 0.064 lattice puts both signal pins on track; at MX the M6 pin lands at
oy + 6.432 - 1.056 = oy + 5.376, i.e. 0.032 off at oy = 0 and on track at oy = 0.032 mod 0.064."""
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402
import kit_preflight as KP  # noqa: E402
import pin_track as PT  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO ot_xr
  CLASS BLOCK ;
  SIZE 10 BY 6.432 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M6 ;
        RECT MASK 1 0 1.040 0.5 1.072 ;
    END
  END a
  PIN b
    DIRECTION OUTPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 2.064 5.932 2.096 6.432 ;
    END
  END b
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M6 ;
        RECT 0 3.000 10 3.300 ;
    END
  END VDD
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M7 ;
        RECT 4.900 0 5.100 6.432 ;
    END
  END VSS
  OBS
    LAYER M6 ;
      RECT 1 1 9 5 ;
  END
END ot_xr
END LIBRARY
"""
SPEC = PT.lef_masters(LEF)["ot_xr"]
GRID = dict(PT.DEFAULT_GRID)


def test_lef_reads_signal_pins_only_with_size_and_mask_prefix():
    w, h, pins = SPEC
    assert (w, h) == (10.0, 6.432)
    assert [(p, l, round(x, 4), round(y, 4)) for p, l, x, y in pins] == [("a", "M6", 0.25, 1.056), ("b", "M7", 2.08, 6.182)]


# Residues at origin (0, 0), derived by hand from the DEF orientation definitions, pin a (M6, judged on y) and b (M7, judged on x):
#   R0 (cx, cy)        a.y 1.056 -> 0        b.x 2.080 -> 0
#   MX (cx, H-cy)      a.y 5.376 -> 0.032    b.x 2.080 -> 0
#   MY (W-cx, cy)      a.y 1.056 -> 0        b.x 7.920 -> 0.016
#   R180 (W-cx, H-cy)  a.y 5.376 -> 0.032    b.x 7.920 -> 0.016
#   R90 (H-cy, cx)     a.y 0.250 -> 0.026    b.x 0.250 -> 0.026
#   R270 (cy, W-cx)    a.y 9.750 -> 0.054    b.x 6.182 -> 0.006
#   MXR90 (cy, cx)     a.y 0.250 -> 0.026    b.x 6.182 -> 0.006
#   MYR90 (H-cy, W-cx) a.y 9.750 -> 0.054    b.x 0.250 -> 0.026
EXPECTED = {"R0": (0, 0), "MX": (0.032, 0), "MY": (0, 0.016), "R180": (0.032, 0.016), "R90": (0.026, 0.026),
            "R270": (0.054, 0.006), "MXR90": (0.026, 0.006), "MYR90": (0.054, 0.026)}


@pytest.mark.parametrize("orient", sorted(EXPECTED))
def test_every_orientation_places_the_pins_where_def_puts_them(orient):
    off, n = PT.judge(SPEC, 0.0, 0.0, orient, GRID)
    got = (next(iter(off.get("M6", {0: 1}))), next(iter(off.get("M7", {0: 1}))))
    assert n == 2 and got == EXPECTED[orient], (orient, off)


def test_unknown_orientation_is_an_error_not_a_pass():
    with pytest.raises(ValueError):
        PT.place_point(0.0, 0.0, 0.0, 0.0, "N", 1.0, 1.0)


# ---------------------------------------------------------------- plan gate

def _plan(tmp_path, origin, offset, orient="R0"):
    (tmp_path / "lef").mkdir(exist_ok=True)
    (tmp_path / "lef" / "ot_xr.lef").write_text(LEF)
    pd = tmp_path / "physical" / "die_plan" / "p"
    pd.mkdir(parents=True, exist_ok=True)
    raw = {"die": {"name": "d"}, "partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "ot_xr", "lef": "lef/ot_xr.lef", "origin_um": origin, "track_offset_um": offset,
         "orient": orient, "outline_um": [10, 6.432]}]}}}
    (pd / "plan.json").write_text(json.dumps(raw))
    return raw, str(pd / "plan.json")


def fails(lines):
    return [x for x in lines if x.startswith("FAIL")]


def test_plan_on_grid_passes(tmp_path):
    out = PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.0]))
    assert fails(out) == [] and "LIST PINTRACK judged=1 unjudged=0 (0 LEF/module pair(s) not read)" in out, out
    assert f"LIST PINTRACK-LEF-SOURCE plan dir {tmp_path}: 1 LEF(s)" in out, out      # where the view was read from is recorded


def test_plan_off_grid_m6_is_refused_with_the_fixing_track_offset(tmp_path):
    out = fails(PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.032])))
    assert len(out) == 1, out
    line = out[0]
    assert line.startswith("FAIL PINTRACK t9: hard core u_c.u_xr (ot_xr R0) placed at (6.4, 6.432)"), line
    assert "1 of 2 M6/M7 signal pins on M6 off the M6 track grid (0.032 + 0.064k um; offset 0.032 um x1)" in line
    assert "track_offset_um[1] 0.032 -> 0 (or 0.064)" in line
    assert "M7" not in line.split("fix:")[1]
    assert GP.token_class(line.split()[1]) is None             # a blocking class, not filed report-only


def test_plan_off_grid_m7_names_the_x_offset(tmp_path):
    out = fails(PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.108, 0.0])))
    assert len(out) == 1 and "on M7 off the M7 track grid" in out[0] and "offset 0.044 um x1" in out[0], out
    assert "track_offset_um[0] 0.108 -> 0.064 (or 0.128)" in out[0]


def test_plan_mx_orientation(tmp_path):
    # MX mirrors y with H (6.432, not W): the M6 pin sits at oy + 5.376.  oy = 6.432 is on track at MX and 0.032 off at R0.
    assert fails(PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.032], "MX"))) == []
    out = fails(PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.0], "MX")))
    assert len(out) == 1 and "(ot_xr MX)" in out[0] and "offset 0.032 um x1" in out[0], out
    assert "track_offset_um[1] 0 -> 0.032" in out[0]


def test_plan_unknown_orientation_is_refused(tmp_path):
    out = fails(PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.0], "N")))
    assert out == ["FAIL PINTRACK t9: hard core u_c.u_xr (ot_xr) orientation 'N' is not a DEF orientation: M6/M7 pin track "
                   "grid NOT judged"], out


def test_plan_missing_lef_warns_unjudged_with_its_count(tmp_path):
    # review round 2, option i: the plan gate cannot read the view, so it WARNs with counts; the kit preflight is the hard gate
    raw, plan = _plan(tmp_path, [6.4, 6.4], [0.0, 0.0])
    raw["partition_types"]["t9"]["hard_cores"][0]["lef"] = "lef/gone.lef"
    raw["partition_types"]["t1"] = {"hard_cores": [dict(raw["partition_types"]["t9"]["hard_cores"][0], inst="u_b")]}
    out = PT.plan_findings(raw, plan)
    assert fails(out) == [], out
    assert [x for x in out if x.startswith("WARN")] == [
        "WARN PINTRACK-UNJUDGED ot_xr: hard-core LEF lef/gone.lef not found (2 core(s) in t1, t9): M6/M7 pin track grid NOT "
        "judged here (kit preflight macro_pin_track judges the placed macro); put the view in the gate tree (--tree / $OT_REPO / "
        "$OT_REPO_ROOT) or fix the plan lef path"], out
    assert "LIST PINTRACK judged=0 unjudged=2 (1 LEF/module pair(s) not read)" in out


def _two_macro_lef():
    return LEF.replace("END LIBRARY\n", LEF.split("VERSION 5.8 ;\n", 1)[1].replace("ot_xr", "ot_xr2"))


def _single_macro_plan(tmp_path, macro, lef_name, module):
    """a plan core of `module` whose LEF `lef/<lef_name>` holds ONE MACRO `macro` (the off-track fixture pin set, y +0.032)"""
    tmp_path.mkdir(parents=True, exist_ok=True)
    raw, plan = _plan(tmp_path, [6.4, 6.4], [0.0, 0.032])
    (tmp_path / "lef" / lef_name).write_text(LEF.replace("ot_xr", macro))
    raw["partition_types"]["t9"]["hard_cores"][0].update(module=module, lef=f"lef/{lef_name}")
    return raw, plan


def test_plan_module_resolves_to_its_xoff_variant_macro(tmp_path):
    # ot_hdc_v41x_attn_tr_x cores read a LEF whose one MACRO is named <module>_xoffN: that MACRO is the view, judged
    # (the file name does not name the module here, so the MACRO-name prefix alone decides)
    out = PT.plan_findings(*_single_macro_plan(tmp_path, "ot_attn_x_xoff8", "views_8.lef", "ot_attn_x"))
    assert len(fails(out)) == 1 and fails(out)[0].startswith("FAIL PINTRACK t9: hard core u_c.u_xr (ot_attn_x R0)"), out
    # the LEF file basename names the module, the MACRO another variant spelling: judged too
    out = PT.plan_findings(*_single_macro_plan(tmp_path / "b", "attn_x_v8", "ot_attn_x_v8.lef", "ot_attn_x"))
    assert len(fails(out)) == 1, out


def test_plan_renamed_copy_of_another_macro_stays_unjudged(tmp_path):
    # R3-F1: a copy of the xrt1 view renamed totally_other_macro, in a LEF of that name, is NOT ot_s81sl_xrt1: never judged as it
    raw, plan = _single_macro_plan(tmp_path, "totally_other_macro", "totally_other_macro.lef", "ot_s81sl_xrt1")
    out = PT.plan_findings(raw, plan)
    assert fails(out) == [], out
    assert ("WARN PINTRACK-UNJUDGED ot_s81sl_xrt1: hard-core LEF lef/totally_other_macro.lef has no MACRO ot_s81sl_xrt1 (its only "
            "MACRO totally_other_macro is not named after it)") in "\n".join(out), out
    assert "LIST PINTRACK judged=0 unjudged=1 (1 LEF/module pair(s) not read)" in out


@pytest.mark.parametrize("macro, lef_name, module", [
    # #366 review: a bare prefix is not a name -- after the module there must be '_', '.' or the end
    ("ot_s81sl_xrt10", "ot_s81sl_xrt10.lef", "ot_s81sl_xrt1"),
    ("ot_hdc_v41x_attn_tr_x16_bb", "ot_hdc_v41x_attn_tr_x16_bb.lef", "ot_hdc_v41x_attn_tr_x"),
    ("ot_hdc_v41x_attn_tr_xy", "ot_hdc_v41x_attn_tr_xy.lef", "ot_hdc_v41x_attn_tr_x"),
    ("views_a", "ot_s81sl_xrt10.lef", "ot_s81sl_xrt1"),                  # the LEF basename alone is a bare prefix
])
def test_plan_bare_prefix_of_another_name_stays_unjudged(tmp_path, macro, lef_name, module):
    out = PT.plan_findings(*_single_macro_plan(tmp_path, macro, lef_name, module))
    assert fails(out) == [], out
    assert any(x.startswith(f"WARN PINTRACK-UNJUDGED {module}: hard-core LEF lef/{lef_name} has no MACRO {module} (its only MACRO "
                            f"{macro} is not named after it)") for x in out), out


@pytest.mark.parametrize("macro, lef_name", [
    ("ot_attn_x_xoff16", "views_16.lef"),      # MACRO name: module + '_'
    ("views_a", "ot_attn_x.lef"),              # LEF basename: module + '.'
    ("views_b", "ot_attn_x_xoff24.lef"),       # LEF basename: module + '_'
])
def test_plan_names_after_the_module_at_a_boundary_are_judged(tmp_path, macro, lef_name):
    out = PT.plan_findings(*_single_macro_plan(tmp_path, macro, lef_name, "ot_attn_x"))
    assert len(fails(out)) == 1 and fails(out)[0].startswith("FAIL PINTRACK t9: hard core u_c.u_xr (ot_attn_x R0)"), out


def test_plan_two_macros_none_named_after_the_module_stay_unjudged(tmp_path):
    raw, plan = _plan(tmp_path, [6.4, 6.4], [0.0, 0.032])
    (tmp_path / "lef" / "ot_xr.lef").write_text(_two_macro_lef())
    raw["partition_types"]["t9"]["hard_cores"][0]["module"] = "ot_xr_logical"
    out = PT.plan_findings(raw, plan)
    assert fails(out) == [] and any(x.startswith("WARN PINTRACK-UNJUDGED ot_xr_logical: hard-core LEF lef/ot_xr.lef has no MACRO "
                                                 "ot_xr_logical (2 MACROs)") for x in out), out
    raw["partition_types"]["t9"]["hard_cores"][0]["module"] = "ot_xr2"         # named MACRO of a multi-MACRO LEF
    assert len(fails(PT.plan_findings(raw, plan))) == 1


def _plan_elsewhere(tmp_path):
    """the plan in one directory, the LEF only under another tree (not a parent of the plan)"""
    views = tmp_path / "views"
    (views / "lef").mkdir(parents=True)
    (views / "lef" / "ot_xr.lef").write_text(LEF)
    pd = tmp_path / "plans"
    pd.mkdir()
    raw = {"die": {"name": "d"}, "partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "ot_xr", "lef": "lef/ot_xr.lef", "origin_um": [6.4, 6.4], "track_offset_um": [0.0, 0.032],
         "orient": "R0"}]}}}
    (pd / "plan.json").write_text(json.dumps(raw))
    return raw, str(pd / "plan.json"), views


def test_plan_gate_reads_views_from_tree_and_ot_repo(tmp_path, monkeypatch):
    raw, plan, views = _plan_elsewhere(tmp_path)
    monkeypatch.delenv("OT_REPO", raising=False)
    monkeypatch.setenv("OT_REPO_ROOT", str(tmp_path / "nowhere"))
    assert fails(PT.plan_findings(raw, plan)) == []                    # not found anywhere: WARN only
    out = PT.plan_findings(raw, plan, tree=str(views))                 # --tree
    assert len(fails(out)) == 1 and f"LIST PINTRACK-LEF-SOURCE --tree {views}: 1 LEF(s)" in out, out
    monkeypatch.setenv("OT_REPO", str(views))                          # $OT_REPO
    out = PT.plan_findings(raw, plan)
    assert len(fails(out)) == 1 and f"LIST PINTRACK-LEF-SOURCE $OT_REPO {views}: 1 LEF(s)" in out, out
    assert any(x.startswith(f"LIST PINTRACK-LEF-SEARCH --tree=- $OT_REPO={views} ") for x in out), out


def test_plan_grid_comes_from_die_layers(tmp_path):
    raw, plan = _plan(tmp_path, [6.4, 6.4], [0.0, 0.032])
    raw["die"]["layers"] = [{"name": "M6", "dir": "H", "pitch_um": 0.064, "offset_um": 0.0}]
    assert fails(PT.plan_findings(raw, plan)) == []    # M6 tracks at 0.064 k: y 6.432 + 1.056 = 7.488 is on track, M7 unchanged


# ---------------------------------------------------------------- kit preflight

def _kit(tmp_path, x, y, orient="R0", master_by="plan", lef=True, tracks=None, place=None, extra_lef=False):
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    cfg = "export DESIGN_NAME = top\nexport MACRO_PLACEMENT_TCL = /work/macro_place.tcl\n"
    if lef and not extra_lef:
        (kit / "macros" / "ot_xr.lef").write_text(LEF)
    if extra_lef:
        (kit / "extra").mkdir()
        (kit / "extra" / "ot_xr.lef").write_text(LEF)
        cfg += "export ADDITIONAL_LEFS = /work/extra/ot_xr.lef\n"
    (kit / "config.mk").write_text(cfg)
    (kit / "macro_place.tcl").write_text(
        place if place is not None else
        f"place_macro -macro_name {{u_c.u_xr}} -location {{{x:.4f} {y:.4f}}} -orientation {orient} -exact\n")
    if tracks is not None:
        (kit / "make_tracks.tcl").write_text(tracks)
    plan = None
    if master_by == "plan":
        (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
        plan = tmp_path / "plan.json"
        plan.write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
            {"inst": "u_c.u_xr", "module": "ot_xr", "lef": "x", "origin_um": [x, y], "outline_um": [10, 6.432]}]}}}))
    elif master_by == "netlist":
        v = kit / "run" / "results" / "asap7" / "top" / "base"
        v.mkdir(parents=True)
        (v / "1_2_yosys.v").write_text("module top ();\n  ot_xr \\u_c.u_xr  (\n    .a(n1)\n  );\nendmodule\n")
    return kit, (str(plan) if plan else None)


def test_kit_on_grid_passes(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.4)
    info = {}
    assert PT.kit_errors(kit, plan=plan, info=info) == []
    assert info["m6_m7_pins"] == 2 and info["masters_from"] == {"plan": 1}


def test_kit_off_grid_is_refused(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432)                     # y shifted 0.032: the M6 pin half a pitch off
    errs = PT.kit_errors(kit, plan=plan)
    assert len(errs) == 1, errs
    assert errs[0].startswith("u_c.u_xr (ot_xr R0) at (6.4, 6.432): 1 of 2 M6/M7 signal pins on M6 off the M6 track grid "
                              "(0.032 + 0.064k um; offset 0.032 um x1) [tracks: default]"), errs[0]
    assert "move y 6.432 -> 6.4 or 6.464" in errs[0]


def test_kit_mx_orientation_and_kit_tracks(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432, "MX")
    assert PT.kit_errors(kit, plan=plan) == []
    # the kit's own make_tracks wins over the default: M6 tracks at 0.016 + 0.064 k put the MX pin 0.016 off
    kit2, plan2 = _kit(tmp_path / "b", 6.4, 6.432, "MX",
                       tracks="make_tracks M6 -x_offset 0.016 -x_pitch 0.064 -y_offset 0.016 -y_pitch 0.064\n")
    errs = PT.kit_errors(kit2, plan=plan2)
    assert len(errs) == 1 and "offset 0.016 um x1" in errs[0] and "[tracks: make_tracks.tcl]" in errs[0], errs


def test_kit_master_from_synthesized_netlist_without_plan(tmp_path):
    kit, _ = _kit(tmp_path, 6.4, 6.432, master_by="netlist")
    info = {}
    errs = PT.kit_errors(kit, info=info)
    assert len(errs) == 1 and errs[0].startswith("u_c.u_xr (ot_xr R0)") and info["masters_from"] == {"netlist": 1}, errs


def test_kit_reads_additional_lefs(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432, extra_lef=True)
    errs = PT.kit_errors(kit, plan=plan)
    assert len(errs) == 1 and "off the M6 track grid" in errs[0], errs


def test_kit_fails_closed_without_master_or_lef(tmp_path):
    kit, _ = _kit(tmp_path, 6.4, 6.4, master_by=None)
    errs = PT.kit_errors(kit)
    assert len(errs) == 1 and "master not found" in errs[0] and "NOT checked" in errs[0], errs
    kit2, plan2 = _kit(tmp_path / "b", 6.4, 6.4, lef=False)
    errs = PT.kit_errors(kit2, plan=plan2)
    assert len(errs) == 1 and "no LEF of master ot_xr in the kit" in errs[0], errs


# F1 (review of PR #345): every form a hand edit can leave must be read or refused, never passed.  The off-track line, rewritten:
@pytest.mark.parametrize("line", [
    "place_macro -orientation R0 -location {6.4 6.432} -macro_name {u_c.u_xr} -exact",      # options reordered
    "place_macro -exact -macro_name u_c.u_xr -location {6.4 6.432}",                         # bare name, no orientation (R0)
    "place_macro -macro_name {u_c.u_xr} \\\n    -location {6.4 6.432} -orientation R0",      # continued line
])
def test_kit_reads_every_literal_form(tmp_path, line):
    kit, plan = _kit(tmp_path, 6.4, 6.432, place="# placed by hand\n" + line + "\n")
    errs = PT.kit_errors(kit, plan=plan)
    assert len(errs) == 1 and errs[0].startswith("u_c.u_xr (ot_xr R0) at (6.4, 6.432)"), errs


@pytest.mark.parametrize("line, why", [
    ("place_macro -macro_name {u_c.u_xr} -location [list 6.4 6.432] -orientation R0", "not literal"),
    ('place_macro -macro_name {u_c.u_xr} -location "6.4 $y" -orientation R0', "not literal"),
    ("place_macro -macro_name {u_c.u_xr} -location {6.4 $y} -orientation R0", "is not two numbers"),
    ("place_macro -macro_name {u_c.u_xr} -location {6.4 6.432} -orientation $o", "not literal"),
    ("place_macro -macro_name {u_c.u_xr} -location {6.4 6.432} -orientation N", "is not a DEF orientation"),
    ("place_macro -macro_name {u_c.u_xr} -location {6.4 6.432} -halo 2", "unexpected word '-halo'"),
    ("place_macro -macro_name {u_c.u_xr} -orientation R0", "no -location"),
    ("set p [place_macro -macro_name {u_c.u_xr} -location {6.4 6.432}]", "is not a command here"),
    ("place_macro -macro_name {u_c.u_xr -location {6.4 6.432}", "unbalanced {"),
])
def test_kit_refuses_a_placement_it_cannot_read(tmp_path, line, why):
    kit, plan = _kit(tmp_path, 6.4, 6.432, place=line + "\n")
    errs = PT.kit_errors(kit, plan=plan)
    assert errs and errs[0].startswith("macro_place.tcl:1: place_macro") and why in errs[0] and "NOT checked" in errs[0], errs


def test_kit_comment_lines_are_not_placements(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.4, place="# place_macro -macro_name {u_c.u_xr} -location {1 1}\n"
                     "place_macro -macro_name {u_c.u_xr} -location {6.4 6.4} -orientation R0 -exact\n")
    assert PT.kit_errors(kit, plan=plan) == []


def test_place_macros_token_count_must_match():
    placed, errs = PT.place_macros("place_macro -macro_name a -location {0 0}; place_macro -macro_name b -location {1 1}\n")
    assert [p[0] for p in placed] == ["a", "b"] and errs == []
    placed, errs = PT.place_macros("puts place_macro\n")
    assert placed == [] and len(errs) == 1 and "not a command here" in errs[0]


@pytest.mark.parametrize("text, want", [
    # ';' and '{' start a command: both placements are read, the second one inside a block ends at its closing '}'
    ("set a 1; place_macro -macro_name a -location {0 0}\n", [("a", 0.0, 0.0, "R0")]),
    ("if {1} {place_macro -macro_name a -location {1 2} -orientation MX}\n", [("a", 1.0, 2.0, "MX")]),
    ("foreach i {1} { place_macro -macro_name a -location {1 2} }\n", [("a", 1.0, 2.0, "R0")]),
])
def test_place_macros_command_positions_and_block_end(text, want):
    placed, errs = PT.place_macros(text)
    assert placed == want and errs == [], (placed, errs)


@pytest.mark.parametrize("text, why", [
    ('place_macro -macro_name "a -location {0 0}\n', 'unbalanced "'),
    ("place_macro -macro_name a -location {0 0} -orientation\n", "unexpected word '-orientation'"),     # option without its value
    ("place_macro -macro_name a -location\n", "unexpected word '-location'"),
    ("place_macro -macro_name a {0 0}\n", "unexpected word '0 0'"),                                     # a value without its option
    ("place_macro -macro_name a -location {0 0} -exact extra\n", "unexpected word 'extra'"),
])
def test_place_macros_refuses_bad_option_words(text, why):
    placed, errs = PT.place_macros(text)
    assert placed == [] and len(errs) == 1 and why in errs[0], (placed, errs)


def test_kit_preflight_prints_the_placements_it_does_not_read(tmp_path, capsys):
    place = ("place_macro -macro_name {u_c.u_xr} -location {6.4 6.4} -orientation R0 -exact\n"
             "set i [odb::dbInst_find $b u_m]; $i setOrient R0; $i setLocation 100 200\n")
    kit, plan = _kit(tmp_path, 6.4, 6.4, place=place)
    assert KP.macro_pin_track(kit, None, plan) == []
    assert ("KIT_PREFLIGHT ADVISORY macro_pin_track: macro_place.tcl also places macros by setLocation / foreach master lists: "
            "those are not judged here") in capsys.readouterr().out


def test_kit_plan_module_not_a_lef_macro_falls_back_to_the_netlist(tmp_path):
    # the plan names the logical module, the kit LEF and netlist the variant master (MACRO ..._xoffN): judged via the netlist
    kit, plan = _kit(tmp_path, 6.4, 6.432, master_by="netlist")
    p = tmp_path / "plan.json"
    (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
    p.write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "ot_xr_logical", "lef": "x", "origin_um": [6.4, 6.432], "outline_um": [10, 6.432]}]}}}))
    info = {}
    errs = PT.kit_errors(kit, plan=str(p), info=info)
    assert len(errs) == 1 and errs[0].startswith("u_c.u_xr (ot_xr R0)") and info["masters_from"] == {"netlist": 1}, errs


def test_kit_missing_macro_place_named_by_config_is_refused(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432)
    (kit / "macro_place.tcl").unlink()
    errs = PT.kit_errors(kit, plan=plan)
    assert errs == ["MACRO_PLACEMENT_TCL /work/macro_place.tcl is not a file in the kit: macro placement and M6/M7 pin track "
                    "grid NOT checked"], errs


def test_kit_without_static_placement_does_not_apply(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432)
    (kit / "macro_place.tcl").unlink()
    (kit / "config.mk").write_text("export DESIGN_NAME = top\n")
    info = {}
    assert PT.kit_errors(kit, plan=plan, info=info) == [] and info["applies"] is False


def test_kit_preflight_runs_it_as_a_blocking_check(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432)
    rec = KP.check(kit, plan=plan)
    row = rec["checks"]["macro_pin_track"]
    assert row["verdict"] == "FAIL" and "off the M6 track grid" in row["errors"][0]
    assert any(i.startswith("macro_pin_track: u_c.u_xr") for i in rec["issues"]) and rec["verdict"] == "FAIL"
    kit2, plan2 = _kit(tmp_path / "b", 6.4, 6.4)
    assert KP.check(kit2, plan=plan2)["checks"]["macro_pin_track"]["verdict"] == "PASS"


def test_kit_preflight_refuses_when_pin_track_is_not_staged(tmp_path, monkeypatch):
    kit, plan = _kit(tmp_path, 6.4, 6.4)
    monkeypatch.setitem(sys.modules, "pin_track", None)          # import pin_track -> ImportError
    errs = KP.macro_pin_track(kit, None, plan)
    assert errs == ["pin_track.py is not staged beside kit_preflight.py: placed macro M6/M7 pin track grid NOT checked "
                    "(re-stage the kit tools)"]


def _gate(tmp_path, offset, monkeypatch=None, crash=False):
    import plan_gate_pre as G
    import test_plan_gate_pre as TG
    tree = tmp_path / "t"
    if not tree.exists():
        TG.mk_tree(tree)
        (tree / "lef").mkdir()
        (tree / "lef" / "ot_xr.lef").write_text(LEF)
    if crash:
        def boom(*_a, **_k):
            raise RuntimeError("checker died")
        monkeypatch.setattr(PT, "plan_findings", boom)
    p = json.loads(TG.plan(tmp_path).read_text())
    p["partition_types"]["ty1"]["hard_cores"] = [{"inst": "u_c.u_xr", "module": "ot_xr", "lef": "lef/ot_xr.lef",
                                                  "origin_um": [6.4, 6.4], "track_offset_um": offset, "orient": "R0"}]
    f = tmp_path / "plan.json"
    f.write_text(json.dumps(p))
    assert "PINTRACK" in G.CLASSES
    return [x for x in TG.chk(tree, f) if "PINTRACK" in x]


def test_plan_gate_pre_runs_pintrack_and_blocks(tmp_path):
    assert _gate(tmp_path, [0.0, 0.0]) == []
    out = _gate(tmp_path, [0.0, 0.032])
    assert len(out) == 1 and out[0].startswith("FAIL PINTRACK ty1: hard core u_c.u_xr (ot_xr R0)"), out


def test_plan_gate_pre_checker_crash_is_a_fail(tmp_path, monkeypatch):
    out = _gate(tmp_path, [0.0, 0.0], monkeypatch, crash=True)
    assert out == ["FAIL PINTRACK not checked: RuntimeError: checker died"], out



# ---- S81 gutter kits (COORD 12-19): the place-stage preflight runs with no plan argument; the kit carries kit_plan.json --------------------------------------
def _kit_with_kit_plan(tmp_path, x, y, **kw):
    kit, plan = _kit(tmp_path, x, y, **kw)
    shutil.copy(plan, kit / "kit_plan.json")                    # the wave copies the plan the kit was generated from into the kit
    return kit, plan


def test_a_kit_with_kit_plan_json_resolves_its_masters_with_no_plan_argument(tmp_path):
    kit, plan = _kit_with_kit_plan(tmp_path, 6.4, 6.4)
    info = {}
    assert PT.kit_errors(kit, info=info) == []                                 # run_kit.sh: no --plan, no --plan-dir
    assert info["masters_from"] == {"plan": 1} and info["plan_from"] == "kit_plan.json"


def test_the_gate_is_unchanged_for_a_judged_macro(tmp_path):
    kit, plan = _kit_with_kit_plan(tmp_path, 6.4, 6.432)                        # off the M6 grid
    errs = PT.kit_errors(kit)
    assert len(errs) == 1 and "off the M6 track grid" in errs[0], errs


def test_without_any_plan_the_check_still_fails_closed(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.4)                                        # no kit_plan.json, no plan argument, no netlist, no RTL
    info = {}
    errs = PT.kit_errors(kit, info=info)
    assert len(errs) == 1 and "master not found" in errs[0] and "plan_from" not in info, errs
    kit2, _ = _kit_with_kit_plan(tmp_path / "b", 6.4, 6.4)
    (kit2 / "kit_plan.json").write_text(json.dumps({"partition_types": {"other": {}}}))      # a kit plan that does not name this kit's type
    errs = PT.kit_errors(kit2)
    assert len(errs) == 1 and "master not found" in errs[0], errs


def test_an_explicit_plan_or_plan_dir_beats_the_kit_plan(tmp_path):
    kit, plan = _kit_with_kit_plan(tmp_path, 6.4, 6.4)
    (kit / "kit_plan.json").write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "not_a_master", "outline_um": [1, 1]}]}}}))     # the kit copy names a master no LEF has
    info = {}
    assert PT.kit_errors(kit, plan=plan, info=info) == [] and "plan_from" not in info    # the explicit plan wins
    d = tmp_path / "pd"
    d.mkdir()
    shutil.copy(plan, d / "die_plan.json")
    info = {}
    assert PT.kit_errors(kit, plan_dir=str(d), info=info) == [] and "plan_from" not in info
    errs = PT.kit_errors(kit)                                                           # with neither: the kit copy, whose master has no LEF
    assert len(errs) == 1 and "no LEF of master not_a_master" in errs[0], errs


def test_kit_preflight_macro_pin_track_gets_the_kit_plan_like_run_kit_sh_runs_it(tmp_path):
    """the exact failing call: kit_preflight.macro_pin_track(kit) on a kit whose masters only the plan names"""
    import kit_preflight as KP
    kit, plan = _kit_with_kit_plan(tmp_path, 6.4, 6.4)
    assert KP.macro_pin_track(kit) == []
    (kit / "kit_plan.json").unlink()
    errs = KP.macro_pin_track(kit)
    assert len(errs) == 1 and "master not found" in errs[0]


def test_a_symlinked_kit_plan_resolves_too(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.4)
    os.symlink(plan, kit / "kit_plan.json")
    assert PT.kit_errors(kit) == []
