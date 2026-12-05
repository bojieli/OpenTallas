#!/bin/bash
set -eu
s=/dev/shm/CODEX-R
o=$s/$1
v=$o/standalone
mkdir -p "$v"
printf '%s\n' 'read_db /in/6_final.odb' 'drt::check_drc -output_file /out/final.rpt' > "$v/check.tcl"
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$o:/in:ro" -v "$v:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 16 -exit /out/check.tcl
python3 -I - "$s/seed_drc/check.rpt" "$v/final.rpt" <<'PY'
import json,sys
from pathlib import Path
sys.path.insert(0,"/srv/opentallas-scratch2/claude/rt/5d91c6065e81/tools/die_plan")
from post_edit_drc import drc_markers
seed,final=[drc_markers(Path(p).read_text()) for p in sys.argv[1:3]]
print(json.dumps({"seed_standalone":sum(seed.values()),"edited_standalone":sum(final.values()),
                  "added":sum((final-seed).values()),"removed":sum((seed-final).values())}))
PY
