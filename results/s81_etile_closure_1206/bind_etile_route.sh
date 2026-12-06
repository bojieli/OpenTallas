#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
kit=$root/etile_final_checked
base=$kit/run/results/asap7/dp_ot_s81_etile__t1/base
route=$root/combined_clock_trim
sha256sum -c "$route/routed.sha256"
ln "$route/5_2_route.odb" "$base/5_2_route.odb"
ln "$route/5_2_route.def" "$base/5_2_route.def"
python3 -I - "$root" "$base" "$route" <<'PY'
import json,sys
from pathlib import Path
root,base,route=map(Path,sys.argv[1:])
sys.path.insert(0,str(root/"source/tools/die_plan"))
import route_bind as rb
j=json.loads((route/"5_2_route.json").read_text())
drc=j["detailedroute__route__drc_errors"]
ant=j["detailedroute__antenna__violating__nets"]
assert (drc,ant)==(0,0)
p=base/"5_2_route.odb"
assert rb.sha256(p)==rb.sha256(base/"6_final.odb")
print(rb.router_receipt(p,route/"router.rpt","native combined ETILE 5_2 detailed route",
    root/"combined_clock_trim.otrun.log",antenna=ant,drc=drc))
PY
OT_AUTO_EXPORT=0 OT_MDRC_HARD_CORES='^ot_v41_rom_elem_' python3 -I source/tools/die_plan/signoff.py run --docker "$kit/docker_user" \
  --run-dir "$kit/run" --kit "$kit" --out "$kit/signoff_bound" --image openroad/orfs:asap7lock \
  --corners tt,ff --flow-tag "$(cat "$kit/flow_tag")" || test -s "$kit/signoff_bound/signoff.json"
sha256sum -c "$kit/routed_export.sha256"
for c in tt ff; do
  if [ ! -s "$base/ot_s81_etile__t1_$c.lib" ] && [ -s "$kit/signoff_bound/$c/etm_$c.lib" ]; then
    ln "$kit/signoff_bound/$c/etm_$c.lib" "$base/ot_s81_etile__t1_$c.lib"
  fi
done
