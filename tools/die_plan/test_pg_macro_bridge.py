"""Thin M6 supply bridges (pg_macro_bridge): plan and check on a small dense macro, one seeded fault a rule, and the native OpenDB step."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_macro_bridge as B  # noqa: E402

STACK = HERE.parents[1] / "physical" / "common_flow" / "stack13" / "stack13.lef"
W, H = 20000, 30000
PINS = (("VDD", 5000), ("VSS", 10000))
# M6 wires on tracks 16 mod 64: two of three tracks full, the third free except for one stub right of each pin
WIRES = [(500, y, W - 500, y + 32) for k in range(40, 420) if k % 3 for y in (64 * k,)]


def mapped(o, x, y, X, Y):
    if o in ("MY", "R180"):
        x, X = W - X, W - x
    if o in ("MX", "R180"):
        y, Y = H - Y, H - y
    return x, y, X, Y


def dump(orient="R0", jobs=(), obs=(), cut=(), extra=(), drop=0):
    out = [f"B u 0 0 {W} {H}"]
    out += ["O u %d %d %d %d" % mapped(orient, *r) for r in WIRES] + ["O u %d %d %d %d" % r for r in obs] + ["C u %d %d %d %d" % r for r in cut]
    out += ["P u %s %d %d %d %d" % (n, *mapped(orient, c - 60, 3000, c + 60, 27000)) for n, c in PINS]
    out += ["S %s M7 %d 0 %d %d" % (n, c - 144, c + 144, H) for n, c in STRAPS]
    out += ["S " + " ".join(map(str, r)) for r in extra]
    for n, cx, y, sx, a, b in jobs[drop:]:
        for L, x, X in (("M6", a, b), ("M6", cx - 23, cx + 23), ("M6", sx - 27, sx + 27), ("V5", cx - 12, cx + 12), ("V6", sx - 16, sx + 16)):
            out.append(f"S {n} {L} {x} {y - 16} {X} {y + 16}")
    return B.read(out + ["END"])


STRAPS = [(n, c + 8640 * k) for n, c in (("VDD", 4000), ("VSS", 8900)) for k in range(2)]


@pytest.mark.parametrize("orient", ["R0", "MX", "MY", "R180"])
def test_every_pin_gets_all_bridges_and_the_check_agrees(orient):
    jobs, few = B.plan(dump(orient))
    assert not few and len(jobs) == B.WANT * len(PINS)
    err, per = B.check(dump(orient, jobs), jobs)
    assert not err and set(per.values()) == {B.WANT}


def test_no_free_track_leaves_the_pin_open_and_the_check_red():
    blanket = [(0, 0, W, H)]
    jobs, few = B.plan(dump(obs=blanket))
    assert not jobs and len(few) == len(PINS)
    assert "pins with fewer than 4 bridges" in B.check(dump(obs=blanket), jobs)[0]


def _faults():
    jobs, _ = B.plan(dump())
    n, cx, y, sx, a, b = j = jobs[4]
    other = next(c for m, c in STRAPS if m != n)
    return jobs, [
        ("core M6 track", dict(obs=[(a + 100, y - 16, a + 300, y + 16)]), None),
        ("core M6 track", dict(obs=[(b + 71, y - 16, b + 100, y + 16)]), None),
        (None, dict(obs=[(b + 72, y - 16, b + 100, y + 16)]), None),
        ("core M6 side", dict(obs=[(a + 100, y + 47, a + 300, y + 79)]), None),
        ("core M6 tip", dict(obs=[(b - 40, y + 48, b + 300, y + 80)]), None),
        ("core M6 wide", dict(obs=[(a, y + 87, b, y + 300)]), None),
        ("cut space", dict(cut=[(cx + 45, y - 16, cx + 69, y + 16)]), None),
        ("not in the database", dict(drop=1), None),
        ("parent M6", dict(extra=[("VSS", "M6", a - 200, y + 60, b + 200, y + 348)]), None),
        ("no strap of the net", {}, (n, cx, y, other, min(a, other - 27), max(b, other + 27))),
        ("not on one pin", {}, ("VSS" if n == "VDD" else "VDD", cx, y, sx, a, b)),
    ]


def test_check_turns_red_for_each_rule():
    jobs, faults = _faults()
    for want, kw, repl in faults:
        js = [repl if repl and i == 4 else j for i, j in enumerate(jobs)]
        err, _ = B.check(dump(jobs=js, **kw), js)
        assert (not err) if want is None else any(want in k for k in err), (want, dict(err))


def test_incomplete_dump_and_foreign_line_stop():
    with pytest.raises(ValueError):
        B.read(["B u 0 0 1 1"])
    with pytest.raises(ValueError):
        B.read(["B u 0 0 9 9", "O u 0 0 10 9", "END"])


def test_generator_carries_the_named_masters_and_refuses_a_bad_name(monkeypatch):
    import gen_phys
    monkeypatch.delenv("OT_PG_BRIDGE", raising=False)
    assert gen_phys.pg_bridge_cfg() == []
    monkeypatch.setenv("OT_PG_BRIDGE", "core_a, core_b core_a")
    assert gen_phys.pg_bridge_cfg() == ["export OT_PG_BRIDGE = core_a core_b"]
    monkeypatch.setenv("OT_PG_BRIDGE", "core_a;x")
    with pytest.raises(ValueError):
        gen_phys.pg_bridge_cfg()


def _lef():
    um = lambda r: " ".join(f"{v / 1000:.3f}" for v in r)
    pins = "".join(f"  PIN {n}\n    DIRECTION INOUT ;\n    USE {'POWER' if n == 'VDD' else 'GROUND'} ;\n    PORT\n      LAYER M5 ;\n      RECT {um((c - 60, 3000, c + 60, 27000))} ;\n"
                   f"    END\n  END {n}\n" for n, c in PINS)
    obs = "".join(f"    RECT {um(r)} ;\n" for r in WIRES)
    return (f"VERSION 5.8 ;\nMACRO dense\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE {W / 1000} BY {H / 1000} ;\n  SYMMETRY X Y ;\n{pins}  OBS\n    LAYER M6 ;\n{obs}"
            "  END\nEND dense\nEND LIBRARY\n")


def _def():
    comp = "".join(f"- u{i} dense + FIXED ( {10000 + 34560 * i} 10000 ) {o} ;\n" for i, o in enumerate(("N", "S", "FN", "FS")))
    return ("VERSION 5.8 ;\nDIVIDERCHAR \"/\" ;\nBUSBITCHARS \"[]\" ;\nDESIGN t ;\nUNITS DISTANCE MICRONS 1000 ;\nDIEAREA ( 0 0 ) ( 160000 60000 ) ;\n"
            f"COMPONENTS 4 ;\n{comp}END COMPONENTS\nSPECIALNETS 2 ;\n"
            + "".join(f"- {n} " + " ".join(f"( u{i} {n} )" for i in range(4)) + f" + USE {u} ;\n" for n, u in (("VDD", "POWER"), ("VSS", "GROUND")))
            + "END SPECIALNETS\nEND DESIGN\n")


TCL = """read_lef stack13.lef
read_lef macro.lef
read_def seed.def
set block [ord::get_db_block]; set m7 [[ord::get_db_tech] findLayer M7]
foreach {n c} {VDD 4000 VSS 6700} {
  set w [odb::dbSWire_create [$block findNet $n] ROUTED]
  for {set x $c} {$x < 159000} {incr x 8640} { odb::dbSBox_create $w $m7 [expr {$x-144}] 1000 [expr {$x+144}] 59000 STRIPE }
}
set ::env(OT_PG_BRIDGE) dense
source pg_macro_bridge.tcl
ot_pg_bridge [pwd]
puts BRIDGED
# the step after placement: the same check on the written shapes; a second VSS strap over one bridge turns it red
ot_pg_bridge_check [pwd]
lassign [split [gets [open pg_macro_bridge.jobs]] " "] n x y sx a b
odb::dbSBox_create [odb::dbSWire_create [$block findNet VSS] ROUTED] [[ord::get_db_tech] findLayer M6] [expr {$a-200}] [expr {$y+60}] [expr {$b+200}] [expr {$y+348}] STRIPE
puts "RED [catch {ot_pg_bridge_check [pwd]}]"
"""


def test_native_step_on_all_four_orientations(tmp_path):
    openroad, docker = shutil.which("openroad"), shutil.which("docker")
    if not (openroad or docker):
        pytest.skip("OpenROAD and Docker are unavailable")
    for name, text in (("macro.lef", _lef()), ("seed.def", _def()), ("t.tcl", TCL)):
        (tmp_path / name).write_text(text)
    for f in (STACK, HERE / "pg_macro_bridge.py", HERE / "pg_macro_bridge.tcl", HERE / "pg_macro_jog.tcl"):
        shutil.copyfile(f, tmp_path / f.name)
    cmd = [openroad] if openroad else [
        docker, "run", "--rm", "--network", "none", "--memory", "1g", "-u", f"{os.getuid()}:{os.getgid()}", "-v", f"{tmp_path}:/fixture", "-w", "/fixture",
        "openroad/orfs:asap7lock", "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"]
    r = subprocess.run([*cmd, "-no_init", "-threads", "1", "-exit", "t.tcl"], cwd=tmp_path, capture_output=True, text=True, timeout=180)
    out = r.stdout + r.stderr
    assert r.returncode == 0 and "BRIDGED" in out and "RED 1" in out, out[-3000:]
    assert out.count(f"check pins 8 bridges {8 * B.WANT} per pin min {B.WANT} median {B.WANT} max {B.WANT}: PASS") == 2, out[-3000:]
