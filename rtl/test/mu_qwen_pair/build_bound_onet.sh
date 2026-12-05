#!/bin/bash
# Rebuild the linked 12-03 pair with the compose3 QC FDI station in each direction.
set -euo pipefail
scratch=${1:?compiler output directory}
rec=results/rtl/kv_bound_onet_1205
base=../kv_img_mu833_1203_onet
mkdir -p "$rec/link"
export D2D_DIE_STAGES=7,7,7,8,8,8/95,95,93,93,93,77,77
export D2D_MU=1 D2D_ROPE=1 D2D_EMB_WINDOW=1627 D2D_HEAD_PREPARE_EDGES=21
export D2D_HOST_STAGES=158 D2D_EMB_STAGES=152 D2D_COMPUTE_RECORD_TXD=18
export D2D_ATTN_TX_SHIFT=1 D2D_STATUS_DELAY=213 D2D_ATTN_SERVICE_PAD=152
export D2D_TOKEN_PATH=results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz
export D2D_TOKEN_PERIOD=293439 D2D_PERIOD_ALIGN=1
# Data path: model LAT5 + QC FDI1. --pinreg separately accounts for two master flops.
# Epoch: KV output relay5 + modeled bump3 + QC input relay5. KV sequencer EP_SKEW3.
export D2D_PHY_EDGES=6 D2D_CAL_OFS=$((3 - (5 + 3 + 5)))
bash tools/qwen_split/d2d_cal_image_production.sh "$scratch"
cp "$scratch/d2d_cal_image.svh" "$rec/"
python3 - "$scratch/program/calendar.json" "$rec/link/pair_calendar.json" <<'PYJSON'
import json, sys
from pathlib import Path
p, out = map(Path, sys.argv[1:])
cal = json.loads(p.read_text())
cal['program']['source'] = 'results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz'
out.write_text(json.dumps(cal, indent=1) + '\n')
PYJSON
python3 tools/mem_compiler/kv_dcal_profile.py --sv "$rec/d2d_cal_image.svh" --out "$rec/kv_profile" > "$scratch/kv_profile.log"
for item in target{0..10}.hex target12.hex target13.hex price.json; do ln -sfn "$base/$item" "$rec/$item"; done
for item in dv kv_bench_starts.txt; do ln -sfn "../$base/link/$item" "$rec/link/$item"; done
python3 - "$scratch/program" "$rec" <<'PY'
from pathlib import Path
import hashlib, sys
p,r = map(Path,sys.argv[1:])
tx,rx = ([int(w,16) for w in (p/f'cal_K_{side}.memh').read_text().split()] for side in ('tx','rx'))
words = [word for pair in zip(tx,rx,strict=True) for word in pair]
words += [int((p/f'cal_K_{side}_seg2.memh').read_text(),16) for side in ('tx','rx')]
assert len(words) == 66
(r/'target11.hex').write_text(''.join(f'{word:016x}\n' for word in words))
(r/'targets.sha256').write_text(''.join(f'{hashlib.sha256((r/name).read_bytes()).hexdigest()}  {name}\n' for name in (f'target{i}.hex' for i in range(14))))
PY
python3 -m tools.qwen_static_schedule.mu_kv_link_check --image "$rec" --json "$rec/link_check.json"
