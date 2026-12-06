#!/bin/bash
set -euo pipefail
src=/srv/opentallas-scratch2/claude/CODEX-U
exec docker run --rm --user "$(id -u):$(id -g)" -w /out -v "$PWD:/out" -v "$src/full_rom/win:/win:ro" -v "$src/dist/compared:/base:ro" -v "$src/full_rom/beol.lydrc:/deck.lydrc:ro" --entrypoint bash openroad/orfs:asap7lock -ec '
klayout -b -r /out/clip.py
for k in merged macros_only parent_only; do klayout -b -r /deck.lydrc -rd in_gds=/out/$k.oas -rd report_file=/out/$k.lyrdb; done
'
