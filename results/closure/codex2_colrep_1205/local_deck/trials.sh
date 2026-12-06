#!/bin/bash
set -euo pipefail
src=/srv/opentallas-scratch2/claude/CODEX-U
exec docker run --rm --user "$(id -u):$(id -g)" -w /out -v "$PWD:/out" -v "$src/dist/compared:/base:ro" -v "$src/full_rom/beol.lydrc:/deck.lydrc:ro" -v "$src/wt/tools/die_plan:/src:ro" --entrypoint bash openroad/orfs:asap7lock -ec '
klayout -b -r /out/trial.py
for k in merged parent_only; do klayout -b -r /deck.lydrc -rd in_gds=trials_$k.oas -rd report_file=trials_$k.lyrdb; done
python3 -I /out/score.py
'
