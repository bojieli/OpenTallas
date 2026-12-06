#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
kit="$PWD/kit"
base=asap7/dp_ot_s81sl_leaf__t74/base
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
submit() {
    local stage=$1 mem=$2 threads=$3
    ot-run --mem "$mem" --threads "$threads" --hosts epyc10 --dir "$PWD" -- env KIT="$kit" THREADS="$threads" bash "$lane/evidence/job.sh" "$stage" > "$stage.otrun.log" 2>&1
}
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' reroute.otrun.log; do sleep 20; done
grep -q '^ot-run: RAN on .*exit 0$' reroute.otrun.log
cp -l "$kit/io.tcl" original/io.tcl
python3 - <<'PY'
import re
from pathlib import Path
p = Path("kit/io.tcl")
config = p.read_text()
for line in Path("restore.tsv").read_text().splitlines():
    name, layer, x, y, _, _ = line.split()
    pattern = rf"(^place_pin -pin_name {re.escape(name)} -layer {layer} -location ){{[^}}]+}}"
    config, count = re.subn(pattern, lambda m: m[1] + f"{{{x} {y}}}", config, flags=re.M)
    if count != 1:
        raise ValueError(f"{name}: expected one place_pin row")
temp = p.with_suffix(".restored")
temp.write_text(config)
temp.replace(p)
PY
python3 "$lane/clock_sites.py" "$kit" > restored_io.json
submit finish 64 12
ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$PWD" -- python3 "$lane/audit_routed_clock.py" "$kit/run/results/$base/6_final.def" "$kit/plan_pins.json" > clock_def.otrun.log 2>&1
for stage in 'fresh 48 8' 'short 64 4' 'abstract 48 8'; do
    read -r name mem threads <<< "$stage"
    submit "$name" "$mem" "$threads" &
done
until [[ -s stage1/manifest.json ]]; do
    if grep -Eq '^ot-run: (RAN on .*exit [1-9][0-9]*|NOT RUN)' stage1.otrun.log 2>/dev/null; then
        exit 1
    fi
    sleep 30
done
timing_rc=0
submit timing 64 8 || timing_rc=$?
if [[ $timing_rc -le 1 ]]; then
    ot-run --mem 8 --threads 1 --hosts epyc10 --dir "$PWD" -- \
        python3 "$lane/stage2.py" "$PWD" > stage2.otrun.log 2>&1
    submit merged 64 8
fi
wait
