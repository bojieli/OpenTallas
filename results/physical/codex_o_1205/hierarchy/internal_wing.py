"""Time the three extracted armC cores with the early/late arrivals measured on the parent macro pins."""
import re
import sys
import subprocess
import os
from pathlib import Path

corner, taps, name = sys.argv[1:]
wing = Path(Path("paths").read_text().splitlines()[1])
base, = wing.glob("run/results/asap7/*/base")
corner_dir = wing/"signoff"/corner
out=Path(name).resolve()/corner
out.mkdir(parents=True,exist_ok=True)
vals={}
for row in (Path(taps)/corner/"clock_arrivals.tsv").read_text().splitlines():
    side,port,timing,edge,data=row.split("\t")
    m=re.fullmatch(r"\{([-\d.]+) \{[^{}]+\}\}",data)
    assert m and "(clock prop)" in data, row
    vals[side,port,timing,edge]=float(m[1])
assert len(vals)==48//2
t=(corner_dir/"session.tcl").read_text()
t=t[:t.index("so_timing SDC\n")]
cmd=["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}","-e","OT_NOMCAP_DIR=/nomcap"]
for source,target,mode in [(wing,"/work","ro"),(base,"/base","ro"),(corner_dir/"sdcdir","/sdc","ro"),(wing/"nomcap","/nomcap","ro"),(out,"/out","rw")]:
    cmd+=["-v",f"{source}:{target}:{mode}"]
cmd+=["openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-threads","4","-no_init","-exit","/out/taps.tcl"]
for side in ["e","w"]:
    measures=[]
    for (s,p,mode,edge),v in vals.items():
        if s!=side: continue
        which={"min":"early","max":"late"}[mode]
        measures.append(f"set_clock_latency -source -{which} -{edge} -clock clk {v:.6f} [get_ports {p}]")
    script=t+"\n"+"\n".join(measures)+"\n"
    script+="""
set cores [get_cells {u_bound.u_c u_bound.u_ha u_bound.u_hb}]
foreach d {min max} {
 puts "INTERNAL $d"
 report_checks -from $cores -to $cores -path_delay $d -format full_clock_expanded -digits 3
}
"""
    (out/"taps.tcl").write_text(script)
    with (out/f"{side}.log").open("w") as logfile:
        subprocess.run(cmd,stdout=logfile,stderr=subprocess.STDOUT,check=True)
