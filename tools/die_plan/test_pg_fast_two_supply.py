"""PG-FAST with two supply nets of one type (S81-SERDES 12-07: VDD + VDDPHY of the SerDes PHY region): the fast pass agrees with the
full PSM analysis on a small routed-PG design built the way the serdes kits build theirs (PHY voltage-domain region, pdngen, M5 macro
supply pins), and a disconnected VDDPHY pin is never passed.  Needs docker and the ORFS image (skipped otherwise).

    python3 test_pg_fast_two_supply.py WORKDIR      prints the comparison table
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
IMAGE = os.environ.get("ORFS_IMAGE", "openroad/orfs:latest")
ORD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
DOCKER = os.environ.get("SIGNOFF_DOCKER", "docker")

NCELL = 400


def _lef():
    pins = ""
    for name, use, x0 in (("VDD", "POWER", 2.000), ("VSS", "GROUND", 2.312)):
        rects = "".join("        RECT %.3f 0.100 %.3f 10.700 ;\n" % (x0 + 8 * k, x0 + 8 * k + 0.120) for k in range(5))
        pins += ("  PIN %s\n    DIRECTION INOUT ;\n    USE %s ;\n    PORT\n      LAYER M5 ;\n%s    END\n  END %s\n" % (name, use, rects, name))
    return ("VERSION 5.8 ;\nBUSBITCHARS \"[]\" ;\nDIVIDERCHAR \"/\" ;\nMACRO phy_mac\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE 40.000 BY 10.800 ;\n"
            "%sEND phy_mac\nEND LIBRARY\n" % pins)


def _verilog():
    v = ["module top;"] + ["  wire n%d;" % i for i in range(NCELL + 1)]
    v += ["  INVx1_ASAP7_75t_R u%d (.A(n%d), .Y(n%d));" % (i, i, i + 1) for i in range(NCELL)]
    return "\n".join(v + ["  phy_mac u_prx ();", "  phy_mac u_ptx ();", "endmodule", ""])


GEN_TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef $P/lef/asap7_tech_1x_201209.lef
read_lef $P/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_lef /w/phy_mac.lef
read_verilog /w/top.v
link_design top
initialize_floorplan -die_area {0 0 120 60} -core_area {1.08 1.08 118.8 58.86} -site asap7sc7p5t
source $P/openRoad/make_tracks.tcl
set b [ord::get_db_block]
set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
foreach row [$b getRows] { if {[[$row getBBox] yMax] > 29.7 * $dbu} { odb::dbRow_destroy $row } }
place_macro -macro_name u_prx -location {10.0 32.4} -orientation R0 -exact
place_macro -macro_name u_ptx -location {70.0 45.36} -orientation R0 -exact
set rows [lsort -command {apply {{a c} {expr {[[$a getBBox] yMin] - [[$c getBBox] yMin]}}}} [$b getRows]]
set i 0
foreach row $rows {
  set x [[$row getBBox] xMin]; set y [[$row getBBox] yMin]
  for {set k 0} {$k < 40 && $i < NCELL} {incr k; incr i} {
    set inst [$b findInst u$i]; $inst setOrient [$row getOrient]; $inst setLocation [expr {$x + $k * 2160}] $y; $inst setPlacementStatus PLACED
  }
}
set n [odb::dbNet_create $b VDDPHY]; $n setSigType POWER; $n setSpecial
add_global_connection -net {VDD} -inst_pattern {^(?!(u_prx|u_ptx)$).*} -pin_pattern {^VDD$} -power
add_global_connection -net {VDDPHY} -inst_pattern {^(u_prx|u_ptx)$} -pin_pattern {^VDD$} -power
add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground
global_connect
set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}
set region [odb::dbRegion_create $b phy]
odb::dbBox_create $region 0 [expr {round(29.7 * $dbu)}] [expr {round(120 * $dbu)}] [expr {round(60 * $dbu)}]
set_voltage_domain -name {phy} -region {phy} -power {VDDPHY} -ground {VSS}
define_pdn_grid -name {top} -voltage_domains {CORE} -pins {M7}
add_pdn_stripe -grid {top} -layer {M1} -width {0.018} -pitch {0.54} -offset {0} -followpins
add_pdn_stripe -grid {top} -layer {M2} -width {0.018} -pitch {0.54} -offset {0} -followpins
add_pdn_stripe -grid {top} -layer {M5} -width {0.12} -spacing {0.072} -pitch {4.32} -offset {2.064}
add_pdn_stripe -grid {top} -layer {M6} -width {0.288} -spacing {0.096} -pitch {4.32} -offset {1.968}
add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}
add_pdn_connect -grid {top} -layers {M1 M2}
add_pdn_connect -grid {top} -layers {M2 M5}
add_pdn_connect -grid {top} -layers {M5 M6}
add_pdn_connect -grid {top} -layers {M6 M7}
define_pdn_grid -name {phy} -voltage_domains {phy} -pins {M7}
add_pdn_stripe -grid {phy} -layer {M6} -width {0.288} -spacing {0.096} -pitch {4.32} -offset {1.968}
add_pdn_stripe -grid {phy} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}
add_pdn_connect -grid {phy} -layers {M6 M7}
define_pdn_grid -macro -name {phy_macro} -instances {{^u_prx$} {^u_ptx$}} -voltage_domains {phy} -halo {0}
add_pdn_connect -grid {phy_macro} -layers {M5 M6}
pdngen
write_db /w/good.odb
puts GEN_DONE
""".replace("NCELL", str(NCELL))

