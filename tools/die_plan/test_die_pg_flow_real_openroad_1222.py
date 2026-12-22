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
         " PIN VDD\n  DIRECTION INOUT ;\n  USE POWER ;\n  PORT\n   LAYER M4 ;\n   RECT 0.1 0.1 0.2 0.2 ;\n  END\n END VDD\n"
         " PIN VSS\n  DIRECTION INOUT ;\n  USE GROUND ;\n  PORT\n   LAYER M4 ;\n   RECT 0.3 0.3 0.4 0.4 ;\n  END\n END VSS\n"
         "END ot_s81sl_capc5r\nEND LIBRARY\n")

# (signal nets, kind): what the DEF writer puts under NETS / SPECIALNETS (measured, see die_pg_flow.WDEF_TCL):
#   plain  2 special nets, no instance terminal outside SPECIALNETS               -> NETS = NC,     SPECIALNETS = 2
#   term   VDD and VSS each also connect instance terminals in NETS (late cells)  -> NETS = NC + 2, SPECIALNETS = 2   (the real S81 lepw_mus t1 / p6B case)
#   three  a third special net, only VDD carries a non-special instance terminal   -> NETS = NC + 1, SPECIALNETS = 3
KINDS = [(40, "plain", 40, 2), (25, "term", 27, 2), (30, "three", 31, 3)]


