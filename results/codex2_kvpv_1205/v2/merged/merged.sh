#!/bin/bash
set -euo pipefail
parent_def=$(realpath -e "${1:?supply native routed DEF}")
kit=$(realpath -e "${2:?supply the matching routed v2 kit}")
out=$(realpath -m "${3:?supply a fresh output directory}")
cd "$(dirname "$0")"
args=()
for master in kv3_pv_pair ot_qwen_tp8_pv_join_t kv_cland_w259_ns_fce84; do
  lef="$kit/macros/$master.lef"
  digest=$(sha256sum "$lef"|cut -c1-12)
  stream="pack/${master}__${digest}.gds"
  python3 - "$lef" "$stream" <<'PY'
import hashlib,json,sys
from pathlib import Path
lef,stream=map(Path,sys.argv[1:])
with stream.with_suffix(".gds.json").open() as f:
    provenance=json.load(f)
assert stream.stat().st_size > 0
assert hashlib.file_digest(lef.open("rb"),"sha256").hexdigest()==provenance["view_lef_sha256"]
with open(provenance["db"],"rb") as f:
    assert hashlib.file_digest(f,"sha256").hexdigest()==provenance["db_sha256"]
PY
  args+=(--core "$master=$stream" --lef "$lef")
done
args+=(--lef "$kit/macros/ot_sram_1r1w_128x256_m1_r2c2.lef" --lef inner/ot_sram_1r1w_32x128_m1.lef)
exec python3 -I tools/merged_gds_drc.py run --parent-def "$parent_def" --design kv3_pv_v2_part "${args[@]}" --allow-empty '^ot_rom_' --out "$out" --image openroad/orfs:asap7lock-ot6 --mem-gb 64
