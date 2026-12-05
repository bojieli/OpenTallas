import sys,os,subprocess
from pathlib import Path
root=Path.cwd()
kit,=root.glob("matched/col*")
out=root/"pilot_rc"
base,=kit.glob("run/results/asap7/*/base")
src=Path("parent_template/tt/session.tcl").read_text().split("read_db /base/6_final.odb")[0]
src+="""read_db /pilot.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
set_wire_rc -signal -layer M3
set_wire_rc -clock -layer M5
estimate_parasitics -placement -spef_file /out/placed.spef
write_verilog /out/placed.v
puts PLACEMENT_RC_EXPORTED
"""
(out/"emit.tcl").write_text(src)
cmd=["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}","-e","OT_NOMCAP_DIR=/nomcap"]
for a,b,m in [(kit,"/work","ro"),(kit/"nomcap","/nomcap","ro"),(out,"/out","rw"),(root/"probe_boundary/boundary.odb","/pilot.odb","ro")]:
    cmd+=["-v",f"{a}:{b}:{m}"]
cmd+=["openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-threads","6","-no_init","-exit","/out/emit.tcl"]
subprocess.run(cmd,check=True)
