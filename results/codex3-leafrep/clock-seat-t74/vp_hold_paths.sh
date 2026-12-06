#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$PWD
source_data=$lane/evidence/timing.TqRjLiwl
kit=$lane/kit
r=$kit/run/results/asap7/dp_ot_s81sl_leaf__t74/base
out=$(mktemp -d "$lane/evidence/vp-hold-paths.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
python3 - "$out" "$source_data" "$lane/../frozen-t74/evidence/hold_roots.POARiZdw/clock_roots.tsv" <<'PY'
import csv
from pathlib import Path
import sys
out, timing, classification = map(Path, sys.argv[1:])
with classification.open() as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
targets = {}
for row in sorted(rows, key=lambda r: float(r["slack_ps"])):
    targets.setdefault((row["launch_root"], row["capture_root"]), row["endpoint"])
report = r"""
set stream [open /out/targets.txt]
while {[gets $stream line] >= 0} {
    set expr [regsub -all {[][\\.^$*+?()|]} $line {\\&}]
    set pins [get_pins -quiet -regexp "^$expr\$"]
    if {[llength $pins] != 1} { error "hold endpoint did not resolve: $line" }
    puts "SO_TARGET_PATH $line $::env(PATH_MODE)"
    report_checks -to $pins -path_delay $::env(PATH_MODE) -format full_clock_expanded -digits 2
}
close $stream
exit
"""
for corner in ("tt", "ff"):
    session = (timing / corner / "session.tcl").read_text()
    pivot = "\nso_timing STD\n"
    if session.count(pivot) != 1:
        raise ValueError("Expected one session marker before standard reports")
    (out / f"{corner}.tcl").write_text(session.partition(pivot)[0] + "\n" + report)
(out / "targets.txt").write_text("\n".join(targets.values()) + "\n")
PY
launch() {
  local corner=$1 mode=$2
  THREADS=4 "$lane/evidence/docker-nonroot" run --rm -v "$r:/base:ro" -v "$source_data/$corner/sdcdir:/sdc:ro" -v "$out:/out" -v "$kit:/work:ro" -v "$kit/nomcap:/nomcap:ro" -e OT_NOMCAP_DIR=/nomcap -e "PATH_MODE=$mode" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 4 -no_init -exit "/out/$corner.tcl" > "$out/$corner.log" 2>&1
}
launch ff min & ff_pid=$!
launch tt max & tt_pid=$!
ff_rc=0 tt_rc=0
wait "$ff_pid" || ff_rc=$?
wait "$tt_pid" || tt_rc=$?
[[ $ff_rc == 0 && $tt_rc == 0 ]]
grep -E '^SO_TARGET_PATH| slack \(' "$out/"{tt,ff}.log
