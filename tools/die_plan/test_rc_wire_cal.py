"""TOOL-RCCAL 11-29 (C-CTS-TT-OPTIMISTIC-VS-GRT): placement-basis set_wire_rc calibration against the GRT TT gate (rc_wire_cal.py),
its versioned file, the gen_phys config / install, the tt_setup_repair.tcl overlay, and the P-TTREPAIR-GRT-EST0005 recovery."""
import copy
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rc_wire_cal  # noqa: E402

TCLSH = shutil.which("tclsh")
KIT_RC = """set_layer_rc -layer M2 -resistance 2.97127E-02 -capacitance 1.67500E-01
set_wire_rc -signal -resistance 2.88205E-02 -capacitance 1.40190E-01
set_wire_rc -clock -resistance 2.14161E-02 -capacitance 1.13298E-01
"""


def _rc(tmp_path):
    p = tmp_path / "setRC_rcx.tcl"
    p.write_text(KIT_RC)
    return p


def _dump(path, slacks):
    path.write_text("#tt_path_dump v1\n" + "".join(
        "\t".join(map(str, ["E", ep, s, 500 - s, 500, 100, 400 - s, 50, 350 - s, 4, "sp", "setup", 1.0])) + "\n" for ep, s in slacks.items()))
    return path


def test_kit_values_are_the_last_set_wire_rc_lines(tmp_path):
    p = _rc(tmp_path)
    p.write_text(KIT_RC + "set_wire_rc -signal -resistance 1E-02 -capacitance 2E-01\n")
    v = rc_wire_cal.kit_wire_rc(p)
    assert v == {"r_signal": 0.01, "c_signal": 0.2, "r_clock": 0.0214161, "c_clock": 0.113298}
    (tmp_path / "x.tcl").write_text("set_layer_rc -layer M2 -resistance 1 -capacitance 1\n")
    with pytest.raises(SystemExit, match="no set_wire_rc"):
        rc_wire_cal.kit_wire_rc(tmp_path / "x.tcl")


def test_grid_is_kit_values_times_scales(tmp_path):
    meta = rc_wire_cal.grid(_rc(tmp_path), "1:1:1:1,0.6:1.8:1:1.25", tmp_path / "g.txt")
    rows = rc_wire_cal.read_grid(tmp_path / "g.txt")
    assert set(rows) == {"g0", "g1"} and meta["g1"]["c_signal"] == 1.8
    assert rows["g1"]["c_signal"] == pytest.approx(0.140190 * 1.8) and rows["g1"]["r_signal"] == pytest.approx(0.0288205 * 0.6)
    assert rows["g1"]["c_clock"] == pytest.approx(0.113298 * 1.25) and rows["g0"]["r_clock"] == pytest.approx(0.0214161)
    with pytest.raises(SystemExit, match="bad grid point"):
        rc_wire_cal.parse_points("1:1:1")


def test_fit_picks_the_point_with_the_smallest_rms_gap_to_the_grt_gate(tmp_path):
    rc_wire_cal.grid(_rc(tmp_path), "1:1:1:1,0.6:1.6:1:1,0.6:2.0:1:1", tmp_path / "g.txt")
    eps = [f"r{i}/D" for i in range(50)]
    g = _dump(tmp_path / "G.tsv", {e: -100.0 - i for i, e in enumerate(eps)})
    _dump(tmp_path / "P.tsv.g0", {e: -20.0 - i for i, e in enumerate(eps)})           # optimistic by 80
    _dump(tmp_path / "P.tsv.g1", {e: -95.0 - i + (i % 3) for i, e in enumerate(eps)})  # within ~5
    _dump(tmp_path / "P.tsv.g2", {e: -140.0 - i for i, e in enumerate(eps)})          # pessimistic by 40
    r = rc_wire_cal.fit(g, tmp_path / "g.txt", tmp_path / "P.tsv", top=20)
    assert r["best"] == "g1" and r["points"]["g0"]["mean"] == 80.0 and r["points"]["g2"]["wns_gap"] == -40.0
    assert r["points"]["g1"]["scales"]["c_signal"] == 1.6


