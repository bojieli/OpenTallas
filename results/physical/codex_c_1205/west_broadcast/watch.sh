#!/bin/bash
set -eu
h=$1
kit=$2
audit=$3
joblog=$4
for stage in 3_2_place_iop 6_final; do
    until compgen -G "$kit/run/results/asap7/*/base/$stage.odb" >/dev/null; do
        if grep -q 'ot-run: RAN' "$joblog"; then exit 1; fi
        sleep 20
    done
    env OT_LANE=CODEX-C ~/.local/bin/ot-run --hosts "$h" --mem 32 --threads 8 --dir "$audit" --       bash "$audit/physical_check.sh" "$kit" "$audit" "$stage" > "$audit/$stage.run.log" 2>&1
done
