"""Prepare the 2,499 ps clock-detour GRT job from the legalized 833 ps CTS database."""
import os
from pathlib import Path
import shutil
import sys
src, out = map(lambda a: Path(a).resolve(), sys.argv[1:])
out.mkdir(exist_ok=False)
for folder in ("macros", "rtl", "nomcap_libs"):
    shutil.copytree(src/folder, out/folder, copy_function=os.link)
for f in src.iterdir():
    if f.is_file() and f.suffix in (".tcl",".py",".mk",".sh"):
        os.link(f, out/f.name)
rel=Path("run/results/asap7/codex_hgi_bound_crossing/base")
res=out/rel
res.mkdir(parents=True)
os.link(src/rel/"4_cts.odb", res/"4_source.odb")
os.link(src/"clock_hotspots.json",out/"clock_hotspots.json")
sdc=(src/"tree_period_scan/2499.sdc").read_text()+'\nset_propagated_clock [get_clocks {clk fclk_e fclk_t}]\n'
(out/"constraint.sdc").write_text(sdc)
(res/"4_cts.sdc").write_text(sdc)
(res/"clock_period.txt").write_text("2499\n")
run=(src/"run.sh").read_text()
var='"${M[@]}"'
run=run.replace(var+" cts","")
run=run.replace(var+" grt HOLD_SLACK_MARGIN=15",var+" do-5_1_grt HOLD_SLACK_MARGIN=15")
run=run.replace(var+" route",var+" do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc")
assert var+" do-5_1_grt" in run
(out/"route_detour.sh").write_text(run)
