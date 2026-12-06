#!/bin/bash
set -euo pipefail
src=/srv/opentallas-scratch2/claude/CODEX-U
exec docker run --rm --user "$(id -u):$(id -g)" -w /out -v "$PWD:/out" -v "$src/full_rom/beol.lydrc:/deck.lydrc:ro" -v "$src/wt/tools/die_plan:/src:ro" --entrypoint bash openroad/orfs:asap7lock -ec '
echo "[]" > skip.json
while true; do
 klayout -b -r choose.py
 for k in merged parent_only; do klayout -b -r /deck.lydrc -rd in_gds=${k}_group.oas -rd report_file=${k}_group.lyrdb > $k.group.log 2>&1; done
 if python3 -I check_group.py; then break; else [ "$?" = 3 ]; fi
done
'
