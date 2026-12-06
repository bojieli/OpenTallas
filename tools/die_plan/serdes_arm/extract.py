# CODEX-R 12-05 (serdes capture-skew ECO "arm4"), packaged verbatim by SERDES-ECO 12-06; see run.py.
"""Export an edited route and extract its SPEF using the seed's ASAP7 finish settings."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

kit, out = (Path(v).resolve() for v in sys.argv[1:3])
log, = (kit/"run/logs/asap7").glob("*/base/5_3_fillcell.log")
fill = re.search(r'^filler_placement "([^"]+)"', log.read_text(), re.M).group(1)
assert all(re.fullmatch(r"[A-Za-z0-9_]+", cell) for cell in fill.split())
libfiles = json.loads((kit/"seed_signoff/libraries.json").read_text())["libraries"]
cmds = [f'read_liberty {{{lib["path"]}}}' for lib in libfiles] + [
    "cd /out",
    "read_db /out/5_2_route.odb",
    "filler_placement {" + fill + "}",
    "source /work/pg_connect.tcl",
    "ot_pg_connect_all codex_r_finish",
    "ot_pg_require_bound codex_r_finish",
    "source /work/output_net_identity.tcl",
    "set renamed [ot_output_net_identity]",
    "set ant [check_antennas]",
    'set f [open /out/final_bind.antenna.json w]',
    'puts $f [format {{"renamed": %d, "antenna_nets": %d}} $renamed $ant]',
    "close $f",
    "write_db /out/6_final.odb",
    "write_def /out/6_final.def",
    "set ::env(REPORTS_DIR) /out",
    "source /OpenROAD-flow-scripts/flow/scripts/util.tcl",
    "write_verilog /out/6_final.v -remove_cells [find_physical_only_masters]",
    "define_process_corner -ext_model_index 0 X",
    "extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules",
    "write_spef /out/6_final.spef",
]
(out/"finish.tcl").write_text("\n".join(cmds)+"\n")
subprocess.run(["docker","run","--rm","--network","none","-u",f"{os.getuid()}:{os.getgid()}","-v",f"{kit}:/work:ro","-v",f"{out}:/out","openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-no_init","-threads","8","-exit","/out/finish.tcl"],check=True)
