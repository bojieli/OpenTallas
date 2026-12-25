"""PG-PHY-VSS-BRIDGE (S81-SERDES 12-07): a PHY supply region's VSS grid is a second network (full PSM: VSS unconnected); after
pg_phy_vss_bridge.tcl it is one network (PSM and the fast pass agree: PASS), and a candidate over foreign M6 metal is skipped.
Needs docker and the ORFS image (skipped otherwise).  Run as a script: test_pg_phy_vss_bridge.py WORKDIR."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_pg_fast_two_supply as T  # noqa: E402

RECT = "30 29.7 90 60"


def gen_tcl():
    t = T.GEN_TCL.replace("odb::dbBox_create $region 0 [expr {round(29.7 * $dbu)}] [expr {round(120 * $dbu)}] [expr {round(60 * $dbu)}]",
                          "odb::dbBox_create $region [expr {round(30 * $dbu)}] [expr {round(29.7 * $dbu)}] [expr {round(90 * $dbu)}] [expr {round(60 * $dbu)}]")
    t = t.replace("place_macro -macro_name u_prx -location {10.0 32.4}", "place_macro -macro_name u_prx -location {40.0 32.4}")
    t = t.replace("place_macro -macro_name u_ptx -location {70.0 45.36}", "place_macro -macro_name u_ptx -location {40.0 45.36}")
    assert t.count("round(90 * $dbu)") == 1 and "{40.0 45.36}" in t
    return t


BRIDGE_TCL = r"""
read_db /w/good.odb
set pvb_rects {{RECT}}
source /w/pg_phy_vss_bridge.tcl
source /w/pg_phy_vss_bridge.tcl
write_db /w/bridged.odb
# blocked case: a foreign M6 shape across the first candidate row
read_db_none
""".replace("RECT", RECT).split("# blocked case")[0]

ISLAND_PY = r"""
import odb
db = odb.dbDatabase.create(); odb.read_db(db, "/w/good.odb")
b = db.getChip().getBlock()
X0, Y0, X1, Y1, G = 30000, 29700, 90000, 60000, 300
n = 0
for sw in b.findNet("VSS").getSWires():
    for s in list(sw.getWires()):
        x0, y0, x1, y1 = s.xMin(), s.yMin(), s.xMax(), s.yMax()
        cross = [("x", v) for v in (X0, X1) if x0 < v + G and x1 > v - G and y1 > Y0] + ([("y", Y0)] if y0 < Y0 + G and y1 > Y0 - G and x1 > X0 and x0 < X1 else [])
        if not cross:
            continue
        if not s.isVia():
            lay, pieces = s.getTechLayer(), [(x0, y0, x1, y1)]
            for ax, v in cross:
                out = []
                for a, c, d, e in pieces:
                    lo, hi = (a, d) if ax == "x" else (c, e)
                    if hi <= v - G or lo >= v + G:
                        out.append((a, c, d, e)); continue
                    if lo < v - G:
                        out.append((a, c, v - G, e) if ax == "x" else (a, c, d, v - G))
                    if hi > v + G:
                        out.append((v + G, c, d, e) if ax == "x" else (a, v + G, d, e))
                pieces = out
            for a, c, d, e in pieces:
                odb.dbSBox.create(sw, lay, a, c, d, e, "STRIPE")
        odb.dbSBox.destroy(s)
        n += 1
odb.write_db(db, "/w/good.odb")
print("ISLAND_DONE", n)
"""

BLOCK_PY = r"""
import odb
db = odb.dbDatabase.create(); odb.read_db(db, "/w/good.odb")
b = db.getChip().getBlock()
rows = []
for sw in b.findNet("VSS").getSWires():
    for s in sw.getWires():
        if not s.isVia() and s.getTechLayer().getName() == "M6" and s.xMin() >= 28000 and s.xMax() <= 92000 and s.yMin() >= 29700:
            rows.append((s.yMin(), s.yMax(), s.xMin()))
y0, y1, x = min(rows)
sw = list(b.findNet("VDDPHY").getSWires())[0]
odb.dbSBox.create(sw, db.getTech().findLayer("M6"), x - 1500, y0, x - 900, y1, "STRIPE")
odb.write_db(db, "/w/blocked_in.odb")
print("BLOCK_DONE")
"""


def run(work):
    work = Path(work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    (work / "phy_mac.lef").write_text(T._lef())
    (work / "top.v").write_text(T._verilog())
    (work / "gen.tcl").write_text(gen_tcl())
    shutil.copyfile(HERE / "pg_phy_vss_bridge.tcl", work / "pg_phy_vss_bridge.tcl")
    (work / "bridge.tcl").write_text(BRIDGE_TCL)
    (work / "block.py").write_text(BLOCK_PY)
    (work / "bridge2.tcl").write_text(BRIDGE_TCL.replace("/w/good.odb", "/w/blocked_in.odb").replace("/w/bridged.odb", "/w/blocked.odb"))
    out = T._docker(work, T.ORD, "-no_init", "-exit", "/w/gen.tcl")
    assert "GEN_DONE" in out, out[-3000:]
    (work / "island.py").write_text(ISLAND_PY)
    out = T._docker(work, T.ORD, "-no_init", "-python", "-exit", "/w/island.py")
    assert "ISLAND_DONE" in out, out[-3000:]
    logs = {"bridge": T._docker(work, T.ORD, "-no_init", "-exit", "/w/bridge.tcl")}
    assert "BLOCK_DONE" in T._docker(work, T.ORD, "-no_init", "-python", "-exit", "/w/block.py")
    logs["blocked"] = T._docker(work, T.ORD, "-no_init", "-exit", "/w/bridge2.tcl")
    res = {c: T.check(work, c, False) for c in ("good", "bridged")}
    res["bridged_fast"] = T.check(work, "bridged", True)
    for k, v in logs.items():
        for ln in v.splitlines():
            if ln.startswith("PHY_VSS_BRIDGE"):
                print(k, ln)
    for k, v in res.items():
        print("CASE", k, v["verdict"], v["psm"], v["byfast"])
    return logs, res


def judge(logs, res):
    assert res["good"]["verdict"] != "PASS" and res["good"]["psm"]["VSS"] != "0"
    assert res["bridged"]["verdict"] == "PASS" and set(res["bridged"]["psm"].values()) == {"0"}
    assert res["bridged_fast"]["verdict"] == "PASS" and "VSS" in res["bridged_fast"]["byfast"]
    assert "already in this database" in logs["bridge"]                                      # second source: no second set
    assert " skipped_foreign_metal 0 " in logs["bridge"] and " skipped_foreign_metal 0 " not in logs["blocked"]


@pytest.mark.skipif(not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", T.IMAGE], capture_output=True).returncode != 0,
                    reason="needs docker and the ORFS image")
def test_bridge_makes_the_region_ground_one_network(tmp_path):
    judge(*run(tmp_path))

def test_kit_hook_text():
    import gen_phys as G
    t = G.phy_vss_bridge_hook_tcl([[240.192, 947.16, 2500.956, 1226.88]])
    assert "set ::pvb_rects {{240.192 947.16 2500.96 1226.88}}" in t and "uplevel #0" in t


if __name__ == "__main__":
    judge(*run(sys.argv[1]))
    print("BRIDGE TEST PASS")
