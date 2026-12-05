import ast
import json
import os
import re
import subprocess
from pathlib import Path

kit = Path(Path("paths").read_text().splitlines()[1])
sdc = json.loads((kit / "sdc_lint.json").read_text())
assert sdc["period_ps"] == 833
bound = sdc["insertion_ff_ps"]
base, = kit.glob("run/results/asap7/*/base")
out = Path("bound_ff").resolve()
out.mkdir(exist_ok=True)
t = (kit / "signoff/ff/session.tcl").read_text().split("so_timing STD\n")[0]
code = ast.parse((kit / "signoff.py").read_text())
mode, = [ast.literal_eval(n.value) for n in code.body if isinstance(n, ast.Assign) and any(isinstance(a,ast.Name) and a.id=="FF_BOUND_TCL" for a in n.targets)]
a = t.index("set so_reference_ok 1\n") + len("set so_reference_ok 1\n")
b = t.index("if {[llength $so_vclk] == 1 && $so_reference_ok}", a)
t = t[:a] + mode.replace("@FF_BOUND@",str(bound)) + t[b:] + "so_timing STD\n"
t += "puts BOUNDARY_ONLY\nreport_checks -from $so_din -path_delay min -format full_clock_expanded -digits 3\nputs ALL_PATHS\nreport_checks -path_delay min -format full_clock_expanded -digits 3\n"
anchor = "read_sdc /sdc/core_taps_ff.sdc"
s = (kit / "signoff/ff/sdcdir/core_taps_ff.sdc").read_text()
values = re.findall(r"set_clock_latency -source( -early)? -clock clk ([-.\d]+) \[get_ports clk_c2\]",s)
assert len(values)==2 and t.count(anchor)==1
for d in (0,290):
    lines = [anchor]+[f"set_clock_latency -source{edge} -clock clk {float(v)-d:.4f} [get_ports clk_c2]" for edge,v in values]
    (out/"probe.tcl").write_text(t.replace(anchor,"\n".join(lines)))
    cmd=["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}","-e","OT_NOMCAP_DIR=/nomcap"]
    for p,dst,access in [(kit,"/work","ro"),(base,"/base","ro"),(kit/"signoff/ff/sdcdir","/sdc","ro"),(kit/"nomcap","/nomcap","ro"),(out,"/out","rw")]:
        cmd.extend(["-v",f"{p}:{dst}:{access}"])
    cmd.extend(["openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-threads","4","-no_init","-exit","/out/probe.tcl"])
    with (out/f"advance-{d}.log").open("w") as f:
        subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