def test_build_versions_the_file_and_takes_the_median_over_kits(tmp_path):
    cal = tmp_path / "cal.json"
    fits = []
    for k, cs in enumerate((1.6, 1.8, 1.7)):
        f = tmp_path / f"f{k}.json"
        f.write_text(json.dumps({"ref": f"kit{k}", "best": "g1", "points": {"g1": {
            "n": 10, "rms": 5, "mean": 1, "median": 1, "p90": 4, "wns_gap": 2, "values": {},
            "scales": {"r_signal": 0.6, "c_signal": cs, "r_clock": 1.0, "c_clock": 1.25}}}}))
        fits.append(f)
    d = rc_wire_cal.build("qwen_compute", fits, cal, "test", False)
    assert d["version"] == 1 and d["dies"]["qwen_compute"]["scales"]["c_signal"] == 1.7 and not d["dies"]["qwen_compute"]["default"]
    d = rc_wire_cal.build("s81", fits[:1], cal, "", True)
    assert d["version"] == 2 and set(d["dies"]) == {"qwen_compute", "s81"} and d["dies"]["s81"]["default"]
    assert json.loads(cal.read_text())["schema"] == rc_wire_cal.SCHEMA


def test_emit_writes_absolute_values_and_refuses_wild_scales(tmp_path):
    cal = {"schema": rc_wire_cal.SCHEMA, "version": 3, "dies": {"qc": {"version": 3, "scales": {
        "r_signal": 0.6, "c_signal": 1.7, "r_clock": 1.0, "c_clock": 1.25}}}}
    t = rc_wire_cal.emit_text(cal, "qc", _rc(tmp_path))
    assert "set_wire_rc -signal -resistance 1.729230E-02 -capacitance 2.383230E-01" in t
    assert "set_wire_rc -clock -resistance 2.141610E-02 -capacitance 1.416225E-01" in t
    assert rc_wire_cal.emit_text(cal, "kv", _rc(tmp_path)) is None
    cal["dies"]["qc"]["scales"]["c_signal"] = 9
    with pytest.raises(SystemExit, match="outside"):
        rc_wire_cal.emit_text(cal, "qc", _rc(tmp_path))


def test_checked_in_calibration_file_is_valid():
    cal = rc_wire_cal.load_cal(rc_wire_cal.CAL_FILE)
    assert cal["schema"] == rc_wire_cal.SCHEMA and cal["version"] >= 1
    for die, e in cal["dies"].items():
        assert rc_wire_cal.die_entry(cal, die) is e and e["kits"], die


