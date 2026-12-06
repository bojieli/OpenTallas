#!/usr/bin/env bash
set -euo pipefail

host=$1
kit=$(realpath "$2")
label=$3
image_tag=${4:-openroad/orfs:asap7lock-ot6}
case "$host" in epyc8|epyc9|epyc10|epyc13) ;; *) exit 2 ;; esac
[[ "$label" =~ ^[a-zA-Z0-9_-]+$ ]]
scripts=$(realpath "$(dirname "$0")")
lane=$(dirname "$scripts")
b=asap7/dp_kv3_pc_v1__cl23f6a148/base
base=$kit/run/results/$b
metrics=$kit/run/logs/$b/5_2_route.json
if [[ ! -s "$base/5_2_route.odb" ]] ||
   [[ ! -s "$metrics" && ! -s "$kit/run/logs/$b/5_2_route.log" ]]; then
    printf 'WAIT %s %s, final detailed route unavailable\n' "$host" "$label"
    exit 0
fi

launch() {
    local mode=$1 memory=$2 out=$lane/qualified/$label/$1
    mkdir -p "$out"
    (
        set -o noclobber
        : > "$out/receipt"
    ) 2>/dev/null || return 0
    nohup env OT_LANE=CODEX3-KVPC OT_RUN_NO_SCRATCH2=1 "$HOME/.local/bin/ot-run" \
        --hosts "$host" --dir "$out" --threads 8 --mem "$memory" --disk 20 \
        -- bash "$scripts/verify.sh" "$mode" "$kit" "$image_tag" > "$out/receipt" 2>&1 </dev/null &
    printf '%s %s %s ot-run client %s. Receipt %s\n' "$host" "$label" "$mode" "$!" "$out/receipt"
}

stage1=$lane/qualified/$label/stage1
if [[ ! -s "$stage1/exported/SHA256SUMS" ]]; then
    launch stage1 48
    exit 0
fi

launch route 64
if [[ ! -s "$base/6_final.spef" || ! -s "$base/6_final.odb" ||
      ! -s "$base/6_final.v" || ! -s "$base/6_final.sdc" ]]; then
    printf 'WAIT %s %s, routed RCX artifacts unavailable\n' "$host" "$label"
    exit 0
fi
if [[ ! -s "$kit/run/logs/$b/6_report.json" ]] &&
   ! grep -q 'ot-run: RAN.*exit 0$' "$kit/route.receipt"; then
    printf 'WAIT %s %s, finish stage still writing artifacts\n' "$host" "$label"
    exit 0
fi
launch sta 64

sta_receipt=$lane/qualified/$label/sta/receipt
if [[ -s "$sta_receipt" && -s "$base/6_final.def" ]] && grep -q 'ot-run: RAN' "$sta_receipt"; then
    launch merged 64
fi
