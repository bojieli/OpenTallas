set -eu
r=$PWD/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
args=()
for tag in kv3_head_eighth_e0__3161c991cebe kv3_head_eighth_e2__ad774f5d732e kv3_head_eighth_e6__4372cc780702; do
 master=${tag%%__*}
 args+=(--core "$master=$PWD/core_gds/$tag.gds" --lef "$PWD/macros/$master.lef")
done
python3 -I /srv/opentallas-scratch2/claude/rt/bfc43c18f866/tools/die_plan/merged_gds_drc.py run --parent-def "$r/6_final.def" --design kv3_hgcol_ec "${args[@]}" --out "$PWD/merged_gds_drc" --mem-gb 48