def test_gen_config_is_off_without_default_or_flag_and_fails_closed_without_entry(monkeypatch, tmp_path):
    import gen_phys
    cal = tmp_path / "cal.json"
    cal.write_text(json.dumps({"schema": rc_wire_cal.SCHEMA, "version": 1, "dies": {
        "qc": {"version": 1, "default": False, "kits": [{}], "scales": {"r_signal": 0.6, "c_signal": 1.7, "r_clock": 1, "c_clock": 1.25}},
        "s81": {"version": 1, "default": True, "kits": [{}], "scales": {"r_signal": 0.7, "c_signal": 1.3, "r_clock": 1, "c_clock": 1}}}}))
    monkeypatch.setattr(rc_wire_cal, "CAL_FILE", cal)
    monkeypatch.delenv("OT_RC_WIRE_CAL", raising=False)
    assert gen_phys.rc_wire_cal_cfg("qc") == [] and gen_phys.rc_wire_cal_cfg("kv") == []
    assert gen_phys.rc_wire_cal_cfg("s81")[-1] == "export OT_RC_WIRE_CAL_TCL = /work/rc_wire_cal.tcl"
    monkeypatch.setenv("OT_RC_WIRE_CAL", "1")
    assert gen_phys.rc_wire_cal_cfg("qc")[-1] == "export OT_RC_WIRE_CAL_TCL = /work/rc_wire_cal.tcl"
    with pytest.raises(SystemExit, match="no entry for die kv"):
        gen_phys.rc_wire_cal_cfg("kv")
    monkeypatch.setenv("OT_RC_WIRE_CAL", "0")
    assert gen_phys.rc_wire_cal_cfg("s81") == []
    monkeypatch.setenv("OT_RC_WIRE_CAL", "yes")
    with pytest.raises(SystemExit, match="not 0 / 1"):
        gen_phys.rc_wire_cal_cfg("s81")
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / "setRC_rcx.tcl").write_text(KIT_RC)
    (kd / "config.mk").write_text("export X = 1\n")
    assert gen_phys.rc_wire_cal_install(kd, "qc") is None and not (kd / "rc_wire_cal.tcl").exists()
    (kd / "config.mk").write_text("export OT_RC_WIRE_CAL_TCL = /work/rc_wire_cal.tcl\n")
    gen_phys.rc_wire_cal_install(kd, "qc")
    assert "-capacitance 2.383230E-01" in (kd / "rc_wire_cal.tcl").read_text()


def test_tt_step_sources_the_overlay_after_the_kit_table_and_reads_it_from_config():
    t = (HERE / "tt_setup_repair.tcl").read_text()
    assert "|OT_RC_WIRE_CAL_TCL|" in t.split("\n", 30)[26]
    i = t.index("source $::env(LAYER_PARASITICS_FILE) } else { source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl }")
    j = t.index("source $::env(OT_RC_WIRE_CAL_TCL)")
    assert i < j < t.index("ot_tt_est\n# r222") and "OT_RC_WIRE_CAL_TCL $::env(OT_RC_WIRE_CAL_TCL) missing" in t


def _post_repair(full_route_ok, end_inc_ok=False, cleaned=False):
    """the real post-repair block of tt_setup_repair.tcl (GRT basis) over stubs: global_route -end_incremental fails like GRT-0228"""
    t = (HERE / "tt_setup_repair.tcl").read_text()
    a = t.index("  if {[catch {\n    set ot_fg [::ot_firm_grown_release")
    b = t.index("if {[catch {ot_tt_wns after} ot_tt_r]}")
    prog = """
set ot_tt_rc grt
set ot_fw {}
set ::env(OT_TT_SETUP_GUIDE) /tmp/g
proc ::ot_firm_grown_release {args} { return {} }
proc ::ot_firm_grown_refirm {args} {}
namespace eval ord {}
proc ord::get_db_block {} {}
proc detailed_placement {} {}
proc global_route {args} {
  if {[lsearch $args -end_incremental] >= 0} { if {ENDOK} { puts "GR end"; return }; error "GRT-0228 Horizontal edge usage exceeds the maximum allowed. usage=65535 limit=4000" }
  if {FULLOK} { puts "GR full $args"; return }
  error "GRT-0119 routing failed"
}
proc ot_grt_pg_replay_end {} { puts "PG END"; set ::ot_grt_pg_replay_cleaned 1 }
proc ot_tt_est {} { puts EST }
proc ot_tt_est_after_repair {} { puts EST_AFTER }
proc write_guides {f} { puts "GUIDES $f" }
CLEANED
""".replace("ENDOK", "1" if end_inc_ok else "0").replace("FULLOK", "1" if full_route_ok else "0").replace(
        "CLEANED", "set ::ot_grt_pg_replay_cleaned 1" if cleaned else "") + t[a:b] + "\nputs WROTE\n"
    return subprocess.run([TCLSH], input=prog, capture_output=True, text=True)