VARIANTS_PY = r"""
import odb


def load():
    db = odb.dbDatabase.create()
    odb.read_db(db, "/w/good.odb")
    return db, db.getChip().getBlock()


# 1: the vias from the VDDPHY grid down to u_ptx's M5 supply pins are gone (pin disconnected, still bound to VDDPHY)
db, b = load()
bb = b.findInst("u_ptx").getBBox()
n = 0
for sw in b.findNet("VDDPHY").getSWires():
    for s in list(sw.getWires()):
        if s.isVia() and s.xMin() < bb.xMax() and s.xMax() > bb.xMin() and s.yMin() < bb.yMax() and s.yMax() > bb.yMin():
            odb.dbSBox.destroy(s)
            n += 1
assert n, "no via removed"
print("VARIANT via_cut removed", n)
odb.write_db(db, "/w/via_cut.odb")
# 2: u_ptx moved off every VDDPHY shape
db, b = load()
i = b.findInst("u_ptx")
i.setPlacementStatus("PLACED")
i.setLocation(70000, 5000)
odb.write_db(db, "/w/moved.odb")
# 3: u_ptx VDD ITerm unbound
db, b = load()
b.findInst("u_ptx").findITerm("VDD").disconnect()
odb.write_db(db, "/w/unbound.odb")
print("VARIANTS_DONE")
"""
CASES = ("good", "via_cut", "moved", "unbound")


def _docker(work, *args):
    return subprocess.run([DOCKER, "run", "--rm", "-v", "%s:/w" % work, IMAGE, *args], capture_output=True, text=True, timeout=1800).stdout


def build(work):
    work = Path(work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    (work / "phy_mac.lef").write_text(_lef())
    (work / "top.v").write_text(_verilog())
    (work / "gen.tcl").write_text(GEN_TCL)
    (work / "variants.py").write_text(VARIANTS_PY)
    out = _docker(work, ORD, "-no_init", "-exit", "/w/gen.tcl")
    assert "GEN_DONE" in out, out[-3000:]
    out = _docker(work, ORD, "-no_init", "-python", "-exit", "/w/variants.py")
    assert "VARIANTS_DONE" in out, out[-3000:]
    return work


def check(work, case, fast):
    import pg_connectivity as PGC
    os.environ["OT_PG_FAST"] = "1" if fast else "0"
    out = work / ("%s_%s" % (case, "fast" if fast else "psm"))
    res = PGC.run(work / (case + ".odb"), out, IMAGE, ORD, docker=DOCKER)
    log = (out / "pg_connectivity" / "pg_check.log").read_text(errors="replace")
    psm, byfast = {}, []
    for ln in log.splitlines():
        if ln.startswith("PGCHK PSM net="):
            net = ln.split("net=")[1].split()[0]
            psm[net] = ln.split(" rc=")[1].split()[0]
            if "fast union-find" in ln:
                byfast.append(net)
    return dict(verdict=res.get("verdict"), psm=psm, byfast=sorted(byfast), log=log,
                pin_coverage=res.get("pin_coverage"))


def compare(work):
    rows = []
    for c in CASES:
        full, fast = check(work, c, False), check(work, c, True)
        rows.append((c, full, fast))
        print("CASE %-8s full: %-6s %s | fast: %-6s %s skipped-PSM=%s" % (c, full["verdict"], full["psm"], fast["verdict"], fast["psm"], fast["byfast"]), flush=True)
        for ln in fast["log"].splitlines():
            if ln.startswith("PG_FAST") or ln.startswith("PGCHK VERDICT") or ln.startswith("PGCHK INSTS"):
                print("      " + ln[:200])
    return rows


def assert_agree(rows):
    r = {c: (full, fast) for c, full, fast in rows}
    for c, (full, fast) in r.items():
        assert full["verdict"] == fast["verdict"], c
        assert full["psm"] == fast["psm"], c
        assert not full["byfast"], c
    full, fast = r["good"]
    assert fast["verdict"] == "PASS" and fast["byfast"] == ["VDD", "VDDPHY", "VSS"]
    assert fast["pin_coverage"]["miswired_count"] == 0, fast["pin_coverage"]
    for c in ("via_cut", "moved"):
        full, fast = r[c]
        assert full["verdict"] != "PASS" and full["psm"]["VDDPHY"] != "0" and "VDDPHY" not in fast["byfast"], c
    full, fast = r["unbound"]
    assert fast["verdict"] != "PASS" and not fast["byfast"]


@pytest.mark.skipif(not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode != 0,
                    reason="needs docker and the ORFS image")
def test_fast_agrees_with_psm_on_two_supplies(tmp_path):
    assert_agree(compare(build(tmp_path)))


if __name__ == "__main__":
    rows = compare(build(sys.argv[1]))
    assert_agree(rows)
    print("AGREE: all %d cases" % len(rows))
