"""pin_track.py (PINTRACK-1219): placed hard-macro M6 / M7 signal pins on the track grid, plan gate and kit preflight.

    python3 -m pytest -q tools/die_plan/test_pin_track.py

One synthetic master, 10 x 10 um: signal pin `a` on M6 centred at y 1.056 (= 0.032 + 16 x 0.064) and `b` on M7 centred at x 2.080
(= 0.032 + 32 x 0.064), and a VDD pin on M6 that is deliberately off track (PG pins are not judged).  At R0 an origin on the 0.064
lattice puts both on track; at MX the M6 pin lands at oy + 10 - 1.056, on track for oy = 0.048 mod 0.064 instead."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402
import kit_preflight as KP  # noqa: E402
import pin_track as PT  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO ot_xr
  CLASS BLOCK ;
  SIZE 10 BY 10 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M6 ;
        RECT 0 1.040 0.5 1.072 ;
    END
  END a
  PIN b
    DIRECTION OUTPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 2.064 9.5 2.096 10 ;
    END
  END b
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M6 ;
        RECT 0 5.000 10 5.300 ;
    END
  END VDD
  OBS
    LAYER M6 ;
      RECT 1 1 9 9 ;
  END
END ot_xr
END LIBRARY
"""


def test_lef_reads_signal_pins_only():
    w, h, pins = PT.lef_masters(LEF)["ot_xr"]
    assert (w, h) == (10.0, 10.0)
    assert sorted((p, l) for p, l, _x, _y in pins) == [("a", "M6"), ("b", "M7")]


# ---------------------------------------------------------------- plan gate

def _plan(tmp_path, origin, offset, orient="R0"):
    (tmp_path / "lef").mkdir(exist_ok=True)
    (tmp_path / "lef" / "ot_xr.lef").write_text(LEF)
    pd = tmp_path / "physical" / "die_plan" / "p"
    pd.mkdir(parents=True, exist_ok=True)
    raw = {"die": {"name": "d"}, "partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "ot_xr", "lef": "lef/ot_xr.lef", "origin_um": origin, "track_offset_um": offset,
         "orient": orient, "outline_um": [10, 10]}]}}}
    (pd / "plan.json").write_text(json.dumps(raw))
    return raw, str(pd / "plan.json")


def test_plan_on_grid_passes(tmp_path):
    assert PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.0])) == []


def test_plan_off_grid_m6_is_refused_with_the_fixing_track_offset(tmp_path):
    out = PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.032]))
    assert len(out) == 1, out
    line = out[0]
    assert line.startswith("FAIL PINTRACK t9: hard core u_c.u_xr (ot_xr R0) placed at (6.4, 6.432)"), line
    assert "1 of 2 M6/M7 signal pins on M6 off the M6 track grid (0.032 + 0.064k um; offset 0.032 um x1)" in line
    assert "track_offset_um[1] 0.032 -> 0 (or 0.064)" in line
    assert "M7" not in line.split("fix:")[1]
    assert GP.token_class(line.split()[1]) is None             # a blocking class, not filed report-only


def test_plan_off_grid_m7_names_the_x_offset(tmp_path):
    out = PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.108, 0.0]))
    assert len(out) == 1 and "on M7 off the M7 track grid" in out[0] and "offset 0.044 um x1" in out[0], out
    assert "track_offset_um[0] 0.108 -> 0.064 (or 0.128)" in out[0]


def test_plan_mx_orientation(tmp_path):
    # MX mirrors y: the M6 pin sits at oy + 10 - 1.056.  oy = 6.448 is on track at MX and 0.048 off at R0.
    assert PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.048], "MX")) == []
    out = PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.048], "R0"))
    assert len(out) == 1 and "offset 0.048 um x1" in out[0], out
    out = PT.plan_findings(*_plan(tmp_path, [6.4, 6.4], [0.0, 0.0], "MX"))
    assert len(out) == 1 and "(ot_xr MX)" in out[0] and "offset 0.016 um x1" in out[0], out
    assert "track_offset_um[1] 0 -> 0.048" in out[0]


def test_plan_missing_lef_is_named_not_passed_silently(tmp_path):
    raw, plan = _plan(tmp_path, [6.4, 6.4], [0.0, 0.032])
    raw["partition_types"]["t9"]["hard_cores"][0]["lef"] = "lef/gone.lef"
    out = PT.plan_findings(raw, plan)
    assert out == ["WARN PINTRACK-NOLEF t9: hard core u_c.u_xr LEF lef/gone.lef not on disk: M6/M7 pin track grid not judged"]


