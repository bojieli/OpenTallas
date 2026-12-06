"""Measure rise/fall differential delay on every output of one immutable built tree."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("tree", type=Path)
p.add_argument("out", type=Path)
a = p.parse_args()
a.out.mkdir(exist_ok=True)
tree = a.tree.resolve()
out = a.out.resolve()
cells, spef = tree/"ctree.v", tree/"ctree.spef"
def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        while b := f.read(1 << 20):
            h.update(b)
    return h.hexdigest()
summary = {"tree_sha256":sha(cells), "spef_sha256":sha(spef), "root_period_ps":833,
           "corner":{}}
libdir = Path.home()/".cache/opentallas/asap7_nldm"
for corner in ("FF", "TT"):
    lib = next(libdir.glob(f"*INVBUF_RVT_{corner}_nldm*.lib.gz"))
    tcl = out/f"{corner}.tcl"
    table = out/f"{corner}.tsv"
    tcl.write_text(f"""read_liberty {lib}
read_verilog {cells}
link_design die_ctree
read_spef {spef}
create_clock -name reference -period 833
set_input_delay 0 -clock reference [get_ports root]
set_input_transition 20 [get_ports root]
set_load 3 [all_outputs]
set_output_delay 0 -clock reference [all_outputs]
set f [open {table} w]
set _ [sta::worst_slack_cmd max]
set _ [sta::worst_slack_cmd min]
foreach p [all_outputs] {{
  set late [expr {{[get_property $p slack_max_rise] - [get_property $p slack_max_fall]}}]
  set early [expr {{[get_property $p slack_min_fall] - [get_property $p slack_min_rise]}}]
  puts $f "[get_full_name $p] $late $early"
}}
close $f
puts PULSE_CHECK_DONE
""")
    log=out/f"{corner}.log"
    with log.open("w") as f:
        subprocess.run([str(Path.home()/".local/opentallas-tools/bin/sta"),"-exit",str(tcl)],stdout=f,stderr=subprocess.STDOUT,check=True)
    if "PULSE_CHECK_DONE" not in log.read_text() or "Error:" in log.read_text():
        raise ValueError(str(log))
    data = [line.split() for line in table.read_text().splitlines()]
    if not data or len({r[0] for r in data}) != len(data):
        raise ValueError("empty or duplicate output rows")
    st = {"outputs": len(data), "lib_sha256":sha(lib)}
    for index, edge in ((1,"late"),(2,"early")):
        diffs = [float(row[index]) for row in data]
        st[edge] = dict(min_fall_minus_rise_ps=min(diffs), max_fall_minus_rise_ps=max(diffs),
                        nonpositive_low_pulses=sum(d>=416.5 for d in diffs),
                        nonpositive_high_pulses=sum(d<=-416.5 for d in diffs),
                        min_low_ps=416.5-max(diffs), min_high_ps=416.5+min(diffs))
    summary["corner"][corner]=st
    print(corner,st,flush=True)
(out/"pulse.json").write_text(json.dumps(summary,indent=2)+"\n")
