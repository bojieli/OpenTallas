"""hold_gate.tcl reads the kit's .busfit liberty when it exists (STACK-TOOLS-2 12-19, PREFLOOR dsdv_slice_lepe_nh_mus_C__t1).

`all_registers -clock_pins` segfaults (sta::FindRegClkPins::matchPin) when a kit macro's liberty cell lacks pins its LEF has; the kit's K/.busfit/<lib> adds them.
Measured on the 12-16 kit's 4_cts.odb (epyc8): raw kit libs -> Signal 11 at `all_registers -clock_pins`; the .busfit lib -> 95,455 clock pins.  The OpenROAD side cannot run
here, so these tests pin the selection rule (the proc, run in tclsh) and that the gate's load line goes through it.
    python3 -m pytest -q tools/die_plan/test_hold_gate_busfit.py"""
import hashlib
import re
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).resolve().parent / "hold_gate.tcl"
TEXT = TCL.read_text()
PROC = re.search(r"proc ot_hg_lib \{f\} \{.*?\n\}\n", TEXT, re.S)

pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")


def pick(lib):
    """what ot_hg_lib returns for LIB, and what it printed"""
    assert PROC, "proc ot_hg_lib is gone from hold_gate.tcl"
    p = subprocess.run(["tclsh"], input=PROC.group(0) + "\nputs RESULT=[ot_hg_lib %s]\n" % lib, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return [ln for ln in p.stdout.splitlines() if ln.startswith("RESULT=")][0][7:], p.stdout


def kit(tmp_path, header_sha=None, name="ot_x_ff.lib"):
    k = tmp_path / "kit"
    (k / "macros").mkdir(parents=True)
    (k / ".busfit").mkdir()
    lib = k / "macros" / name
    lib.write_text("library (ot_x) { }\n")
    if header_sha is not None:
        (k / ".busfit" / name).write_text("/* OT_BUSFIT lib_sha256 %s */\nlibrary (ot_x_busfit) { }\n" % header_sha)
    return lib


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def test_a_busfit_lib_made_from_exactly_this_kit_lib_is_read_instead(tmp_path):
    lib = kit(tmp_path)
    (lib.parent.parent / ".busfit" / lib.name).write_text("/* OT_BUSFIT lib_sha256 %s */\nx\n" % sha(lib))
    got, out = pick(lib)
    assert got == str(lib.parent.parent / ".busfit" / lib.name) and "OT_HOLD_GATE busfit lib" in out


def test_a_fit_made_from_another_lib_is_not_read(tmp_path):
    """a stale fit would read old timing arcs: its header sha must be this kit lib's"""
    lib = kit(tmp_path, header_sha="0" * 64)
    assert pick(lib)[0] == str(lib)


def test_a_kit_lib_without_a_fit_is_read_as_it_is(tmp_path):
    lib = kit(tmp_path)
    assert pick(lib)[0] == str(lib)


def test_a_platform_lib_outside_a_kit_is_untouched(tmp_path):
    p = tmp_path / "plat" / "lib" / "NLDM" / "asap7sc7p5t_SIMPLE_RVT_FF_nldm_211120.lib.gz"
    p.parent.mkdir(parents=True)
    p.write_bytes(b"x")
    assert pick(p)[0] == str(p)


def test_a_missing_kit_lib_is_returned_for_read_liberty_to_report(tmp_path):
    lib = kit(tmp_path)
    (lib.parent.parent / ".busfit" / lib.name).write_text("/* OT_BUSFIT lib_sha256 %s */\n" % sha(lib))
    lib.unlink()
    assert pick(lib)[0] == str(lib)


def test_the_gate_loads_every_lib_through_the_proc():
    """the old line `foreach l $::env(PLIBS) { read_liberty $l }` is what crashed; no raw read of PLIBS may remain, and the proc is defined before it is used"""
    assert "foreach l $::env(PLIBS) { read_liberty [ot_hg_lib $l] }" in TEXT
    assert not re.search(r"read_liberty \$l\b", TEXT)
    assert TEXT.index("proc ot_hg_lib") < TEXT.index("read_liberty [ot_hg_lib $l]") < TEXT.index("read_db $::env(ODB)")
