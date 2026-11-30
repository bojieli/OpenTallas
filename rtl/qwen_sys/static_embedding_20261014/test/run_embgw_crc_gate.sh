#!/bin/bash
# KV-HUBWI-EMBGW 11-30: gate for the XOR-tree form of ot_qfd_emb_pkg::crc_sector.  PASS = equal to the serial CRC and
# the mutant fails.  usage: run_embgw_crc_gate.sh [WORKDIR]      (iverilog >= 12)
set -eu
D=$(cd "$(dirname "$0")" && pwd); R=$(cd "$D/../../../.." && pwd)
W=${1:-$(mktemp -d)}; mkdir -p "$W"
for mut in 0 1; do
  iverilog -g2012 $([ $mut = 1 ] && echo -DTBMUT) -s tb_qkd_embgw_crc -o "$W/crc_$mut.vvp" \
    "$R/rtl/qwen_sys/emb_hbm_20261008/ot_qfd_emb_pkg.sv" "$D/tb_qkd_embgw_crc.sv"
  vvp "$W/crc_$mut.vvp" > "$W/crc_$mut.log"
done
grep -h -E '^(checks|PASS|FAIL)' "$W/crc_0.log" "$W/crc_1.log"
grep -q '^PASS tb_qkd_embgw_crc' "$W/crc_0.log" && grep -q '^FAIL tb_qkd_embgw_crc' "$W/crc_1.log" && echo "GATE PASS" || { echo "GATE FAIL"; exit 1; }
