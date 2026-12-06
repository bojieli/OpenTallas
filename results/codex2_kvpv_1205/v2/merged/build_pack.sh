#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for m in kv_cland_w259_ns_fce84 ot_qwen_tp8_pv_join_t kv3_pv_pair; do
  lef=(../v2/views/"$m"_*/"$m.lef")
  test "${#lef[@]}" = 1
  digest=$(sha256sum "${lef[0]}" | cut -c1-12)
  inner_args=()
  if [[ $m == kv3_pv_pair ]]; then
    inner_args=(--lef inner/ot_sram_1r1w_32x128_m1.lef)
  fi
  python3 -I tools/merged_gds_drc.py core-gds --master "$m" --db "src/$m/6_final.odb" --view-lef "${lef[0]}" "${inner_args[@]}" --out "pack/${m}__${digest}.gds" --image openroad/orfs:asap7lock-ot6 --mem-gb 24
done
