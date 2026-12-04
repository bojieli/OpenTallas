#!/bin/bash
# START pass on live W14a: reproduce plan 6637defce10c from the clean worktree tools
set -u
export PYTHONDONTWRITEBYTECODE=1
ST=/srv/opentallas-scratch2/claude/DIECOMP/START
R=/srv/opentallas-scratch2/claude/DIE-INTEG-1201/CLKBAY/r22
SRC=/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130
B=$SRC/physical/die_plan/s81_head/prep/NF15f/prep_r18w14a_int_1130
M=/srv/opentallas-scratch2/claude/DIE-INTEG-1201/HEADSTART/run/provider_v3_1201/mesh_map/hd_mesh.json.gz
OUT=${1:-$ST/repro_w14a}
/usr/bin/time -v python3 -B ${TOOLS:-$(cd "$(dirname "$0")/.." && pwd)}/diecomp/start_pass.py \
  --plan $B/source_plan.json --sidecar $B/source_sidecar.json --repo-root $SRC \
  --stages $R/in/start_stages_w6c.json \
  --arr TT=$R/r22b/arr/proof/tap_arrivals_TT.json --arr FF=$R/r22b/arr/proof/tap_arrivals_FF.json \
  --stage-arr TT=$R/r22b/arr/grt_st_TT/arr_TT.txt --stage-arr FF=$R/r22b/arr/grt_st_FF/arr_FF.txt \
  --crossings $R/ca_r22b/ca/count_align_plan.json \
  --bays-dir $R/in/flop_maps --reseat-bay hd_mesh=$M --share-start host_e,host_w --out $OUT \
  --expect plan.json=6637defce10c688a372be56b9aac31a279203f58f7b1b9e842615b3a0256fbd6 \
  --expect sidecar.json=3324a624f145fd34261d5cb5411c8b74770e9311e2ebe8e0c621e6f401b017e0 \
  --expect start_stages.json=0e525d5b90c21869343567b59b694aa31ced640eda12fc78ae2683d0768fbc83 \
  --expect start_stages.sv=95a4ac22c9bb1b9eec13ad868c85e11242752308c821664da4532003a216a24d \
  --expect bind.json=7740d625372a6338b9ded291751ecd0b518da3d793cc0f66eebf845a9b439d7e \
  --expect taps.tsv=2a4a4f00b8dd6ef233426aa314c05440c2c37c85466a90ebcfdf927501dadd6d
