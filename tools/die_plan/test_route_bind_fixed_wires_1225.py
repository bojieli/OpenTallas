"""FIXED-WIRES 12-25: the router's own check leaves out spacing between two FIXED wires; route_bind check says so and asks the strict check."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402

FIX = {"FIXED": dict(nets=2, paths=2)}


def awk(prog, text):
    return subprocess.run(["awk", prog], input=text, capture_output=True, text=True, check=True).stdout


def test_wire_types_are_counted_per_net_and_path():
    d = "SPECIALNETS 1 ;\n- VDD ( * VDD ) + FIXED M1 18 ( 0 0 ) ( 9 * ) ;\nEND SPECIALNETS\nNETS 4 ;\n" \
        "- a ( PIN a ) + USE SIGNAL\n + FIXED M3 ( 0 0 ) ( * 9 )\n NEW M7 ( 0 9 ) ( 9 * )\n + ROUTED M2 ( 1 1 ) ( * 2 ) ;\n" \
        "- b ( PIN b ) + FIXED M3 ( 0 0 ) ( * 9 ) ;\n- FIXED ( PIN FIXED ) + USE SIGNAL + ROUTED M2 ( 0 0 ) ( * 9 ) ;\n- c ( PIN c ) ;\nEND NETS\n"
    got = RB.wire_types(awk(RB.WIRE_TYPES_AWK, d))
    assert got == {"FIXED": dict(nets=2, paths=3), "ROUTED": dict(nets=2, paths=2)}


def test_the_highest_layer_of_a_frozen_database_counts():
    assert awk(RB.TOP_AWK, "NETS 1 ;\n- a ( PIN a )\n + FIXED M8 ( 0 0 ) ( * 9 ) ;\nEND NETS\n").strip() == "8"      # was 3: M4 to M8 were not checked at all


class S:
    """a session that writes the planted database without a container"""
    image, docker, mem = "img", "docker", 8

    def __init__(self, work, fits=True, plant=True):
        self.work, self.ok, self.plant = Path(work), fits, plant

    def fits(self, kind, odb):
        if not self.ok:
            raise RB.Oom("the check_drc session", 30)

    def run(self, tag, mounts, args, **kw):
        (self.work / "plant.odb").write_text("plant")
        return 0, "OT_PLANT_DONE" if self.plant else ""


PLANT = dict(real_candidates=1, real_first=[dict(nets=["p1b", "p1a"])])


def judge(tmp_path, control=PLANT, real=0, sha=None, types=FIX, **kw):
    odb = tmp_path / "x.odb"
    odb.write_text("db")
    asked = []

    def strict(path, **k):
        asked.append(Path(path).name)
        if isinstance(control, Exception):
            raise control
        return control if Path(path).name == "plant.odb" else dict(odb_sha256=sha or RB.sha256(odb), real_candidates=real, real_first=[], by_rule={}, report_markers=real)
    return RB.fixed_wire_check(S(tmp_path, **kw), odb, types, strict), asked


def test_only_databases_with_fixed_wires_are_asked(tmp_path):
    assert judge(tmp_path, types={"ROUTED": dict(nets=9, paths=9)}) == (None, []) and judge(tmp_path, types={"FIXED": dict(nets=1, paths=4)}) == (None, [])
    assert judge(tmp_path, types={})[0]["state"] == "NOT CHECKED"
    r, asked = judge(tmp_path, real=3)
    assert r["state"] == "CHECKED" and r["real_candidates"] == 3 and asked == ["plant.odb", "x.odb"]
    line = RB.fixed_line(dict(fixed_wires=r))
    assert "FIXED 2 nets 2 paths" in line and "3 real candidate(s)" in line and "NOT CHECKED between two FIXED wires" in line and RB.fixed_line({}) == ""


@pytest.mark.parametrize("kw, why", [
    (dict(control=dict(real_candidates=0, real_first=[])), "planted error was not found"),
    (dict(control=dict(real_candidates=1, real_first=[dict(nets=["p0a", "p0b"])])), "planted error was not found"),       # the legal pair instead
    (dict(control=dict(real_candidates=2, real_first=[dict(nets=["p1a", "p1b"]), dict(nets=["p0a", "p0b"])])), "planted error was not found"),
    (dict(control=ValueError("cut short")), "cut short"), (dict(fits=False), "needs 30 GB"), (dict(plant=False), "planted database was not written"),
    (dict(sha="0" * 64), "another database")])
def test_anything_else_is_not_checked_never_clean(tmp_path, kw, why):
    r, _ = judge(tmp_path, **kw)
    assert r["state"] == "NOT CHECKED" and why in r["why"] and "real_candidates" not in r
    assert "NOT CHECKED (" in RB.fixed_line(dict(fixed_wires=r))


GUIDES = """
set l [[ord::get_db_tech] findLayer M3]
foreach n [[ord::get_db_block] getNets] {
  set b [[lindex [$n getBTerms] 0] getBBox]; set x [expr {[$b xMin]/540*540}]
  for {set y 4860} {$y < 9100} {incr y 540} { set r [odb::Rect]; $r init $x $y [expr {$x+540}] [expr {$y+540}]; odb::dbGuide_create $n $l $l $r 0 }
}
write_db /w/final.odb
"""


IMAGE = "openroad/orfs:asap7lock"


def outer_id(kind, inner):
    """this process's id as the docker daemon sees it.  In a user namespace (a gate under `unshare -r`) we are 0 inside; a container told to run as 0 writes files of the real root,
    which this process then cannot overwrite: "Permission denied: .../c.rpt" """
    with open("/proc/self/%s_map" % kind) as f:
        for ln in f:
            i, o, n = map(int, ln.split())
            if i <= inner < i + n:
                return o + inner - i
    return inner


@pytest.mark.skipif(shutil.which("docker") is None or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode != 0, reason="needs the OpenROAD image")
@pytest.mark.parametrize("kind, router, strict", [("FIXED", 0, 1), ("ROUTED", 1, None), ("mixed", 1, 1)])
def test_the_same_two_wires_by_type_in_the_real_router(tmp_path, monkeypatch, kind, router, strict):
    """12 nm between two M3 wires, 18 nm required.  mixed: a third, legal pair stays FIXED beside a FIXED / ROUTED error"""
    d = RB.plant_def()
    if kind == "ROUTED":
        d = d.replace("SIGNAL + FIXED M3", "SIGNAL + ROUTED M3")
    elif kind == "mixed":
        i = d.index("- p1b ( PIN")
        d = d[:i] + d[i:].replace("SIGNAL + FIXED M3", "SIGNAL + ROUTED M3", 1)
    uid, gid = outer_id("uid", os.getuid()), outer_id("gid", os.getgid())
    monkeypatch.setattr(os, "getuid", lambda: uid)          # what route_bind and drc_truth give the container as --user
    monkeypatch.setattr(os, "getgid", lambda: gid)
    (tmp_path / "plant.def").write_text(d)
    (tmp_path / "a.tcl").write_text(RB.PLANT_TCL + GUIDES)
    subprocess.run(["docker", "run", "--rm", "--network", "none", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", f"{tmp_path}:/w", IMAGE, RB.OPENROAD,
                    "-no_init", "-exit", "/w/a.tcl"], check=True, capture_output=True)
    path = RB.check_only(tmp_path / "final.odb", IMAGE, docker="docker", mem=8)
    e = RB.receipts(Path(path).parent)[0]
    f = e.get("fixed_wires")
    assert e["drc"] == router and (f and f.get("real_candidates")) == strict, (e["drc"], f)
    assert RB.receipt_for(Path(path).parent, RB.sha256(tmp_path / "final.odb"))                 # the sign-off still believes the receipt
