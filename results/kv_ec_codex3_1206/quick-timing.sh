#!/bin/bash
set -euo pipefail
root=$(cd .. && pwd)
base=$PWD/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
cmp config.mk "$root/quick-template/reference.config.mk"
exec 9>quick-timing.lock
flock 9
if [[ -s quick-timing/result.txt ]]; then
    sha256sum -c quick-timing/inputs.sha256
    cat quick-timing/result.txt
    exit
fi
mkdir quick-timing
sha256sum "$base"/6_final.{odb,spef} >quick-timing/inputs.sha256
measure() {
    local corner=$1
    local out=$PWD/quick-timing/$corner
    local template=$root/quick-template/$corner
    cmp constraint.sdc "$template/golden.sdc"
    mkdir "$out"
    ln "$template/session.tcl" "$out"
    "$root/docker-user" run --rm --cpus=2 --memory=11g \
        -v "$base:/base:ro" -v "$template:/sdc:ro" -v "$out:/out" -v "$PWD:/work:ro" \
        -v "/srv/opentallas-scratch2/claude/rt/bfc43c18f866/tools/die_plan/nomcap_libs:/nomcap:ro" \
        -e OT_NOMCAP_DIR=/nomcap openroad/orfs:latest \
        /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit /out/session.tcl \
        >"$out/sta.log" 2>&1
    grep -q "^SO CK_ERRORS 0$" "$out/sta.log"
    grep -q "^SO DONE 1$" "$out/sta.log"
    awk '$1 == "SO_CKP" {print $6}' "$out/sta.log" | sort | uniq -c >"$out/tap-counts.txt"
    test "$(wc -l <"$out/tap-counts.txt")" -eq 8
}
measure tt &
tt_pid=$!
measure ff &
ff_pid=$!
wait "$tt_pid"
wait "$ff_pid"
sha256sum -c quick-timing/inputs.sha256
grep -E "^SO (STD_WNS_(MAX|MIN)|STD_MIN_NONPORT)" quick-timing/{tt,ff}/sta.log
test -s quick-timing/tt/sta.log && test -s quick-timing/ff/sta.log
grep -E "^SO (STD_WNS_(MAX|MIN)|STD_MIN_NONPORT)" quick-timing/{tt,ff}/sta.log >quick-timing/result.txt
