"""DIE-PG-FLOW 12-22 (PR #629 round 3): the REAL OpenROAD step.  The first rounds only ever ran the flow against a faked docker, which printed whatever count the test wanted: the Tcl was never
exercised, and with the real tool the proof compared the DEF's NETS header with a count that also holds the power / ground nets (header 40 nets, getNets 42), so every routed block was refused.

OPT-IN: skipped unless docker is usable and the image (OT_DPG_IMAGE, default openroad/orfs:asap7lock) is present.  It builds a small database with the real tool (real stack13.lef, 40 macro
instances, 40 signal nets, VDD / VSS with routing), then runs die_pg_flow.write_def on it.  Run it on a build host:
    OT_DPG_REAL=1 python3 -m pytest -q tools/die_plan/test_die_pg_flow_real_openroad_1222.py     (~15 s)
It is also skipped unless OT_DPG_REAL=1 (a default test run must not start a container)."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_pg_flow as DPF  # noqa: E402

IMAGE = os.environ.get("OT_DPG_IMAGE", "openroad/orfs:asap7lock")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
STACK13 = HERE.parents[1] / "physical" / "common_flow" / "stack13" / "stack13.lef"


def _docker_ok():
    if os.environ.get("OT_DPG_REAL") != "1" or not shutil.which("docker") or not STACK13.is_file():
        return False
    try:
        return subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True, timeout=60).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


pytestmark = pytest.mark.skipif(not _docker_ok(), reason="opt-in: OT_DPG_REAL=1 with docker and the %s image" % IMAGE)

MACRO = ("VERSION 5.8 ;\nBUSBITCHARS \"[]\" ;\nDIVIDERCHAR \"/\" ;\nMACRO ot_s81sl_capc5r\n CLASS BLOCK ;\n ORIGIN 0 0 ;\n SIZE 2.0 BY 2.0 ;\n"
         " PIN A\n  DIRECTION INPUT ;\n  PORT\n   LAYER M4 ;\n   RECT 0.5 0.5 0.6 0.6 ;\n  END\n END A\n"
         " PIN Y\n  DIRECTION OUTPUT ;\n  PORT\n   LAYER M4 ;\n   RECT 1.5 1.5 1.6 1.6 ;\n  END\n END Y\n"
         "END ot_s81sl_capc5r\nEND LIBRARY\n")


def small_def(NC):
    comps = "".join("- u%d ot_s81sl_capc5r + PLACED ( %d %d ) N ;\n" % (i, 1000 + 3000 * (i % 20), 1000 + 3000 * (i // 20)) for i in range(NC))
    nets = "".join("- n%d ( u%d Y ) ( u%d A ) + ROUTED M4 ( %d %d ) ( %d * ) ;\n" % (i, i, (i + 1) % NC, 2500 + 3000 * (i % 20), 2500 + 3000 * (i // 20), 3500 + 3000 * (i % 20))
                   for i in range(NC))
    special = ("SPECIALNETS 2 ;\n- VDD + USE POWER\n  + ROUTED M9 40 + SHAPE STRIPE ( 64800 1000 ) ( * 19000 ) ;\n"
               "- VSS + USE GROUND\n  + ROUTED M9 40 + SHAPE STRIPE ( 65200 1000 ) ( * 19000 ) ;\nEND SPECIALNETS\n")
    return ("VERSION 5.8 ;\nDIVIDERCHAR \"/\" ;\nBUSBITCHARS \"[]\" ;\nDESIGN t ;\nUNITS DISTANCE MICRONS 1000 ;\nDIEAREA ( 0 0 ) ( 70000 20000 ) ;\n"
            "COMPONENTS %d ;\n%sEND COMPONENTS\n%sNETS %d ;\n%sEND NETS\nEND DESIGN\n" % (NC, comps, special, NC, nets))


def run(args, cwd):
    return subprocess.run(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % cwd, IMAGE, OPENROAD, "-no_init", "-exit"] + args,
                          capture_output=True, text=True, timeout=600)


@pytest.fixture(scope="module", params=[40, 25])          # two sizes: a hard-wired count in the Tcl cannot match both
def odb(request, tmp_path_factory):
    NC = request.param
    w = tmp_path_factory.mktemp("dpg_real")
    shutil.copy(STACK13, w / "stack13.lef")
    (w / "macro.lef").write_text(MACRO)
    (w / "in.def").write_text(small_def(NC))
    (w / "mk.tcl").write_text("read_lef /w/stack13.lef\nread_lef /w/macro.lef\nread_def /w/in.def\nwrite_db /w/small.odb\n"
                              "puts \"MK insts [llength [[ord::get_db_block] getInsts]] nets [llength [[ord::get_db_block] getNets]]\"\n")
    r = run(["/w/mk.tcl"], w)
    assert r.returncode == 0 and (w / "small.odb").is_file(), r.stdout + r.stderr
    assert "MK insts %d nets %d" % (NC, NC + 2) in r.stdout, r.stdout     # the trap: getNets counts VDD / VSS too (NC + 2), the DEF's NETS header counts NC
    return w / "small.odb", NC


def test_the_real_tool_writes_a_def_the_proof_accepts(odb, tmp_path):
    odb, NC = odb
    ok, why = DPF.write_def(odb, tmp_path / "work", IMAGE, "docker")
    assert (ok, why) == (True, "")
    text = (tmp_path / "work" / "base.def").read_text()
    assert re.findall(r"^(?:COMPONENTS|NETS|SPECIALNETS) \d+ ;", text, re.M) == ["COMPONENTS %d ;" % NC, "SPECIALNETS 2 ;", "NETS %d ;" % NC]
    assert re.search(r"^WDEF_DONE comps %d nets %d snets 2$" % (NC, NC), (tmp_path / "work" / "wdef.log").read_text(), re.M)


def test_a_half_cut_real_def_is_refused_and_so_is_a_wrong_count(odb, tmp_path):
    odb, NC = odb
    ok, _ = DPF.write_def(odb, tmp_path / "work", IMAGE, "docker")
    assert ok
    full = tmp_path / "work" / "base.def"
    data = full.read_bytes()
    cut = tmp_path / "cut.def"
    cut.write_bytes(data[: len(data) // 2])                                  # inside SPECIALNETS
    assert DPF.def_complete(cut, NC, NC, 2) == (False, "DEF has no END DESIGN trailer (cut short?)")
    assert DPF.def_complete(full, NC, NC, 2) == (True, "")
    assert DPF.def_complete(full, NC, NC + 2, 0)[0] is False                      # the old count: every net of the database
    assert DPF.def_complete(full, NC, NC, 0)[0] is False and DPF.def_complete(full, NC + 1, NC, 2)[0] is False


def test_the_tcl_prints_its_marker_after_the_def_is_written():
    """a write_def that dies must not leave a marker: the marker line follows the write_def line in the script the flow runs"""
    t = DPF.WDEF_TCL.splitlines()
    assert next(i for i, ln in enumerate(t) if ln.startswith("write_def")) < next(i for i, ln in enumerate(t) if "WDEF_DONE" in ln)
