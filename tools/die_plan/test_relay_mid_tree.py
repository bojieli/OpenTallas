"""relay_mid.tcl TREE (S81-R0HOP 11-30): a forked relay chain (S81 col xb: copy flop feeding two u_y_xd chains) is seated with
the stages it has; OT_RELAY_MID_TREE=0 leaves it to GPL (old behaviour).  Needs docker + openroad/orfs:asap7lock.
python3 -m pytest -q tools/die_plan/test_relay_mid_tree.py"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FF = "DFFHQNx1_ASAP7_75t_R"
W = 4
# src (1000,500) -> u_y_cp (fork) -> u_y_a0 -> u_y_a1 -> far sink (100,100)
#                                 -> u_y_b0 -> u_y_b1 -> near sink (700,550)
POS = {"src": (1000, 500), "fsk": (100, 100), "nsk": (700, 550)}


def _netlist():
    v = ["module t(input wire clk, input wire a);"]
    for k in range(W):
        v += [f"  wire s{k}, c{k}, a0_{k}, a1_{k}, b0_{k}, b1_{k};",
              f"  {FF} src{k} (.CLK(clk), .D(a), .QN(s{k}));",
              f"  {FF} \\u_y_cp.r[{k}]  (.CLK(clk), .D(s{k}), .QN(c{k}));",
              f"  {FF} \\u_y_aa.r[{k}]  (.CLK(clk), .D(c{k}), .QN(a0_{k}));",
              f"  {FF} \\u_y_ab.r[{k}]  (.CLK(clk), .D(a0_{k}), .QN(a1_{k}));",
              f"  {FF} \\u_y_ba.r[{k}]  (.CLK(clk), .D(c{k}), .QN(b0_{k}));",
              f"  {FF} \\u_y_bb.r[{k}]  (.CLK(clk), .D(b0_{k}), .QN(b1_{k}));",
              f"  {FF} fsk{k} (.CLK(clk), .D(a1_{k}), .QN());",
              f"  {FF} nsk{k} (.CLK(clk), .D(b1_{k}), .QN());"]
    v.append("endmodule\n")
    return "\n".join(v)


TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
read_verilog /w/t.v
link_design t
initialize_floorplan -die_area "0 0 1500 1200" -core_area "5 5 1495 1195" -site asap7sc7p5t
set blk [ord::get_db_block]
set u [[ord::get_db_tech] getDbUnitsPerMicron]
foreach i [$blk getInsts] {
  set n [$i getName]
  set at {}
  if {[string match src* $n]} { set at {1000 500} } elseif {[string match fsk* $n]} { set at {100 100} } elseif {[string match nsk* $n]} { set at {700 550} }
  if {$at ne {}} { $i setLocation [expr {[lindex $at 0] * $u}] [expr {[lindex $at 1] * $u}]; $i setPlacementStatus FIRM
  } else { $i setLocation [expr {10 * $u}] [expr {10 * $u}]; $i setPlacementStatus PLACED }
}
set ::env(RESULTS_DIR) /w
set ::env(OT_RELAY_MID_RE) {^(u_y_[a-z]+)[.]}
source /w/relay_mid.tcl
foreach i [$blk getInsts] {
  set n [string map {\\ {}} [$i getName]]
  if {[regexp {^u_y_([a-z]+)[.]} $n -> g]} {
    set b [$i getBBox]
    puts "CHK $g [expr {[$b xMin] / double($u)}] [expr {[$b yMin] / double($u)}] [$i getPlacementStatus]"
  }
}
"""


def _run(env):
    if not shutil.which("docker"):
        pytest.skip("no docker")
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "t.v").write_text(_netlist())
        (Path(d) / "t.tcl").write_text(env + TCL)
        shutil.copy(HERE / "relay_mid.tcl", d)
        cmd = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /w/t.tcl; chmod -R a+rwX /w"
        r = subprocess.run(["docker", "run", "--rm", "--memory=4g", "--memory-swap=4g", "-v", f"{d}:/w",
                            "openroad/orfs:asap7lock", "bash", "-lc", cmd], capture_output=True, text=True, timeout=600)
        if r.returncode and "Unable to find image" in r.stderr:
            pytest.skip("image missing")
        return r.stdout


def _pos(out):
    pos = {}
    for g, x, y, st in re.findall(r"CHK ([a-z]+) ([0-9.]+) ([0-9.]+) (\w+)", out):
        pos.setdefault(g, []).append((float(x), float(y), st))
    return {g: (sum(p[0] for p in v) / len(v), sum(p[1] for p in v) / len(v), v[0][2]) for g, v in pos.items()}


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def test_forked_tree_seated():
    out = _run("")
    assert "OT_RELAY_MID_TREE seated 5 stations of 1 forked relay trees" in out, out[-3000:]
    p = _pos(out)
    assert all(p[g][2] == "FIRM" for g in ("cp", "aa", "ab", "ba", "bb")), p
    for chain, sink in ((("cp", "aa", "ab"), "fsk"), (("cp", "ba", "bb"), "nsk")):
        pts = [POS["src"]] + [p[g][:2] for g in chain] + [POS[sink]]
        assert max(_man(pts[i], pts[i + 1]) for i in range(len(pts) - 1)) < 345, (chain, pts)


def test_opt_out_is_old_behaviour():
    out = _run("set ::env(OT_RELAY_MID_TREE) 0\n")
    assert "OT_RELAY_MID_TREE" not in out and "OT_RELAY_MID placed 0 relay flops" in out, out[-3000:]
