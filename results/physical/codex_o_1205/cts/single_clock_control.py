import sys,os,subprocess
from pathlib import Path
root=Path.cwd()
kit,=root.glob("matched/col*")
out=root/"cts_ctrl"
base,=kit.glob("run/results/asap7/*/base")
src=Path("parent_template/tt/session.tcl").read_text().split("read_db /base/6_final.odb")[0]
src+="""read_db /pilot.odb
set bb [ord::get_db_block]
set bf [$bb findInst codex_io_e_launch_clock]
set srcnet [[$bf findITerm A] getNet]
set outnet [[$bf findITerm Y] getNet]
set front [$bb findInst u_bound.u_u_e13]
set it [$front findITerm io_e]
if {[$it getNet] ne $outnet || [llength [$outnet getITerms]] != 2 || [llength [$outnet getBTerms]]} {error "clock topology differs"}
set protection [$srcnet isDoNotTouch]
$srcnet setDoNotTouch 0
$outnet setDoNotTouch 0
$bf setDoNotTouch 0
$it disconnect
$it connect $srcnet
odb::dbInst_destroy $bf
odb::dbNet_destroy $outnet
$srcnet setDoNotTouch $protection
puts "SINGLE_CLOCK_CONTROL direct [$srcnet getName] -> [$front getName]/io_e"

read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
set_wire_rc -signal -layer M3
set_wire_rc -clock -layer M5
estimate_parasitics -placement -spef_file /out/placed.spef
write_verilog /out/placed.v
source /out/seam_topology.tcl
puts PLACEMENT_RC_EXPORTED
"""
(out/"emit.tcl").write_text(src)
cmd=["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}","-e","OT_NOMCAP_DIR=/nomcap"]
for a,b,m in [(kit,"/work","ro"),(kit/"nomcap","/nomcap","ro"),(out,"/out","rw"),(base/"4_1_cts.odb","/pilot.odb","ro")]:
    cmd+=["-v",f"{a}:{b}:{m}"]
cmd+=["openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-threads","6","-no_init","-exit","/out/emit.tcl"]
subprocess.run(cmd,check=True)
