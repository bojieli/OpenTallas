#!/usr/bin/env bash
set -euo pipefail
test "$(id -u)" -ne 0
base=$PWD
eco=$base/hold_eco
stage=$base/qualified
mkdir "$stage" "$stage"/{base,tt,ff}
python3 - "$eco" <<'PY'
import json
import sys
from pathlib import Path
p = Path(sys.argv[1])
route = json.loads((p / "5_2_route.json").read_text())
result = json.loads((p / "eco2_result.json").read_text())
assert route["detailedroute__route__drc_errors"] == result["drvs"] == result["antenna_nets"] == 0
assert result["routed"] and result["measures"][-1]["tag"].startswith("routed")
PY
ln "$eco/5_2_route.odb" "$stage/base/6_final.odb"
ln "$eco/eco2_rcx.spef" "$stage/base/6_final.spef"
ln "$eco/5_2_route.json" "$stage/"
sha256sum "$stage"/base/6_final.{odb,spef} "$stage/5_2_route.json" > "$stage/inputs.sha256"
img=$(cat "$eco/image.txt")
or=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
launch=(docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$base:/base:ro" -v "$stage:/qual" "$img")
for c in tt ff; do
    sed -e 's|/base/6_final.odb|/qual/base/6_final.odb|g' \
        -e 's|/base/core-reextract.spef|/qual/base/6_final.spef|g' \
        -e "s|/out/|/qual/$c/|g" \
        -e "s|/sdc/|/base/sta/sessions/$c/sdcdir/|g" \
        "$base/sta/rebuilt/$c/run.tcl" > "$stage/$c/run.tcl"
    "${launch[@]}" "$or" -threads 6 -no_init -exit "/qual/$c/run.tcl" > "$stage/$c/run.log" 2>&1 &
    if [[ "$c" == tt ]]; then tt_pid=$!; else ff_pid=$!; fi
done
cat > "$stage/check.tcl" <<'TCL'
read_db /qual/base/6_final.odb
if {![design_is_routed -verbose]} {error "unrouted signal nets"}
write_def /qual/base/6_final.def
write_verilog /qual/base/6_final.v
drt::check_drc -output_file /qual/fresh.rpt
puts FRESH_COMPLETE
TCL
"${launch[@]}" "$or" -threads 6 -no_init -exit /qual/check.tcl > "$stage/check.log" 2>&1 &
drc_pid=$!
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$stage:/qual" \
    -v "$base/short_scan.py:/scan.py:ro" -e SS_DB=/qual/base/6_final.odb \
    -e SS_OUT=/qual/short_scan.json "$img" "$or" -threads 6 -no_init -python -exit /scan.py > "$stage/short_scan.log" 2>&1 &
short_pid=$!
rc=0
for pid in "$tt_pid" "$ff_pid" "$drc_pid" "$short_pid"; do wait "$pid" || rc=1; done
test "$rc" = 0
grep -qx FRESH_COMPLETE "$stage/check.log"
for c in tt ff; do
    grep -qx 'SO DONE 1' "$stage/$c/run.log"
    grep -qx 'SO PARASITICS spef' "$stage/$c/run.log"
    grep -qx 'SO PERIOD clk 833.000000' "$stage/$c/run.log"
    grep -E '^SO (STD_WNS_MAX|STD_WNS_MIN|STD_MIN_NONPORT|STD_NVIOL_MIN|STD_MIN_START)' "$stage/$c/run.log"
done
cat "$stage/short_scan.json"
