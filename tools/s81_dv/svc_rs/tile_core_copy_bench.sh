#!/usr/bin/env bash
# OT_SVC_CORE_COPY tile against the as-built tile (tb_s81c_tile_core_copy), seeds 1 2 3; MUT=1..4, 9, 10 (and 6, 7, 8 with a list) must FAIL, MUT=5 must PASS.
# SEL=1: the tile also has OT_S81C_TILE_SELCOPY (MUT=11, 12 are its own controls and must FAIL; 3 must FAIL with and without it).
# Usage (repo root): [W=44411] [MASK=204] [MUT=n] tools/s81_dv/svc_rs/tile_core_copy_bench.sh OUTDIR
set -euo pipefail
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
O=$1; M=${MUT:-0}; W=${W:-0}; K=${MASK:-240}; XD=(); [ "${SEL:-0}" = 0 ] || XD=(-DOT_S81C_TILE_SELCOPY); V=rtl/hdc/v41x
mkdir -p "$O"
if [ ! -x "$O/obj/Vtb_s81c_tile_core_copy" ]; then
  # the reference: the same file without the option, its tile renamed
  { echo '`undef OT_SVC_CORE_COPY'; echo '`undef OT_S81C_TILE_SELCOPY'; sed -n '/^module ot_s81c_attn_tile_hc_h8_rt2/,/^endmodule/p' $V/ot_s81c_attn_h8_rt2.sv | sed 's/ot_s81c_attn_tile_hc_h8_rt2/ot_s81c_attn_tile_hc_h8_ref/'; } > "$O/ref.sv"
  "$VL" -DOT_SVC_H8 -DOT_S81C_HCORE_CTLA -DOT_S81C_HCORE_RST_TIMED -DOT_SVC_CORE_COPY -DOT_SVC_CORE_COPY_MUT="$M" -DOT_SVC_CC_W="$W" -DOT_SVC_CC_MASK="$K" "${XD[@]}" --binary --top-module tb_s81c_tile_core_copy -Mdir "$O/obj" -j ${J:-8} --output-split 20000 --output-split-cfuncs 2000 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -fno-inline --unroll-count 16 --unroll-limit 131072 -MAKEFLAGS OPT_SLOW=-O0 -CFLAGS -O1 \
    $V/ot_hdc_v41x_attn_tile_s.sv $V/ot_hdc_v41x_attn_s.sv $V/ot_hdc_v41x_kreg.sv $V/ot_hdc_v41x_attn_tile_lat.sv \
    $V/ot_hdc_v41x_attn_tile.sv $V/ot_hdc_v41x_attn.sv $V/ot_hdc_v41x_attn_staging.sv \
    physical/asap7_memory_macros/ot_sram_1r1w_256x256_m2_r2c2/ot_sram_1r1w_256x256_m2_r2c2.v \
    rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fp32_f12.sv \
    $V/ot_dsrom_su_add6.sv rtl/hdc/ot_hdc_delay.sv $V/ot_dsrom_su_f12.sv rtl/hdc/ot_hdc_fastfp_lat_f12.sv rtl/hdc/ot_hdc_fp32_mul_lat.sv \
    $V/ot_s81c_attn_hcore.sv $V/ot_s81c_attn_hcore_h8.sv $V/ot_s81c_attn_h8_rt2.sv \
    $V/test/tb_s81c_tile_core_copy.sv "$O/ref.sv" > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
fi
rc=0; S=${SEEDS:-1 2 3}
for s in $S; do "$O/obj/Vtb_s81c_tile_core_copy" +seed=$s > "$O/seed$s.log" 2>&1 & done; wait
for s in $S; do
  grep '^CORE_COPY' "$O/seed$s.log" | sed "s/^/W=$W mask=$K mut=$M /"
  grep -q '^CORE_COPY PASS$' "$O/seed$s.log" || rc=1
done
if [ "$M" = 0 ]; then   # the case the cut exists for: over the seeds at least one reset must fall on a valid output beat
  n=0; for s in $S; do v=$(sed -n 's/.*valid_at_reset=\([0-9]*\).*/\1/p' "$O/seed$s.log"); n=$((n+${v:-0})); done
  echo "W=$W mask=$K mut=$M valid_at_reset over all seeds: $n"; [ "$n" -gt 0 ] || { echo "CORE_COPY FAIL (no reset met a valid output beat)"; rc=1; }
fi
if [ "$M" = 0 ]; then   # loads cut by a reset and never repeated: the data must differ, the valid bit not
  "$O/obj/Vtb_s81c_tile_core_copy" +seed=1 +norel=1 > "$O/norel.log" 2>&1 || true
  grep '^CORE_COPY' "$O/norel.log" | sed "s/^/W=$W mask=$K mut=$M norel /"
  grep -q '^CORE_COPY NOREL_DIFF$' "$O/norel.log" || rc=1
  # control of the bench's own reload: a fixed beat issued before its bank is loaded again (seed 3) must differ with two stages
  # or more; with list 0 or one stage no load needs to be inside the tile at that reset, so there it is only printed
  "$O/obj/Vtb_s81c_tile_core_copy" +seed=3 +nowait=1 > "$O/nowait.log" 2>&1 || true
  grep '^CORE_COPY' "$O/nowait.log" | sed "s/^/W=$W mask=$K mut=$M nowait /"
  [ "$W" -lt 10 ] || grep -q '^CORE_COPY NOWAIT_DIFF$' "$O/nowait.log" || rc=1
fi
exit $rc
