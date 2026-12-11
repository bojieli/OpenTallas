import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_min_selfcheck as K  # noqa: E402

CFG_OK = (
    "export PLATFORM = asap7\nexport DESIGN_NAME = dp_x\n"
    "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) /work/macros/a_tt.lib\n"
    "export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/a_ff.lib\n"
    "export MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = M9\n"
    "export LAYER_PARASITICS_FILE = /work/setRC_rcx.tcl\nexport SET_RC_TCL = /work/setRC_rcx.tcl\n"
    "override export RCX_RULES = /work/stack13.rcx.rules\n"
)
REC = {"policy": {"period_ps": 833.0}, "corners": {"tt": {"cells": 42.0}}}


def make_kit(tmp_path, cfg=CFG_OK, rc_files=("setRC_rcx.tcl", "stack13.rcx.rules"), record=REC, odb=True):
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "config.mk").write_text(cfg)
    for n in rc_files:
        (kit / n).write_text("# rc\n")
    rec_path = tmp_path / "signoff.json"
    if record is not None:
        rec_path.write_text(json.dumps(record))
        (kit / "KITLESS.json").write_text(json.dumps({"sources": {"record": str(rec_path)}}))
    else:
        (kit / "KITLESS.json").write_text(json.dumps({"sources": {"record": "given"}}))
    if odb:
        (kit / "base").mkdir()
        (kit / "base" / "6_final.odb").write_bytes(b"x")
    return kit


def test_route_layers_pass_and_fail():
    assert K.check_route_layers({"MIN_ROUTING_LAYER": "M2", "MAX_ROUTING_LAYER": "M9"})["verdict"] == "PASS"
    assert K.check_route_layers({"MIN_ROUTING_LAYER": "M2", "MAX_ROUTING_LAYER": "M7"})["verdict"] == "FAIL"
    assert K.check_route_layers({})["verdict"] == "FAIL"


def test_libs_rc_missing_rc_file_fails(tmp_path):
    kit = make_kit(tmp_path, rc_files=())
    cfg = K.parse_config_mk((kit / "config.mk").read_text())
    r = K.check_libs_rc(kit, cfg)
    assert r["verdict"] == "FAIL" and r["set_rc_tcl_exists"] is False


def test_libs_rc_pass(tmp_path):
    kit = make_kit(tmp_path)
    cfg = K.parse_config_mk((kit / "config.mk").read_text())
    r = K.check_libs_rc(kit, cfg)
    assert r["verdict"] == "PASS"


def test_clock_period_from_sdc_lint(tmp_path):
    kit = make_kit(tmp_path)
    (kit / "sdc_lint.json").write_text(json.dumps({"period_ps": 500.0}))
    r = K.check_clock_period(kit, None, None)
    assert r["verdict"] == "PASS" and r["period_ps"] == 500.0 and r["source"] == "kit/sdc_lint.json"


def test_clock_period_from_donor_record(tmp_path):
    kit = make_kit(tmp_path)
    rec, path = K.load_record(kit, None)
    r = K.check_clock_period(kit, rec, path)
    assert r["verdict"] == "PASS" and r["period_ps"] == 833.0


def test_clock_period_not_run_without_record(tmp_path):
    kit = make_kit(tmp_path, record=None)
    rec, path = K.load_record(kit, None)
    r = K.check_clock_period(kit, rec, path)
    assert r["verdict"] == "NOT RUN"


def test_netlist_pass_matches_counter(tmp_path):
    kit = make_kit(tmp_path)
    rec, path = K.load_record(kit, None)
    r = K.check_netlist(kit, rec, path, "img", 1, 1, counter=lambda *a: 42)
    assert r["verdict"] == "PASS" and r["instances_in_odb"] == 42 and r["recorded_cells"] == 42.0


def test_netlist_fail_on_mismatch(tmp_path):
    kit = make_kit(tmp_path)
    rec, path = K.load_record(kit, None)
    r = K.check_netlist(kit, rec, path, "img", 1, 1, counter=lambda *a: 41)
    assert r["verdict"] == "FAIL"


def test_netlist_not_run_without_recorded_cells(tmp_path):
    kit = make_kit(tmp_path, record={"policy": {"period_ps": 1.0}, "corners": {"tt": {}}})
    rec, path = K.load_record(kit, None)
    r = K.check_netlist(kit, rec, path, "img", 1, 1, counter=lambda *a: 1)
    assert r["verdict"] == "NOT RUN"


def test_run_all_pass(tmp_path):
    kit = make_kit(tmp_path)
    res = K.run(kit, counter=lambda *a: 42)
    assert all(v["verdict"] == "PASS" for v in res.values() if isinstance(v, dict) and "verdict" in v)


def test_run_no_netlist_flag(tmp_path):
    kit = make_kit(tmp_path)
    res = K.run(kit, do_netlist=False)
    assert res["netlist"]["verdict"] == "NOT RUN"


def test_main_exit_code_strict_vs_nonstrict(tmp_path, capsys):
    kit = make_kit(tmp_path, record=None)  # clock_period + netlist both NOT RUN
    rc = K.main(["--kit", str(kit), "--no-netlist"])
    assert rc == 1  # strict default: NOT RUN fails
    rc2 = K.main(["--kit", str(kit), "--no-netlist", "--no-strict"])
    assert rc2 == 0
