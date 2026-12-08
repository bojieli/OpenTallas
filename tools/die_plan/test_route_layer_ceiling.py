"""LAYER-CEIL 12-08: a kit that says M9 and routed above it fails the record, from the database's wires or the global-route log."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff as S  # noqa: E402


def kit(tmp_path, line, grt=None):
    (tmp_path / "config.mk").write_text(line + "\n")
    if grt:
        d = tmp_path / "run/logs/asap7/x/base"
        d.mkdir(parents=True)
        (d / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: %s\n" % grt)
    return tmp_path


def test_wires_above_the_ceiling_fail_also_with_override_export(tmp_path):
    k = kit(tmp_path, "override export MAX_ROUTING_LAYER = M9", "M12")
    r = S.route_layer_check(k, {"wire_layers": {"M2": 5, "M12": 3}, "pin_layers": ["M4"]})
    assert r["verdict"] == "FAIL" and "M12" in r["reason"] and r["grt_max_layer"] == "M12"


def test_log_alone_fails_when_no_census(tmp_path):
    r = S.route_layer_check(kit(tmp_path, "export MAX_ROUTING_LAYER = M9", "M12"), {})
    assert r["verdict"] == "FAIL" and "GRT-0021" in r["reason"]


def test_inside_the_ceiling_passes(tmp_path):
    r = S.route_layer_check(kit(tmp_path, "export MAX_ROUTING_LAYER = M9", "M9"), {"wire_layers": {"M9": 1}})
    assert r["verdict"] == "PASS"


def test_resume_hook_lowers_a_clock_range_above_the_ceiling():
    t = (Path(__file__).resolve().parent / "grt_layers.tcl").read_text()
    assert "ot_grt_clock_ceiling $tech $blk $hi" in t and "set_routing_layers -clock $lname-$hi" in t


IMAGE = os.environ.get("ORFS_IMAGE", "openroad/orfs:latest")
TCL = """read_lef /OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef
read_def /w/t.def
source /OpenROAD-flow-scripts/flow/platforms/asap7/openRoad/make_tracks.tcl
set_routing_layers -signal M2-M9 -clock M4-M9
set env(MIN_ROUTING_LAYER) M2
set env(MAX_ROUTING_LAYER) M7
set env(OT_GRT_LAYER_ADJ) off
source /w/grt_layers.tcl
set blk [ord::get_db_block]
puts "AFTER [$blk getMaxRoutingLayer] [$blk getMaxLayerForClock]"
"""


def test_resumed_database_with_a_higher_clock_range_is_lowered(tmp_path):
    if not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode:
        if os.environ.get("OT_RELEASE_GATE") == "1":
            pytest.fail("release gate: no docker / ORFS image: NOT RUN")
        pytest.skip("needs docker and the ORFS image")
    (tmp_path / "t.def").write_text('VERSION 5.8 ;\nDIVIDERCHAR "/" ;\nBUSBITCHARS "[]" ;\nDESIGN t ;\nUNITS DISTANCE MICRONS 1000 ;\n'
                                    "DIEAREA ( 0 0 ) ( 10000 10000 ) ;\nEND DESIGN\n")
    (tmp_path / "t.tcl").write_text(TCL)
    shutil.copyfile(Path(__file__).resolve().parent / "grt_layers.tcl", tmp_path / "grt_layers.tcl")
    p = subprocess.run(["docker", "run", "--rm", "-v", "%s:/w:ro" % tmp_path, IMAGE, "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad",
                        "-no_init", "-exit", "/w/t.tcl"], capture_output=True, text=True, timeout=600)
    assert "AFTER 7 7" in p.stdout, p.stdout[-2000:]


def test_record_layer_is_measured_from_the_wires_not_the_config(tmp_path):
    rec = {"inputs": {"kit": str(kit(tmp_path, "export MAX_ROUTING_LAYER = M9"))}, "short_scan": {"wire_layers": {"M2": 4, "M11": 1, "M12": 0}}}
    S.route_layer_guard(rec)
    assert rec["max_layer_used"] == "M11" and rec["verdict"] == "NOT SIGNED"
    assert S.max_layer_used({}) == "NOT MEASURED"
