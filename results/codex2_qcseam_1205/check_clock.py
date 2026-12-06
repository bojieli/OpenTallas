"""Check pruned vs full die tree under equal output loads, for both edge polarities."""
import json
from pathlib import Path
import re
import subprocess
import sys

full, reduced = [Path(s).resolve() for s in sys.argv[1:]]
sta = Path.home() / ".local/opentallas-tools/bin/sta"
taps = re.findall(r"^  output (\w+);$", (reduced / "ctree.v").read_text(), re.M)
results = {}
for corner in ("TT", "FF"):
    values = []
    for variant, tree in (("cut", reduced), ("full", full)):
        lib = next((Path.home() / ".cache/opentallas/asap7_nldm").glob(f"*INVBUF_RVT_{corner}_nldm*.lib.gz"))
        prefix = Path.cwd() / f"{corner}_{variant}"
        script = f"""read_liberty {lib}
read_verilog {tree}/ctree.v
link_design die_ctree
read_spef {tree}/ctree.spef
create_clock -name vclk -period 833
set_input_delay 0 -clock vclk [get_ports root]
set_input_transition 20 [get_ports root]
set_load 3 [all_outputs]
set_output_delay 0 -clock vclk [all_outputs]
set fh [open {prefix}.txt w]
foreach name {{{' '.join(taps)}}} {{
  set p [get_ports $name]
  puts $fh "$name [get_property $p slack_max_rise] [get_property $p slack_min_rise] [get_property $p slack_max_fall] [get_property $p slack_min_fall] [get_property $p slew_max_rise] [get_property $p slew_max_fall]"
}}
close $fh
puts CLOCK_COMPARISON_DONE
"""
        prefix.with_suffix(".tcl").write_text(script)
        with prefix.with_suffix(".log").open("w") as log:
            subprocess.run([str(sta), "-exit", str(prefix.with_suffix(".tcl"))], stdout=log, stderr=subprocess.STDOUT, check=True)
        log = prefix.with_suffix(".log").read_text()
        if "CLOCK_COMPARISON_DONE" not in log or "Error:" in log:
            raise ValueError(f"incomplete analysis in {prefix}.log")
        rows = [line.split() for line in prefix.with_suffix(".txt").read_text().splitlines()]
        if [r[0] for r in rows] != taps:
            raise ValueError("missing taps")
        values.append([[float(v) for v in r[1:]] for r in rows])
    delta = [max(abs(a[i]-b[i]) for a,b in zip(*values)) for i in range(6)]
    results[corner] = dict(taps=len(taps), max_absolute_difference_ps=delta)
    print(corner, results[corner], flush=True)
Path("validation.json").write_text(json.dumps(results, indent=2)+"\n")
if any(max(r["max_absolute_difference_ps"]) > 0.01 for r in results.values()):
    raise SystemExit("clock comparison differs")
