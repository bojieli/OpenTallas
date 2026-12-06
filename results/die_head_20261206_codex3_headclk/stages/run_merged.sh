#!/bin/bash
set -euo pipefail
kit=$(realpath "$1")
packs=()
for path in /srv/opentallas-scratch/claude/COREGDS-PACK /srv/opentallas-scratch2/claude/COREGDS-PACK; do
  if [ -d "$path" ]; then packs+=(-v "$path:$path:ro"); fi
done
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -e HOME=/work -v "$kit:/work" -v "$PWD/merged_audit.py:/code/merged_audit.py:ro" "${packs[@]}" \
  openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec python3 -I -B /code/merged_audit.py'