@pytest.mark.skipif(not TCLSH, reason="tclsh")
def test_est0005_class_failed_incremental_route_is_rerouted_and_the_db_keeps_its_routes():
    r = _post_repair(full_route_ok=True)
    assert r.returncode == 0 and "GR full -allow_congestion" in r.stdout and "RECOVERED grt" in r.stdout
    o = r.stdout
    assert o.index("GR full") < o.index("EST") < o.index("GUIDES /tmp/g") < o.index("PG END") < o.index("WROTE")


@pytest.mark.skipif(not TCLSH, reason="tclsh")
def test_unrecoverable_route_fails_closed_without_writing_a_db():
    r = _post_repair(full_route_ok=False)
    assert r.returncode == 5 and "FAIL_CLOSED grt" in r.stdout and "PG END" in r.stdout and "WROTE" not in r.stdout


@pytest.mark.skipif(not TCLSH, reason="tclsh")
def test_a_clean_post_repair_path_is_unchanged():
    r = _post_repair(full_route_ok=False, end_inc_ok=True)
    assert r.returncode == 0 and "WARNING a step after the repair failed" not in r.stdout and "GR full" not in r.stdout and "WROTE" in r.stdout


@pytest.mark.skipif(not TCLSH, reason="tclsh")
def test_a_cleaned_pg_scene_only_reestimates():
    r = _post_repair(full_route_ok=False, cleaned=True)
    assert r.returncode == 0 and "GR full" not in r.stdout and "RECOVERED grt" in r.stdout


def test_grid_hook_is_placement_basis_only_and_dumps_each_point():
    t = (HERE / "tt_setup_repair.tcl").read_text()
    seg = t[t.index("OT_RC_WIRE_CAL_GRID = calibration grid"):t.index("  exit 0\n")]
    assert '$ot_tt_rc eq "placement"' in seg and "estimate_parasitics -placement" in seg
    assert "set_wire_rc -signal -resistance $rs -capacitance $cs" in seg and "ot_tt_path_dump $::env(OT_TT_PATH_DUMP).$tg" in seg
    assert "write_db" not in seg and "repair_timing" not in seg


def test_build_picks_the_shared_point_with_the_best_worst_kit_score(tmp_path):
    def fitf(name, pts, best):
        rows = {t: {"n": 10, "rms": rms, "mean": med, "median": med, "p90": p90, "wns_gap": 0.0, "scales": dict(zip(rc_wire_cal.KEYS, sc))}
                for t, (sc, med, p90, rms) in pts.items()}
        p = tmp_path / name
        p.write_text(json.dumps({"schema": rc_wire_cal.SCHEMA, "mode": "fit", "ref": "g", "grid": "x", "top": 10, "tail_ps": 20.0,
                                 "best": best, "base": None, "points": rows}))
        return str(p)
    a, b = (0.7, 1.9, 1, 1), (1.0, 1.7, 1, 1)
    k1 = fitf("k1.json", {"a": (a, 8, 20, 24), "b": (b, -24, -8, 45)}, "a")    # kit 1 likes a
    k2 = fitf("k2.json", {"a": (a, -9, 35, 34), "b": (b, -35, 10, 57)}, "b")   # kit 2: a has a 35 ps optimistic tail
    cal = rc_wire_cal.build("qc", [k1, k2], tmp_path / "c.json", "", False)
    e = cal["dies"]["qc"]
    assert e["pick"] == "joint" and e["scales"] == dict(zip(rc_wire_cal.KEYS, b))   # never the untested median (0.85, 1.8)
    assert e["kits"][0]["at_pick"]["median"] == -24 and e["kits"][1]["at_pick"]["p90"] == 10


def test_checked_in_defaults_are_on_for_the_four_calibrated_dies():
    cal = rc_wire_cal.load_cal(rc_wire_cal.CAL_FILE)
    on = {d for d, e in cal["dies"].items() if e.get("default")}
    assert on == {"qwen_compute", "s81", "s81_head", "qwen_kvsys"} and cal["version"] >= 6
    for d in on:
        assert rc_wire_cal.die_entry(cal, d)["kits"], d