def small_def(NC, kind):
    comps = "".join("- u%d ot_s81sl_capc5r + PLACED ( %d %d ) N ;\n" % (i, 1000 + 3000 * (i % 20), 1000 + 3000 * (i // 20)) for i in range(NC))
    sig = "".join("- n%d ( u%d Y ) ( u%d A ) + ROUTED M4 ( %d %d ) ( %d * ) ;\n" % (i, i, (i + 1) % NC, 2500 + 3000 * (i % 20), 2500 + 3000 * (i // 20), 3500 + 3000 * (i % 20))
                  for i in range(NC))
    stripe = lambda net, use, x: "- %s + USE %s\n  + ROUTED M9 40 + SHAPE STRIPE ( %d 1000 ) ( * 19000 ) ;\n" % (net, use, x)
    special = stripe("VDD", "POWER", 64800) + stripe("VSS", "GROUND", 65200)
    extra = ""
    if kind == "term":
        extra = "- VDD ( u0 VDD ) ( u1 VDD ) ;\n- VSS ( u0 VSS ) ( u1 VSS ) ;\n"
    if kind == "three":
        special += stripe("VDDX", "POWER", 66000)
        extra = "- VDD ( u0 VDD ) ;\n"
    nsp = special.count("USE ")
    nnets = NC + extra.count("\n- ") + (1 if extra.startswith("- ") else 0)
    return ("VERSION 5.8 ;\nDIVIDERCHAR \"/\" ;\nBUSBITCHARS \"[]\" ;\nDESIGN t ;\nUNITS DISTANCE MICRONS 1000 ;\nDIEAREA ( 0 0 ) ( 70000 20000 ) ;\n"
            "COMPONENTS %d ;\n%sEND COMPONENTS\nSPECIALNETS %d ;\n%sEND SPECIALNETS\nNETS %d ;\n%s%sEND NETS\nEND DESIGN\n" % (NC, comps, nsp, special, nnets, extra, sig))


def run(args, cwd):
    return subprocess.run(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % cwd, IMAGE, OPENROAD, "-no_init", "-exit"] + args,
                          capture_output=True, text=True, timeout=600)


@pytest.fixture(scope="module", params=KINDS, ids=[k[1] for k in KINDS])          # three sizes and three kinds: a hard-wired count in the Tcl cannot match them all
def odb(request, tmp_path_factory):
    NC, kind, nets, snets = request.param
    w = tmp_path_factory.mktemp("dpg_real")
    shutil.copy(STACK13, w / "stack13.lef")
    (w / "macro.lef").write_text(MACRO)
    (w / "in.def").write_text(small_def(NC, kind))
    (w / "mk.tcl").write_text("read_lef /w/stack13.lef\nread_lef /w/macro.lef\nread_def /w/in.def\nwrite_db /w/small.odb\n"
                              "puts \"MK insts [llength [[ord::get_db_block] getInsts]] nets [llength [[ord::get_db_block] getNets]]\"\n")
    r = run(["/w/mk.tcl"], w)
    assert r.returncode == 0 and (w / "small.odb").is_file(), r.stdout + r.stderr
    assert "MK insts %d nets" % NC in r.stdout, r.stdout
    return w / "small.odb", NC, kind, nets, snets


def test_the_real_tool_writes_a_def_the_proof_accepts(odb, tmp_path):
    odb, NC, kind, nets, snets = odb
    ok, why = DPF.write_def(odb, tmp_path / "work", IMAGE, "docker")
    assert (ok, why) == (True, "")
    text = (tmp_path / "work" / "base.def").read_text()
    assert re.findall(r"^(?:COMPONENTS|NETS|SPECIALNETS) \d+ ;", text, re.M) == ["COMPONENTS %d ;" % NC, "SPECIALNETS %d ;" % snets, "NETS %d ;" % nets]
    assert re.search(r"^WDEF_DONE comps %d nets %d snets %d$" % (NC, nets, snets), (tmp_path / "work" / "wdef.log").read_text(), re.M)


def test_a_half_cut_real_def_is_refused_and_so_is_a_wrong_count(odb, tmp_path):
    odb, NC, kind, nets, snets = odb
    ok, _ = DPF.write_def(odb, tmp_path / "work", IMAGE, "docker")
    assert ok
    full = tmp_path / "work" / "base.def"
    data = full.read_bytes()
    cut = tmp_path / "cut.def"
    cut.write_bytes(data[: len(data) // 2])                                  # inside SPECIALNETS
    assert DPF.def_complete(cut, NC, nets, snets) == (False, "DEF has no END DESIGN trailer (cut short?)")
    assert DPF.def_complete(full, NC, nets, snets) == (True, "")
    assert DPF.def_complete(full, NC, nets + 1, snets)[0] is False and DPF.def_complete(full, NC, nets - 1, snets)[0] is False
    assert DPF.def_complete(full, NC, nets, snets + 1)[0] is False and DPF.def_complete(full, NC + 1, nets, snets)[0] is False
    if kind != "plain":
        assert DPF.def_complete(full, NC, NC, snets)[0] is False             # the round-3 count (signal nets only) is refused on a database with non-special terminals on a special net


def test_a_body_one_statement_short_of_its_header_is_refused_on_the_real_def(odb, tmp_path):
    odb, NC, kind, nets, snets = odb
    ok, _ = DPF.write_def(odb, tmp_path / "work", IMAGE, "docker")
    assert ok
    text = (tmp_path / "work" / "base.def").read_text()
    for sec, drop in (("NETS", "- n1 "), ("COMPONENTS", "- u1 "), ("SPECIALNETS", "- VSS ")):
        i = re.search(r"^[ \t]*" + re.escape(drop), text, re.M).start()
        j = text.index(";\n", i) + 2
        cutdef = tmp_path / ("short_%s.def" % sec)
        cutdef.write_text(text[:i] + text[j:])                              # one statement gone, the header untouched
        got = DPF.def_complete(cutdef, NC, nets, snets)
        assert got[0] is False and "body holds" in got[1] and sec in got[1], (sec, got)


def test_the_tcl_prints_its_marker_after_the_def_is_written():
    """a write_def that dies must not leave a marker: the marker line follows the write_def line in the script the flow runs"""
    t = DPF.WDEF_TCL.splitlines()
    assert next(i for i, ln in enumerate(t) if ln.startswith("write_def")) < next(i for i, ln in enumerate(t) if "WDEF_DONE" in ln)
