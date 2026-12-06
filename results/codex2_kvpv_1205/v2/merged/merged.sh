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
  if [[ ! -s $stream ]]; then stream="$stream.work/core.gds"; fi
  python3 - "$master" "$lef" "$stream" <<'CHECK'
import hashlib,json,sys
from pathlib import Path
master,lef,stream=sys.argv[1:]
receipt=json.loads(Path("pack_receipt.json").read_text())["streams"][master]
for path,key in [(lef,"view_lef_sha256"),(stream,"gds_sha256"),(Path("src")/master/"6_final.odb","db_sha256")]:
    with open(path,"rb") as f:
        if hashlib.file_digest(f,"sha256").hexdigest()!=receipt[key]:
            raise ValueError(f"{master} digest mismatch for {key}")
CHECK
  args+=(--core "$master=$stream" --lef "$lef")
done
args+=(--lef "$kit/macros/ot_sram_1r1w_128x256_m1_r2c2.lef" --lef inner/ot_sram_1r1w_32x128_m1.lef)
exec python3 -I tools/merged_gds_drc.py run --parent-def "$parent_def" --design kv3_pv_v2_part "${args[@]}" --allow-empty '^ot_rom_' --out "$out" --image openroad/orfs:asap7lock-ot6 --mem-gb 64
