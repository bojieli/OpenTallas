"""Run the host-side diagnostic with representative ORFS logs."""
import subprocess
from pathlib import Path

import pytest


def run_corner(kit, goal="grt", rc=0):
    source = Path(__file__).with_name("gen_phys.py").read_text()
    assert "OT_GRT_REPORT_CORNER FF (" not in source
    shell = source[source.index("# Read the actual global route Liberty"):source.index("\nGRT_CORNER_EOF\nfi") + len("\nGRT_CORNER_EOF\nfi")]
    subprocess.run(["bash", "-ec", 'K=$1 GOAL=$2 rc=$3\n' + shell, "probe", str(kit), goal, str(rc)], check=True)
    log = kit / f"run_{goal}.log"
    return log.read_text() if log.exists() else ""


@pytest.mark.parametrize("files,want", [
    (["asap7sc7p5t_AO_RVT_TT_nldm_211120.lib.gz", "ot_s81dv_eng_finish_tt.lib"], "TT"),
    (["asap7sc7p5t_SIMPLE_SLVT_FF_nldm_211120.lib.gz", "ot_rom_ff.lib"], "FF"),
    (["asap7sc7p5t_SEQ_RVT_SS_nldm_220123.lib.gz"], "SS"),
    (["ff.lib", "ram_tt.lib"], "MIXED"),
    (["ram_tt.lib", "ram.lib"], "UNKNOWN"),
    (["ram_tt_ff.lib"], "UNKNOWN"),
    ([], "UNKNOWN"),
])
def test_grt_corner(tmp_path, files, want):
    base = tmp_path / "run/logs/asap7/design/base"
    base.mkdir(parents=True)
    (base / "5_1_grt.log").write_text("message read_liberty wrong_ff.lib\n" + "".join(
        f"read_liberty /work/macros_ff/{f}\n" for f in files))
    (base / "5_2_route.log").write_text("read_liberty wrong_ff.lib\n")
    (tmp_path / "config.mk").write_text("export CORNER = BC\n")
    line = run_corner(tmp_path, "route")
    assert line.startswith(f"OT_GRT_REPORT_CORNER {want} ")
    assert f"{len(files)} loads" in line


def test_no_grt_evidence(tmp_path):
    assert run_corner(tmp_path, "place") == ""
    assert run_corner(tmp_path, "grt", 2) == ""
    assert "UNKNOWN" in run_corner(tmp_path)
    for design in ("one", "two"):
        base = tmp_path / "run/logs/asap7" / design / "base"
        base.mkdir(parents=True)
        (base / "5_1_grt.log").write_text("read_liberty cell_tt.lib\n")
    assert "UNKNOWN" in run_corner(tmp_path, "finish")
