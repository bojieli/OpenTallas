# CODEX-R 12-05 (serdes capture-skew ECO "arm4"), packaged verbatim by SERDES-ECO 12-06; see run.py.
"""Replay the routed signoff scene to capture both pins and cell kinds."""
import os
import json
from pathlib import Path
import subprocess
import sys

kit = Path(sys.argv[1]).resolve()
corner = sys.argv[2]
mode = {"tt": "max", "ff": "min"}[corner]
source = kit / "signoff" / corner
out = Path(sys.argv[3]).resolve() / ("census_" + corner)
out.mkdir(exist_ok=True)
if len(sys.argv) > 4:
    base = Path(sys.argv[4]).resolve()
else:
    base, = (kit / "run/results/asap7").glob("*/base")
session = (source / "session.tcl").read_text().split('puts "SO_PATH_BEGIN STD_MIN"')[0]
if sys.argv[5:] == ["--predict"]:
    # The original SPEF is omitted on every ripped or newly created net.
    # This is an estimate for an in-progress route, never a signoff scene.
    session = session.replace("read_db /base/6_final.odb", "read_db /base/placed.odb")
    session = session.replace("read_spef /base/6_final.spef", "")
    session = session.replace("set_propagated_clock [all_clocks]", """set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
estimate_parasitics -placement
read_spef /base/retained.spef""", 1)
libs = json.loads((source / "libraries.json").read_text())["libraries"]
lib_tcl = []
for lib in libs:
    path = lib["path"]
    lib_tcl.append(f'if {{[lindex [exec sha256sum {{{path}}}] 0] ne "{lib["sha256"]}"}} {{error "library hash mismatch: {path}"}}')
    lib_tcl.append(f"read_liberty {{{path}}}")
session = session.replace(f"ot_lib_load {corner.upper()} /out/libraries.json", "\n".join(lib_tcl))
session += """
proc describe_pin {pin} {
    if {[sta::object_type $pin] eq "Port" || [llength [get_ports -quiet [list [get_full_name $pin]]]]} {return port}
    set cell [get_cells -of_objects $pin]
    return [get_property $cell ref_name]
}
proc write_paths {name paths} {
set fp [open "/out/$name.tsv" w]
puts $fp "startpoint\tendpoint\tstart_master\tend_master\tslack_ps"
foreach path $paths {
    set s [get_property $path startpoint]
    set e [get_property $path endpoint]
    puts $fp [join [list [get_full_name $s] [get_full_name $e] [describe_pin $s] [describe_pin $e] [get_property $path slack]] "\t"]
}
close $fp
}
write_paths top100 [lrange [find_timing_paths -path_delay MODE -group_path_count 100 -endpoint_path_count 100 -sort_by_slack] 0 99]
write_paths paths [find_timing_paths -path_delay MODE -unique_paths_to_endpoint -group_path_count 1000000 -sort_by_slack]
exit
""".replace("MODE", mode)
(out / "session.tcl").write_text(session)
cmd = ["docker", "run", "--rm", "--user", f"{os.getuid()}:{os.getgid()}"]
for host, target in [(kit, "/work:ro"), (base, "/base:ro"), (source / "sdcdir", "/sdc:ro"), (out, "/out:rw"), (kit / "nomcap", "/nomcap:ro")]:
    cmd.extend(["-v", f"{host}:{target}"])
cmd.extend(["openroad/orfs:asap7lock", "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-threads", "4", "-exit", "/out/session.tcl"])
subprocess.run(cmd, check=True)
