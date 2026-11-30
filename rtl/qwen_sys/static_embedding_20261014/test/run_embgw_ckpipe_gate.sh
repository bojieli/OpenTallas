#!/bin/bash
# KV-HUBWI-EMBGW 11-30: gate for the pipelined boot checksum of qkd_embgw_boot_s (tb_qkd_embgw_ckpipe).  The reference
# is the pre-change module, read from git (blob REF_BLOB).  PASS = four lockstep configurations pass and the three
# mutants (MUT 4..6) fail.  usage: run_embgw_ckpipe_gate.sh [WORKDIR]      (iverilog >= 12)
set -eu
D=$(cd "$(dirname "$0")" && pwd); R=$(cd "$D/../../../.." && pwd)
W=${1:-$(mktemp -d)}; mkdir -p "$W"
REF_BLOB=475a1d6265d05967db07dbb778a9d059d1edafb1
git -C "$R" cat-file blob "$REF_BLOB" | sed 's/module qkd_embgw_boot_s #(/module qkd_embgw_boot_s_ref #(/' > "$W/ref.sv"
grep -q 'module qkd_embgw_boot_s_ref' "$W/ref.sv"
bad=0
for cfg in "0 1 64" "0 3 64" "0 1 4" "0 1 1" "4 1 64" "5 1 64" "6 1 64"; do
  set -- $cfg
  iverilog -g2012 -DDUTMUT=$1 -DTBGAP=$2 -DTBHOLD=$3 -s tb_qkd_embgw_ckpipe -o "$W/sim_$1_$2_$3.vvp" \
    "$R/rtl/qwen_sys/emb_hbm_20261008/ot_qfd_emb_pkg.sv" "$D/../qkd_embgw_boot_s.sv" "$W/ref.sv" "$D/tb_qkd_embgw_ckpipe.sv"
  vvp "$W/sim_$1_$2_$3.vvp" > "$W/sim_$1_$2_$3.log"
  if grep -q '^PASS tb_qkd_embgw_ckpipe' "$W/sim_$1_$2_$3.log"; then got=PASS; else got=FAIL; fi
  [ "$1" = 0 ] && want=PASS || want=FAIL
  echo "MUT=$1 GAP=$2 HOLD=$3: $got (expected $want)  $(grep '^cycles' "$W/sim_$1_$2_$3.log")"
  [ $got = $want ] || bad=1
done
[ $bad = 0 ] && echo "GATE PASS" || { echo "GATE FAIL"; exit 1; }
