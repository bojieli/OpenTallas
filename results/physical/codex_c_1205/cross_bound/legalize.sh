#!/bin/bash
set -euo pipefail
kit=$(cd "${1:?kit}" && pwd)
src=$(cd "$(dirname "$0")" && pwd)
cd "$kit"
r=run/results/asap7/codex_hgi_bound_crossing/base
if [[ ! -f "$r/3_4_initially_firm.odb" ]]; then
  docker run --rm --network none -v "$kit:/work" -v "$src:/tools:ro" \
    --user "$(id -u):$(id -g)" -e IN_ODB="/work/$r/3_4_place_resized.odb" -e OUT_ODB="/work/$r/3_4_released.odb" \
    openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 2 -exit /tools/release_seeds.tcl
  test -s "$r/3_4_released.odb"
  mv "$r/3_4_place_resized.odb" "$r/3_4_initially_firm.odb"
  mv "$r/3_4_released.odb" "$r/3_4_place_resized.odb"
fi
python3 - "$src/run.sh" > resume_legalized.sh <<'PY'
from pathlib import Path
import sys
s = Path(sys.argv[1]).read_text()
var = '"${M[@]}"'
for prev, after in (("cts", "do-3_5_place_dp do-3_place do-cts"), ("grt HOLD_SLACK_MARGIN=15", "do-5_1_grt HOLD_SLACK_MARGIN=15"), ("route", "do-5_2_route do-5_3_fillcell do-5_route do-5_route.sdc")):
    s = s.replace(var + " " + prev, var + " " + after)
print(s)
PY
bash resume_legalized.sh "$kit"
