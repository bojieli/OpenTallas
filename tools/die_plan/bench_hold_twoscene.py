#!/usr/bin/env python3
"""TOOL-HOLD2 bench (docker, OpenROAD image): a design with two hold violators that differ in TT setup slack.
  endpoint cA/D : hold violator, TT setup slack large       -> may be buffered
  endpoint cB/D : hold violator (short AND input) AND a 60-inverter long path -> TT setup slack negative -> must NOT be buffered
usage: bench_hold_twoscene.py WORKDIR [--image IMG]   prints OLD (FF-only hold session) and NEW (two-scene) numbers and asserts.
OLD = FF-only hold repair (what hold_after_tt.sh runs): buffers cB and drops TT setup.  NEW = tt_setup_repair.tcl with OT_HOLD_TWOSCENE=1."""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PL = "/OpenROAD-flow-scripts/flow/platforms/asap7"
N_INV = 60


def netlist():
    L = ["module bench (clk, d, qa, qb);", " input clk, d; output qa, qb;", " wire qa_n, qb_n, qb_d;"]
    L += [" wire c%d;" % i for i in range(N_INV + 1)]
    L += [" DFFHQNx1_ASAP7_75t_R lA (.CLK(clk), .D(d), .QN(qa_n));",
          " DFFHQNx1_ASAP7_75t_R lB (.CLK(clk), .D(d), .QN(qb_n));",
          " DFFHQNx1_ASAP7_75t_R cA (.CLK(clk), .D(qa_n), .QN(qa));",
          " assign c0 = qb_n;"]
    for i in range(N_INV):
        L.append(" INVx1_ASAP7_75t_R i%d (.A(c%d), .Y(c%d));" % (i, i, i + 1))
    L += [" AND2x2_ASAP7_75t_R g (.A(qb_n), .B(c%d), .Y(qb_d));" % N_INV,
          " DFFHQNx1_ASAP7_75t_R cB (.CLK(clk), .D(qb_d), .QN(qb));", "endmodule", ""]
    return "\n".join(L)


CONFIG = """export PLATFORM = asap7
export DESIGN_NAME = bench
export VERILOG_FILES = /work/bench.v
export SDC_FILE = /work/constraint.sdc
export CORNER = TC
export TC_LIB_FILES = $(wildcard %s/lib/NLDM/asap7sc7p5t_*_RVT_TT_nldm_*.lib*)
export BC_LIB_FILES = $(wildcard %s/lib/NLDM/asap7sc7p5t_*_RVT_FF_nldm_*.lib*)
""" % (PL, PL)
SDC = """create_clock -name clk -period %d [get_ports clk]
create_clock -name vclk -period %d
set_input_delay 0 -clock vclk [get_ports d]
set_output_delay 0 -clock vclk [get_ports {qa qb}]
set_clock_uncertainty -hold 100 [get_clocks clk]
""" % ((int(os.environ.get("BENCH_PERIOD", "520")),) * 2)
STUB = "proc ot_grt_pg_replay_begin {d} {}\nproc ot_grt_pg_replay_end {} {}\n"
PREP = """
foreach c {TT} { foreach f [glob %(pl)s/lib/NLDM/asap7sc7p5t_*_RVT_TT_nldm_*.lib*] { read_liberty $f } }
read_lef %(pl)s/lef/asap7_tech_1x_201209.lef
read_lef %(pl)s/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_verilog /work/bench.v
link_design bench
initialize_floorplan -die_area {0 0 40 40} -core_area {1 1 39 39} -site asap7sc7p5t
source %(pl)s/openRoad/make_tracks.tcl
source %(pl)s/setRC.tcl
place_pins -hor_layers M4 -ver_layers M5
global_placement -skip_io -density 0.3
detailed_placement
read_sdc /work/constraint.sdc
estimate_parasitics -placement
set_routing_layers -signal M2-M7 -clock M2-M7
global_route -allow_congestion
write_db /work/bench.odb
"""
# OLD: FF-only session, hold repair only (the setup scene is the FF one), written; then TT measure in a fresh session
OLDRUN = """
foreach f [glob %(pl)s/lib/NLDM/asap7sc7p5t_*_RVT_FF_nldm_*.lib*] { read_liberty $f }
read_db /work/bench.odb
read_sdc /work/constraint.sdc
source %(pl)s/setRC.tcl
estimate_parasitics -global_routing
repair_timing -hold -hold_margin 0 -setup_margin 0 -verbose
write_db /work/old.odb
"""
MEAS = """
foreach f [glob %(pl)s/lib/NLDM/asap7sc7p5t_*_RVT_%(c)s_nldm_*.lib*] { read_liberty $f }
read_db %(odb)s
read_sdc /work/constraint.sdc
source %(pl)s/setRC.tcl
estimate_parasitics -global_routing
puts "BENCH_BUF %(tag)s [llength [get_cells -quiet *hold*]] [llength [get_cells *]]"
foreach e {cA cB} { puts "BENCH_OTHER %(tag)s $e [get_property [get_pins $e/D] slack_%(oth)s]" }
foreach e {cA cB} { puts "BENCH_SLACK %(tag)s $e %(c)s [get_property [get_pins $e/D] slack_%(mm)s]" }
puts "BENCH_WNS %(tag)s %(c)s %(mm)s [sta::worst_slack -%(mm)s] [sta::total_negative_slack -%(mm)s]"
"""


