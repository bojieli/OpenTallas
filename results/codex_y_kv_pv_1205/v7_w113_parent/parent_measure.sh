set -u
cd /dev/shm/CODEX-Y/ring-parent
K=$PWD/physical
cp -p final_check.tcl "$K/codex_y_final_check.tcl"
docker run --rm --memory=96g --memory-swap=96g --cpus=12 -e HOME=/tmp -v "$K:/work" openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 12 -exit /work/codex_y_final_check.tcl > "$K/codex_y_fresh_final.log" 2>&1
check_rc=$?
if [ "$check_rc" = 0 ] && grep -Fxq 'CODEX_Y FRESH_CHECK_COMPLETE' "$K/codex_y_fresh_final.log"; then
  python3 - "$K" <<'PY'
from pathlib import Path
import json,sys
k=Path(sys.argv[1])
r=k/'codex_y_fresh_final.rpt'
with r.open() as f: count=sum(line.startswith('violation type:') for line in f)
metrics=json.loads((k/'run/logs/asap7/dp_kv3_pv_v7/base/5_2_route.json').read_text())
router=metrics['detailedroute__route__drc_errors']
record={'router_5_2_route_drc':router,'fresh_6_final_check_drc':count,'design_is_routed':'CODEX_Y FINAL_ROUTED 1' in (k/'codex_y_fresh_final.log').read_text()}
print(json.dumps(record),flush=True)
(k/'codex_y_final_drc.json').write_text(json.dumps(record,indent=2)+'\n')
PY
fi
python3 -I "$K/signoff.py" run --run-dir "$K/run" --kit "$K" --out "$K/codex_y_signoff" --image openroad/orfs:asap7lock-ot6 --corners tt,ff --flow-tag "$(cat "$K/flow_tag")" > "$K/codex_y_signoff.log" 2>&1
signoff_rc=$?
bash strict_merge.sh "$K" "$K/run/results/asap7/dp_kv3_pv_v7/base" "$PWD/coreviews" > "$K/codex_y_rom_only_merged.log" 2>&1
merge_rc=$?
echo "CODEX_Y signoff_rc=$signoff_rc rom_only_merged_rc=$merge_rc"
exit "$merge_rc"
