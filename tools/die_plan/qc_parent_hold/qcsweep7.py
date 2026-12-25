#!/usr/bin/env python3
"""DIE-PORT-HOLD: per-INSTANCE re-time of a QC su parent with the REAL die-tree arrivals (DIE-QC arr_TT.txt, TT, late) on every clk* port:
new source latency of port p (early and late alike) = SDC value + (tree_rel_p - sdc_rel_p), rel = value minus the median clk_t* late value of the same set.
usage: qcsweep7.py UNIT MODULE LANES INSTANCES(comma, e.g. sl_W5_su_l0,sl_W3_su_l0)"""
import sys,re,subprocess,os,time,statistics,collections
B="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD"
U,M,LANES,INSTS=sys.argv[1:5]
V=f"{B}/qcviews/{U}"; O=f"{B}/qcout/sweep7_{U}"; os.makedirs(O,exist_ok=True)
sys.path.insert(0,B+"/tools/die_plan"); import die_sta
t0=time.time()
subprocess.run(f"zstd -dc {V}/6_final.spef.zst > {O}/6_final.spef",shell=True,check=True)
libs=die_sta.corner_libs("FF",None,[])+[f"{B}/qcviews/lanelibs/qfd_qc_su_lane_w_l{n}_ff.lib" for n in LANES.split(",")]
sdc=open(f"{V}/6_final.sdc").read()
lat=collections.defaultdict(dict)
for m in re.finditer(r"set_clock_latency -source (?:-(early|late) )?(-?[\d.]+)\s+-clock \[get_clocks \{clk\}\] \[get_ports \{(clk[_a-z0-9]*)\}\]",sdc):
    lat[m.group(3)][m.group(1) or "both"]=float(m.group(2))
def late(d): return d.get("late",d.get("both"))
smed=statistics.median([late(v) for k,v in lat.items() if k.startswith("clk_t")])
arr=collections.defaultdict(dict)
for l in open(B+"/headdie/arr_TT.txt"):
    if not l.startswith("T "): continue
    f=l.split(); m=re.match(r"t_(sl_[WE]\d_su_l\d)__(clk\w*)",f[1])
    if m: arr[m.group(1)][m.group(2)]=float(f[2])
T=[f"read_liberty {l}" for l in libs]+[f"read_verilog {V}/6_final.v",f"link_design {M}",f"read_spef {O}/6_final.spef",f"source {V}/6_final.sdc","set_propagated_clock [all_clocks]",
"set cores [get_cells {u_bound.u_lane*}]","set pins {}",
"foreach c $cores { foreach p [get_pins [get_full_name $c]/*] { if {[get_property $p direction] == \"input\"} { lappend pins $p } } }"]
rep=[]
for inst in INSTS.split(","):
    a=arr[inst]; tmed=statistics.median([v for k,v in a.items() if k.startswith("clk_t")])
    nmiss=0; shifts={}
    for p,v in sorted(lat.items()):
        if p in a: sh=(a[p]-tmed)-(late(v)-smed)
        else: sh=0.0; nmiss+=1
        shifts[p]=sh
        for k,val in v.items():
            kk="" if k=="both" else f"-{k} "
            T.append(f"set_clock_latency -source {kk}{val+sh:.4f} -clock [get_clocks {{clk}}] [get_ports {{{p}}}]")
    rep.append(f"{inst} ports {len(lat)} missing_in_tree {nmiss} shifts_c0..c3 {[round(shifts.get(f'clk_c{n}',0),1) for n in range(4)]} clk_t_shift_range {round(min(s for p,s in shifts.items() if p.startswith('clk_t')),1)}..{round(max(s for p,s in shifts.items() if p.startswith('clk_t')),1)}")
    T.append(f"puts STEP_{inst}")
    T.append(f"report_checks -path_delay min -to $pins -format end -group_path_count 1 > {O}/h_to_{inst}.rpt")
    T.append(f"report_checks -path_delay max -to $pins -format end -group_path_count 1 > {O}/s_to_{inst}.rpt")
    T.append(f"report_checks -path_delay min -from [get_cells u_bound.u_lane*] -format end -group_path_count 1 > {O}/h_from_{inst}.rpt")
    T.append(f"report_checks -path_delay max -from [get_cells u_bound.u_lane*] -format end -group_path_count 1 > {O}/s_from_{inst}.rpt")
    T.append(f"report_checks -path_delay min -to $pins -slack_max 0 -format end -group_path_count 100000 -endpoint_path_count 1 > {O}/neg_to_{inst}.rpt")
T.append("puts DONE")
open(f"{O}/run.tcl","w").write("\n".join(T)+"\n")
with open(f"{O}/sta.log","w") as lf:
    r=subprocess.run(["/usr/bin/time","-v",os.path.expanduser("~/.local/opentallas-tools/bin/sta"),"-no_splash","-threads","8","-exit",f"{O}/run.tcl"],stdout=lf,stderr=open(f"{O}/time.log","w"))
os.remove(f"{O}/6_final.spef")
open(f"{O}/run.log","w").write("\n".join(rep)+f"\nSTA rc={r.returncode} total {time.time()-t0:.0f}s\nEND\n")
