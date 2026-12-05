from pathlib import Path
import os,subprocess
root=Path.cwd(); w=Path(Path("paths").read_text().splitlines()[1]); k,=root.glob("matched/col*"); out=root/"edge_witness"
b,=w.glob("run/results/asap7/*/base")
for c in ("ff","tt"):
    s=(w/"signoff"/c/"session.tcl").read_text().split("read_db /base/6_final.odb")[0]
    s+="""read_db /base/6_final.odb
foreach tap {clk clk_t1 clk_c0 clk_c1 clk_c2} {create_clock -name $tap -period 833 [get_ports $tap]}
set_propagated_clock [all_clocks]
source /family.tcl
ot_cf_refresh
foreach {leaf expected} {u_ha clk_c0 u_hb clk_c1} {
 set q [get_pins u_bound.$leaf/clk]
 set clocks [lmap clk [get_property $q clocks] {get_full_name $clk}]
 set edge [ot_cf_active $q]
 if {$clocks ne $expected || $edge ne "rise"} {error "unexpected $leaf $clocks $edge"}
 puts "CONFIRMED $leaf $clocks $edge"
}
"""
    (out/"check.tcl").write_text(s)
    cmd=["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}","-e","OT_NOMCAP_DIR=/nomcap"]
    for p,d,m in [(w,"/work","ro"),(b,"/base","ro"),(w/"nomcap","/nomcap","ro"),(k/"clock_family.tcl","/family.tcl","ro"),(out,"/out","rw")]:cmd+=["-v",f"{p}:{d}:{m}"]
    cmd+=["openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-threads","2","-no_init","-exit","/out/check.tcl"]
    with (out/(c+".log")).open("w") as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