def test_plan_grid_comes_from_die_layers(tmp_path):
    raw, plan = _plan(tmp_path, [6.4, 6.4], [0.0, 0.032])
    raw["die"]["layers"] = [{"name": "M6", "dir": "H", "pitch_um": 0.064, "offset_um": 0.0}]
    out = PT.plan_findings(raw, plan)            # M6 tracks at 0.064 k: y 6.432 + 1.056 = 7.488 is on track, M7 unchanged
    assert out == []


# ---------------------------------------------------------------- kit preflight

def _kit(tmp_path, x, y, orient="R0", master_by="plan", lef=True, tracks=None):
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    if lef:
        (kit / "macros" / "ot_xr.lef").write_text(LEF)
    (kit / "config.mk").write_text("export DESIGN_NAME = top\nexport MACRO_PLACEMENT_TCL = /work/macro_place.tcl\n")
    (kit / "macro_place.tcl").write_text(
        f"place_macro -macro_name {{u_c.u_xr}} -location {{{x:.4f} {y:.4f}}} -orientation {orient} -exact\n")
    if tracks is not None:
        (kit / "make_tracks.tcl").write_text(tracks)
    plan = None
    if master_by == "plan":
        (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
        plan = tmp_path / "plan.json"
        plan.write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
            {"inst": "u_c.u_xr", "module": "ot_xr", "lef": "x", "origin_um": [x, y], "outline_um": [10, 10]}]}}}))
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
    kit, plan = _kit(tmp_path, 6.4, 6.448, "MX")
    assert PT.kit_errors(kit, plan=plan) == []
    # the kit's own make_tracks wins over the default: M6 tracks at 0.016 + 0.064 k put the MX pin 0.016 off
    kit2, plan2 = _kit(tmp_path / "b", 6.4, 6.448, "MX",
                       tracks="make_tracks M6 -x_offset 0.016 -x_pitch 0.064 -y_offset 0.016 -y_pitch 0.064\n")
    errs = PT.kit_errors(kit2, plan=plan2)
    assert len(errs) == 1 and "offset 0.016 um x1" in errs[0] and "[tracks: make_tracks.tcl]" in errs[0], errs


def test_kit_master_from_synthesized_netlist_without_plan(tmp_path):
    kit, _ = _kit(tmp_path, 6.4, 6.432, master_by="netlist")
    info = {}
    errs = PT.kit_errors(kit, info=info)
    assert len(errs) == 1 and errs[0].startswith("u_c.u_xr (ot_xr R0)") and info["masters_from"] == {"netlist": 1}, errs


def test_kit_fails_closed_without_master_or_lef(tmp_path):
    kit, _ = _kit(tmp_path, 6.4, 6.4, master_by=None)
    errs = PT.kit_errors(kit)
    assert len(errs) == 1 and "master not found" in errs[0] and "NOT checked" in errs[0], errs
    kit2, plan2 = _kit(tmp_path / "b", 6.4, 6.4, lef=False)
    errs = PT.kit_errors(kit2, plan=plan2)
    assert len(errs) == 1 and "no LEF of master ot_xr in the kit" in errs[0], errs


def test_kit_preflight_runs_it_as_a_blocking_check(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432)
    rec = KP.check(kit, plan=plan)
    row = rec["checks"]["macro_pin_track"]
    assert row["verdict"] == "FAIL" and "off the M6 track grid" in row["errors"][0]
    assert any(i.startswith("macro_pin_track: u_c.u_xr") for i in rec["issues"]) and rec["verdict"] == "FAIL"
    kit2, plan2 = _kit(tmp_path / "b", 6.4, 6.4)
    assert KP.check(kit2, plan=plan2)["checks"]["macro_pin_track"]["verdict"] == "PASS"


def test_plan_gate_pre_runs_pintrack_and_blocks(tmp_path):
    import plan_gate_pre as G
    import test_plan_gate_pre as TG
    assert "PINTRACK" in G.CLASSES
    tree = TG.mk_tree(tmp_path / "t")
    (tree / "lef").mkdir()
    (tree / "lef" / "ot_xr.lef").write_text(LEF)

    def gate(offset):
        p = json.loads(TG.plan(tmp_path).read_text())
        p["partition_types"]["ty1"]["hard_cores"] = [{"inst": "u_c.u_xr", "module": "ot_xr", "lef": "lef/ot_xr.lef",
                                                      "origin_um": [6.4, 6.4], "track_offset_um": offset, "orient": "R0"}]
        f = tmp_path / "plan.json"
        f.write_text(json.dumps(p))
        return [x for x in TG.chk(tree, f) if "PINTRACK" in x]
    assert gate([0.0, 0.0]) == []
    out = gate([0.0, 0.032])
    assert len(out) == 1 and out[0].startswith("FAIL PINTRACK ty1: hard core u_c.u_xr (ot_xr R0)"), out
