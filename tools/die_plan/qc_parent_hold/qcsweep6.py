#!/usr/bin/env python3
"""DIE-PORT-HOLD: lane-clock offset sweep. The record's own SDC already carries per-port source latencies on clk_c0..3
(set_clock_latency -source -early/-late ... -clock clk [get_ports clk_cN]); step k re-issues those four lines with + off ps added to both.
usage: qcsweep4.py UNIT MODULE LANES COMBOS (comma list of l0/l1/l2/l3 offsets in ps)"""
import sys,re,subprocess,os,time
B="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD"
U,M,LANES,OFFS=sys.argv[1:5]
V=f"{B}/qcviews/{U}"; O=f"{B}/qcout/sweep6_{U}"; os.makedirs(O,exist_ok=True)
sys.path.insert(0,B+"/tools/die_plan"); import die_sta
t0=time.time()
subprocess.run(f"zstd -dc {V}/6_final.spef.zst > {O}/6_final.spef",shell=True,check=True)
libs=die_sta.corner_libs("FF",None,[])+[f"{B}/qcviews/lanelibs/qfd_qc_su_lane_w_l{n}_ff.lib" for n in LANES.split(",")]
sdc=open(f"{V}/6_final.sdc").read()
lat={}
for m in re.finditer(r"set_clock_latency -source (?:-(early|late) )?(-?[\d.]+)\s+-clock \[get_clocks \{clk\}\] \[get_ports \{(clk_c\d)\}\]",sdc):
    lat[(m.group(3),m.group(1) or '')]=float(m.group(2))
assert len(lat) in (4,8),lat
T=[f"read_liberty {l}" for l in libs]+[f"read_verilog {V}/6_final.v",f"link_design {M}",f"read_spef {O}/6_final.spef",f"source {V}/6_final.sdc","set_propagated_clock [all_clocks]",
"set cores [get_cells {u_bound.u_lane*}]","set pins {}",
"foreach c $cores { foreach p [get_pins [get_full_name $c]/*] { if {[get_property $p direction] == \"input\"} { lappend pins $p } } }"]
for combo in OFFS.split(","):
    offs=[float(x) for x in combo.split("/")]
    o=combo.replace("/","_").replace("-","m")
    for (p,k),v in sorted(lat.items()):
        T.append(f"set_clock_latency -source {("-"+k) if k else ""} {v+offs[int(p[-1])]:.4f} -clock [get_clocks {{clk}}] [get_ports {{{p}}}]")
    T.append(f"puts STEP_{o}")
    T.append(f"report_checks -path_delay min -to $pins -format end -group_path_count 1 > {O}/h_to_{o}.rpt")
    T.append(f"report_checks -path_delay max -to $pins -format end -group_path_count 1 > {O}/s_to_{o}.rpt")
    T.append(f"report_checks -path_delay min -from [get_cells u_bound.u_lane*] -format end -group_path_count 1 > {O}/h_from_{o}.rpt")
    T.append(f"report_checks -path_delay max -from [get_cells u_bound.u_lane*] -format end -group_path_count 1 > {O}/s_from_{o}.rpt")
T.append("puts DONE")
open(f"{O}/run.tcl","w").write("\n".join(T)+"\n")
with open(f"{O}/sta.log","w") as lf:
    r=subprocess.run(["/usr/bin/time","-v",os.path.expanduser("~/.local/opentallas-tools/bin/sta"),"-no_splash","-threads","8","-exit",f"{O}/run.tcl"],stdout=lf,stderr=open(f"{O}/time.log","w"))
os.remove(f"{O}/6_final.spef")
open(f"{O}/run.log","w").write(f"base latencies {lat}\nSTA rc={r.returncode} total {time.time()-t0:.0f}s\nEND\n")
