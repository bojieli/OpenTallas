"""The GRT reload loses placement ETAP state. Test a private, single-stage correction."""
import os
from pathlib import Path
import re
import shutil
import subprocess

import pytest

TB = Path(__file__).with_name("tap_balance.tcl").read_text()
PROCS = TB[TB.index("proc tb_placement_leaf "):TB.index("proc tb_core_report ")]
MOCK = r"""
set tb_grt 1
set tb_tag p
set tb_etap 1
set tb_conv 0
set tb_blk block
set tb_win 20
set tb_tol 10
set tb_cstage 30
set tb_master master
set ::env(OT_TAP_GRT_LEAF) 1
set p {u_bound.u_u_r0_u_s0/clk[0]}
set tap clk_c7
set prefix u_bound_u_u_r0_u_s0_clk_0_
set leaf ${prefix}_ce0_tree
set driver_name ${prefix}_ce0_d8
set terms {sink out}
set bterms {}
set edits {}
set sig CLOCK
set master master
set deficit 29
proc block {method pin} {return sink}
proc sink {method} {return [dict get {getId 1 getNet net getMTerm in} $method]}
proc out {method} {return [dict get {getId 2 getInst buf getMTerm driver} $method]}
proc buf {method} {return [dict get [list getName $::driver_name getMaster $::master] $method]}
proc master {method} {return BUFx4}
proc other {method} {return BUFx2}
proc driver {method} {return OUTPUT}
proc in {method} {return INPUT}
proc net {method} {
    return [dict get [list getName $::leaf getITerms $::terms getBTerms $::bterms getSigType $::sig] $method]
}
proc tb_pin_name {it} {return $::p}
proc tb_outside {it} {return {12 23}}
proc tb_hang {it src nb tag x y} {
    if {$it ne "sink" || $src ne "net" || $nb != 1 || $x != 12 || $y != 23} {error "wrong edit"}
    lappend ::edits $tag
    set ::leaf ${tag}_tree
    set ::driver_name ${tag}_d0
    return 1
}
"""


def test_gen_environment(monkeypatch):
    from test_tapbal_grt import _cfg, gen_phys
    knob = "OT_TAP_GRT_LEAF"
    monkeypatch.delenv(knob, raising=False)
    assert knob not in _cfg(monkeypatch, env="1")
    monkeypatch.setenv(knob, "1")
    assert f"export {knob} = 1" in _cfg(monkeypatch, env="1")
    assert gen_phys.kit_effective_env()[knob] == "1"


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh required")
@pytest.mark.parametrize("case,expected", [
    ("", 1), ("set leaf ${prefix}_cb2_tree; set driver_name ${prefix}_cb2_d0", 1),
    ("unset ::env(OT_TAP_GRT_LEAF)", 0), ("set ::env(OT_TAP_GRT_LEAF) 0", 0),
    ("set tb_tag {}", 0), ("set tb_grt 0", 0), ("set tb_conv 1", 0), ("set tb_etap 0", 0),
    ("set tap clk_t7", 0), ("set leaf native", 0), ("set sig SIGNAL", 0),
    ("set terms {out sink sibling}", 0), ("set bterms port", 0),
    ("set leaf other_ce0_tree", 0), ("set driver_name other_ce0_d0", 0),
    ("set driver_name ${prefix}_ce1_d0", 0), ("set master other", 0),
    ("set deficit -32", 0), ("set deficit 20", 0), ("set deficit 45", 0),
    ("set tb_win 10; set deficit 15", 0), ("set tb_tol 32", 0),
])
def test_reloaded_sink(case, expected):
    tcl = PROCS + MOCK + case + r"""
set n [tb_restore_leaf $p $tap $deficit]
set repeat [tb_restore_leaf $p $tap $deficit]
puts "DONE $n $repeat [llength $edits] [join $edits]"
"""
    result = subprocess.run(["tclsh"], input=tcl, capture_output=True, text=True, check=True)
    assert not result.stderr
    want = f"DONE {expected} 0 {expected}"
    if expected:
        want += " u_bound_u_u_r0_u_s0_clk_0__cbp0"
    assert result.stdout.strip().splitlines()[-1] == want


