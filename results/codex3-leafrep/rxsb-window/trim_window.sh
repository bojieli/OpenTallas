#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
src=/srv/opentallas-scratch2/claude/CODEX2-LEAF74/evidence/merged.bHCEdiLS/merged
docker run --rm --user "$(id -u):$(id -g)" --cpus 2 -e HOME=/tmp -v "$src:/src:ro" -v "$PWD:/out" openroad/orfs:asap7lock bash -c '
  set -e
  klayout -b -r /out/trim_window.py
  klayout -b -r /src/beol.lydrc -rd in_gds=/out/trimmed_11.oas -rd report_file=/out/trimmed_11.lyrdb > /out/trimmed_11.deck.log 2>&1
'
