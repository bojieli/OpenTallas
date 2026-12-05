"""Create a capture-clock and capture-data ECO for the breg_b routed seed."""
import csv
import json
import math
from pathlib import Path
import sys

kit, out, src = map(Path, sys.argv[1:4])
hb = "HB4xp67_ASAP7_75t_R"
buf = "BUFx4_ASAP7_75t_R"
tt = {}
for r in csv.DictReader((kit/"signoff/tt/ep_tt.tsv").open(), delimiter="\t"):
    pin = r["endpoint"]
    slack = float(r["tt_setup_slack_ps"])
    tt[pin] = min(tt.get(pin,slack),slack)
lines = []
for pin, slack in tt.items():
    if slack < -42:
        inst, _ = pin.rsplit("/",1)
        deficit = -28 - slack
        ladder = [(20,[buf]),(42,[buf,buf]),(65,[hb]),(86,[hb,buf]),(107,[hb,buf,buf]),(130,[hb,hb])]
        cells = next(c for delay,c in ladder if delay >= deficit)
        lines.append("\t".join(["CK",inst,"CLK",",".join(cells)]))
ff = {}
for r in csv.DictReader((kit/"signoff/ff/ep_ff.tsv").open(), delimiter="\t"):
    pin = r["endpoint"]
    slack = float(r["ff_hold_slack_ps"])
    ff[pin] = min(ff.get(pin,slack),slack)
for pin, slack in ff.items():
    inst,term = pin.rsplit("/",1)
    assert term == "D"
    count = math.ceil((10-slack)/29.8)
    lines.append("\t".join(["D",inst,term,",".join([hb]*count)]))
(out/"plan.tsv").write_text("\n".join(lines)+"\n")
base, = (kit/"run/results/asap7").glob("*/base")
taps = json.loads((base/"ot_clock_taps.json").read_text())["sinks"]
(out/"taps.txt").write_text("\n".join(sorted(taps))+"\n")
tcl = (src/"capskew_eco_insert.tcl").read_text()
old='if {[llength [$net getBTerms]] || [$net getSigType] ne "SIGNAL"}'
assert tcl.count(old) == 1
# The port remains on the original net. Only the D sink moves to a buffered
# branch. Restrict this case to input ports and verify the capture direction.
tcl=tcl.replace(old,'''foreach bt [$net getBTerms] {
      if {[$bt getIoType] ne "INPUT"} {error "non-input boundary on data ECO: [$bt getName]"}
    }
    if {$pin ne "D" || ![$it isInputSignal] || [$net getSigType] ne "SIGNAL"}''')
start=tcl.index("proc ot_cs_inst")
end=tcl.index("set rows {};",start)
tcl=tcl[:start]+r'''set lookup {}
foreach i [$blk getInsts] {
    set name [regsub -all {\\([][/])} [$i getName] {\1}]
    if {[dict exists $lookup $name]} {dict set lookup $name ambiguous} else {dict set lookup $name $i}
}
proc ot_cs_inst {blk name} {
    if {![dict exists $::lookup $name]} {return NULL}
    set i [dict get $::lookup $name]
    if {$i eq "ambiguous"} {error "ambiguous instance: $name"}
    return $i
}
'''+tcl[end:]
(out/"insert.tcl").write_text(tcl)
print(f"targets {len(lines)} cells {sum(len(l.split(chr(9))[-1].split(',')) for l in lines)}")
