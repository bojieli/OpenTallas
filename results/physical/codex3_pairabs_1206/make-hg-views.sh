#!/bin/bash
set -euo pipefail
lane=$PWD
rt=/srv/opentallas-scratch2/claude/rt/ece943ccc9bd
if [[ ! -r $rt/tools/die_plan/abstract_exact.py ]]; then
  rt=/srv/opentallas-scratch2/claude/rt/8d1ba3ab8fe8
fi
test -r "$rt/tools/die_plan/abstract_exact.py"
for master in kv3_head_eighth_e{0,1,2,5,6}; do
  files=(input/"$master"__*.odb)
  [[ ${#files[@]} = 1 && -s ${files[0]} ]]
  sha256sum "${files[0]}" "input/$master.lef"
  printf 'read_db /work/%s\nwrite_abstract_lef -bloat_factor 0 /work/%s\n' "${files[0]}" "input/$master.detail.lef" >input/export.tcl
  docker run --rm --user "$(id -u):$(id -g)" -v "$lane:/work" openroad/orfs:asap7lock-ot6     bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 2 -exit /work/input/export.tcl'
  set +e
  python3 -I "$rt/tools/die_plan/abstract_exact.py" form     --base "input/$master.lef" --detail "input/$master.detail.lef"     --out "input/$master.exact.lef" --receipt "input/$master.exact.json" --layers M4,M5
  rc=$?
  set -e
  test "$rc" -lt 3
  test -s "input/$master.exact.lef"
  echo "PAIRABS form $master rc=$rc"
done
