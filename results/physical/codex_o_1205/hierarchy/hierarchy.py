"""Expand the routed sender and both armC instances with actual stitched parasitics."""
import json
import os
import subprocess
import sys
from pathlib import Path

root=Path.cwd()
sys.path.insert(0,"/srv/opentallas-scratch2/claude/rt/5d91c6065e81/tools/die_plan")
import parent_core_hold as ph
D=ph.D
kit=Path(sys.argv[1]).resolve()
name=sys.argv[2]
out=root/name
out.mkdir(exist_ok=True)
parent,=kit.glob("run/results/asap7/*/base")
front=root/"front_extracted"
wing=Path(Path("paths").read_text().splitlines()[1])
wbase,=wing.glob("run/results/asap7/*/base")
pv=parent/"6_final.v"
pspf=parent/"6_final.spef"
if len(sys.argv)>3:
    parent=Path(sys.argv[3]).resolve()
    pv=parent/"placed.v"
    pspf=parent/"placed.spef"
top=D.module_of(pv)
nl=D.read_verilog(pv)[top]
expanded={}
for m,i,_ in nl.insts:
    if m not in ("dsfd_bf_front_roots",wing.name):continue
    if m==wing.name and i not in ("u_bound.u_u_e13e.u_view","u_bound.u_u_e13w.u_view"):
        raise ValueError("unexpected wing "+i)
    if m=="dsfd_bf_front_roots" and i!="u_bound.u_u_e13":raise ValueError("unexpected sender "+i)
    expanded[i]=dict(module=m,base=str(front if m=="dsfd_bf_front_roots" else wbase))
assert len(expanded)==(1 if name=="hier_old" else 3),expanded
print("EXPANDED",expanded,flush=True)
dirs={v["module"]:D.port_dirs(Path(v["base"])/"6_final.v") for v in expanded.values()}
ps={i:str(Path(v["base"])/"6_final.spef") for i,v in expanded.items()}
seams,cores,pcore,stats=D.write_stitch(nl,dirs,ps,out/"stitch",die_spef=pspf)
assert seams and stats["merged_die_nets"]>1550,stats
(out/"stitch.json").write_text(json.dumps(stats,indent=1))
st=dict(core=cores,parent=pcore,seams=str(seams))
for c in ("ff","tt"):
    tpl=(root/"parent_template"/c/"session.tcl").read_text()
    session=ph.make_session(c.upper(),parent,top,expanded,st,"/work/constraint.sdc","dummy","dummy",{},out).split("read_sdc {")[0]
    session=session.replace(str(parent/"6_final.v"),str(pv))
    session+="\n"+"\n".join(line for line in tpl.splitlines() if line.startswith(("proc so {","proc so_ps {")))+"\n"
    session+=tpl[tpl.index("read_sdc /sdc/golden.sdc"):tpl.index("so_timing STD\n")+len("so_timing STD\n")].replace("/sdc/golden.sdc","/work/constraint.sdc").replace("/sdc/core_taps_ff.sdc","/work/core_taps_ff.sdc")
    session+=r"""
foreach side {e w} {
 set prefix [format {u_bound.u_u_e13%s.u_view} $side]
 set target [get_cells -quiet "$prefix/u_bound.u_c"]
 if {![llength $target]} {set target [get_cells -quiet "$prefix.u_c"]}
 if {[llength $target]!=1} {error "missing receiver core $prefix"}
 set dest {};set reset {}
 foreach p [get_pins -of_objects $target] {
  set n [get_full_name $p]
  if {[regexp {/(ze_d|issue|a_ctr|i1_v|i1_b[kf]|i1_t|i2x_[qe][01]|so_row|so_idx|so_n)(\[|$)} $n]} {lappend dest $p}
  if {[regexp {/rst_n_pin(\[|$)} $n]} {lappend reset $p}
 }
 if {[llength $dest]!=776 || [llength $reset]!=1} {error "$side incomplete receiver pin counts: [llength $dest] [llength $reset]"}
 foreach mode {min max} {
   puts "PHYSICAL_SEAM $side $mode DATA"
   report_checks -to $dest -path_delay $mode -format full_clock_expanded -digits 3
   puts "PHYSICAL_SEAM $side $mode RESET"
   report_checks -to $reset -path_delay $mode -format full_clock_expanded -digits 3
 }
}
foreach d {min max} {
 puts "WHOLE_COLUMN $d"
 report_checks -path_delay $d -format full_clock_expanded -digits 3
}
puts HIERARCHY_COMPLETE
"""
    if len(sys.argv)>3:session=session.replace("so PARASITICS spef","so PARASITICS parent_placement_child_extracted")
    script=out/(c+".tcl");script.write_text(session)
    mounts={str(out):str(out),str(kit):"/work",str(parent):str(parent),str(kit/"nomcap"):"/nomcap"}
    for v in expanded.values(): mounts[v["base"]]=v["base"]
    cmd=["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}","-e","OT_NOMCAP_DIR=/nomcap"]
    for a,b in mounts.items():cmd+=["-v",f"{a}:{b}:"+("rw" if a==str(out) else "ro")]
    cmd+=["openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/sta","-no_splash","-exit",str(script)]
    with (out/f"{c}.log").open("w") as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
    log=(out/f"{c}.log").read_text();assert "HIERARCHY_COMPLETE" in log and "Error:" not in log