def sh(img, work, tcl, env=None, name="x"):
    f = Path(work) / (name + ".tcl"); f.write_text(tcl)
    e = " ".join("-e %s=%s" % kv for kv in (env or {}).items())
    r = subprocess.run(["bash", "-c", "docker run --rm -v %s:/work %s %s bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /work/%s.tcl' 2>&1" % (work, e, os.environ.get("BENCH_IMAGE", "openroad/orfs:asap7lock"), name)], capture_output=True, text=True)
    (Path(work) / (name + ".log")).write_text(r.stdout)
    return r.stdout


def main():
    w = Path(sys.argv[1]).resolve(); w.mkdir(parents=True, exist_ok=True)
    (w / "bench.v").write_text(netlist()); (w / "config.mk").write_text(CONFIG); (w / "constraint.sdc").write_text(SDC)
    (w / "grt_pg_replay.tcl").write_text(STUB)
    shutil.copy(HERE / "tt_setup_repair.tcl", w / "tt_setup_repair.tcl")
    P = {"pl": PL}
    sh(None, w, PREP % P, name="prep")
    if not (w / "bench.odb").exists(): print((w / "prep.log").read_text()[-3000:]); sys.exit("prep failed")
    sh(None, w, OLDRUN % P, name="old")
    new_env = {"ODB": "/work/bench.odb", "OUT": "/work/new.odb", "OT_HOLD_TWOSCENE": "1", "OT_TT_SETUP_RC": "grt", "OT_CTS_MULTISCENE_HOLD_MARGIN": "0"}
    new_log = sh(None, w, "source /work/tt_setup_repair.tcl\n", env=new_env, name="new")
    out = {}
    for tag, odb, c, mm in (("before_tt", "/work/bench.odb", "TT", "max"), ("old_tt", "/work/old.odb", "TT", "max"), ("new_tt", "/work/new.odb", "TT", "max"),
                            ("before_ff", "/work/bench.odb", "FF", "min"), ("old_ff", "/work/old.odb", "FF", "min"), ("new_ff", "/work/new.odb", "FF", "min")):
        if not (w / odb[6:]).exists(): print("MISSING", odb); continue
        out[tag] = sh(None, w, MEAS % {"pl": PL, "odb": odb, "c": c, "mm": mm, "oth": "min" if mm == "max" else "max", "tag": tag}, name="m_" + tag)
    for k, v in out.items():
        print("\n".join(l for l in v.splitlines() if l.startswith("BENCH_")))
    print("\n".join(l for l in new_log.splitlines() if "OT_HOLD2" in l or "OT_CTS_MULTISCENE" in l))
    v = {}
    for t in out.values():
        for l in t.splitlines():
            m = re.match(r"BENCH_SLACK (\S+) (\S+) (\S+) (\S+)", l)
            if m: v[(m.group(1), m.group(2))] = float(m.group(4))
    ok = True
    def chk(name, cond):
        nonlocal ok
        print("BENCH_CHECK %s %s" % (name, "PASS" if cond else "FAIL")); ok &= bool(cond)
    chk("old FF-only session buffers cB and loses TT setup on it", v[("old_tt", "cB")] < v[("before_tt", "cB")] - 5)
    chk("new two-scene leaves the negative-setup endpoint cB alone (TT setup within 0.5 ps)", v[("new_tt", "cB")] >= v[("before_tt", "cB")] - 0.5)
    chk("new two-scene still repairs hold on cA (slack gain > 20 ps)", v[("new_ff", "cA")] > v[("before_ff", "cA")] + 20)
    chk("new cB hold untouched (no buffer on a negative-setup endpoint)", abs(v[("new_ff", "cB")] - v[("before_ff", "cB")]) < 0.5)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