# Controlled fork with the same buffer family as production. No extracted interconnect.
NETLIST = r"""
module trial(input clk, input d, output q);
wire ct,c0,c1,b,early_CLK_ce0_tree,u,v,w,x,y,z;
BUFx4_ASAP7_75t_R shared (.A(clk),.Y(ct));
BUFx4_ASAP7_75t_R branch (.A(ct),.Y(c0));
BUFx4_ASAP7_75t_R sibling (.A(c0),.Y(c1));
BUFx4_ASAP7_75t_R early_CLK_ce0_d0 (.A(ct),.Y(early_CLK_ce0_tree));
DFFHQNx3_ASAP7_75t_R upstream (.D(d),.CLK(c1),.QN(u));
BUFx4_ASAP7_75t_R data1 (.A(u),.Y(v));
BUFx4_ASAP7_75t_R data2 (.A(v),.Y(w));
DFFHQNx3_ASAP7_75t_R early (.D(w),.CLK(early_CLK_ce0_tree),.QN(x));
BUFx4_ASAP7_75t_R data3 (.A(x),.Y(y));
BUFx4_ASAP7_75t_R data4 (.A(y),.Y(z));
DFFHQNx3_ASAP7_75t_R downstream (.D(z),.CLK(c1),.QN(q));
endmodule
"""
BUILD = r"""
set p /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef [lindex [glob $p/lef/asap7_tech*.lef] 0]
read_lef [lindex [glob $p/lef/*_28_R*.lef] 0]
read_verilog probe.v
link_design trial
initialize_floorplan -die_area {0 0 20 20} -core_area {1 1 19 19} -site asap7sc7p5t
set tb_blk [ord::get_db_block]
set x 1500
foreach inst [$tb_blk getInsts] {
 $inst setLocation $x 2160
 $inst setPlacementStatus PLACED
 incr x 1000
}
[$tb_blk findNet early_CLK_ce0_tree] setSigType CLOCK
write_db before.odb
"""
MEASURE = r"""
set p /OpenROAD-flow-scripts/flow/platforms/asap7
foreach cat {SEQ INVBUF} {
 foreach lib [glob $p/lib/NLDM/*${cat}*RVT_$::env(CORNER)*] { read_liberty $lib }
}
read_db before.odb
set tb_blk [ord::get_db_block]
set tb_master [[ord::get_db] findMaster BUFx4_ASAP7_75t_R]
set tb_grt 1
set tb_tag p
set tb_etap 1
set tb_conv 0
set tb_win 20
set tb_tol 10
set tb_cstage 30
set tb_taken 0
source selected.tcl
proc tb_outside {it} {return {15498 2160}}
set n [tb_restore_leaf early/CLK clk_c7 29]
puts "ADDED $n"
if {$n != $::env(OT_TAP_GRT_LEAF) || [tb_restore_leaf early/CLK clk_c7 29]} {error "leaf guard"}
create_clock -period 450 [get_ports clk]
set_clock_transition 10 [all_clocks]
set_propagated_clock [all_clocks]
report_checks -path_delay min_max -group_path_count 4 -format full_clock_expanded -digits 4
"""

@pytest.mark.skipif(not os.environ.get("OT_TEST_ORFS_IMAGE"), reason="requires the ORFS ASAP7 image")
def test_native_reload_and_sta(tmp_path):
    """Check the real private leaf mutation on a reloaded ODB, in both timing directions."""
    (tmp_path / "probe.v").write_text(NETLIST)
    (tmp_path / "build.tcl").write_text(BUILD)
    (tmp_path / "probe.tcl").write_text(MEASURE)
    (tmp_path / "selected.tcl").write_text(
        TB[TB.index("proc tb_name_taken "):TB.index("proc tb_outside ")] + PROCS)
    run = """
    set -eu
    or=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
    "$or" -threads 1 -no_init -no_splash -exit build.tcl
    for CORNER in TT FF; do
        for OT_TAP_GRT_LEAF in 0 1; do
            export CORNER OT_TAP_GRT_LEAF
            "$or" -threads 1 -no_init -no_splash -exit probe.tcl > "${CORNER}${OT_TAP_GRT_LEAF}.log" 2>&1 ||
                { cat "${CORNER}${OT_TAP_GRT_LEAF}.log"; exit 1; }
        done
    done
    """
    subprocess.run(["docker", "run", "--rm", "--pull=never", "--network=none", "--cpus=1",
                    "--memory=1g", "--memory-swap=1g", "--user", f"{os.getuid()}:{os.getgid()}",
                    "-v", f"{tmp_path}:/test", "-w", "/test",
                    os.environ["OT_TEST_ORFS_IMAGE"], "bash", "-c", run], check=True)

    def metrics(name):
        text = (tmp_path / f"{name}.log").read_text()
        slacks, sibling, skew = {}, {}, {}
        for record in text.split("Startpoint: ")[1:]:
            start = record.split()[0]
            mode = re.search(r"Path Type: (min|max)", record)[1]
            k = start, mode
            slacks[k] = float(re.search(r"([-\d.]+)\s+slack \(MET\)", record)[1])
            pins = {pin: float(time) % 450 for time, pin in
                    re.findall(r"([\d.]+) \^ (early|upstream|downstream)/CLK ", record)}
            sibling[k] = pins["downstream" if start == "early" else "upstream"]
            skew[k] = abs(pins["early"] - sibling[k])
        assert set(slacks) == {(s, m) for s in ("upstream", "early") for m in ("min", "max")}
        return slacks, sibling, skew

    for corner in ("TT", "FF"):
        old, sibling, skew = metrics(corner + "0")
        new, after, reduced = metrics(corner + "1")
        assert sibling == after
        assert all(reduced[k] < skew[k] for k in skew)
        for mode in ("min", "max"):
            assert min(v for k, v in new.items() if k[1] == mode) > min(v for k, v in old.items() if k[1] == mode) > 0
