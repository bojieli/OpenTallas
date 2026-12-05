#!/bin/bash
set -eu
h=$1
kit=$2
audit=$3
joblog=$4
base=$(dirname "$(readlink -f "$0")")
mkdir -p "$audit"
until compgen -G "$kit/run/results/asap7/*/base/6_final.odb" >/dev/null; do
    if grep -q 'ot-run: RAN' "$joblog"; then exit 1; fi
    sleep 30
done
env OT_LANE=CODEX-C ~/.local/bin/ot-run --hosts "$h" --mem 32 --threads 8 --dir "$audit" -- bash "$base/physical_check.sh" "$kit" "$audit" 6_final > "$audit/6_final.run.log" 2>&1
