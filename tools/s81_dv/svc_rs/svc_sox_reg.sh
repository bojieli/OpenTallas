#!/bin/bash
# OT_SVC_SOX_10 / OT_SVC_SOX_12 (dsdv_svc_sx.sv): lock-step of the exchange with the switch against the same source without it.
#   tools/s81_dv/svc_rs/svc_sox_reg.sh OUTDIR     (VERILATOR=..., JOBS=4)
# Expected: the valid and the n low scatter bits of slice 10 east / slice 12 west exactly 1 cycle later, every other port the same; other
# slices, an unknown face mask and the other slice's define change nothing; the six red controls differ.  Exit 0 = all as expected.
set -u
R=$(cd "$(dirname "$0")/../../.." && pwd); O=${1:?outdir}; VL=${VERILATOR:-verilator}; mkdir -p "$O"; O=$(cd "$O" && pwd); D=$R/rtl/dsrom_sys/s81_dv/svc_rs; J=${JOBS:-4}
SRC=($R/rtl/hdc/ot_hdc_fastfp.sv $R/rtl/hdc/ot_hdc_fp32_add_lat.sv $R/rtl/hdc/ot_hdc_prefix.sv $R/rtl/hdc/ot_hdc_fp32_f12.sv
  $R/rtl/hdc/v41x/ot_hdc_v41x_attn_tile_s.sv $R/rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv $R/rtl/hdc/v41x/ot_hdc_v41x_kreg.sv
  $R/rtl/hdc/v41x/ot_hdc_v41x_attn_tile.sv $R/rtl/dsrom_sys/s81_glue/ot_s81_rly.sv $R/rtl/dsrom_sys/s81_glue/dsfd_rly_masters_dv276.sv
  -y $R/rtl/hdc/v41x -y $R/rtl/hdc)
DEF=(-DOT_SVC_H8 -DOT_SVC_LSX=1 -DSU_SMU_T); BOTH="-DOT_SVC_SOX_10=18 -DOT_SVC_SOX_12=1033"
pp() { "$VL" -E -P "${DEF[@]}" "$@" "$D/dsdv_svc_sx.sv" | grep -v '^\s*$'; }
pp | sed 's/dsdv_svc_sx\b/dsdv_svc_sx_ref/g; s/dsdv_sx_rly_/ref_sx_rly_/g' > "$O/ref.sv"
# want name sid face width masks(SO SI GO GI) defines cycles [tb defines]
# every chain below reuses one build folder (about 300 MB each)
t() { local want=$1 n=$2 sid=$3 f=$4 w=$5 m=$6 x=$7 c=$8 r v; shift 8; mkdir -p "$O/$n"; pp $x > "$O/$n/dut.sv"
  "$VL" --binary --timing -j "$J" -MAKEFLAGS 'OPT_FAST=-O0 OPT_SLOW=-O0' -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Mdir "$O/obj_$C" --top-module tb "${DEF[@]}" "-I$D" \
    -DTSID="$sid" -DTF="$f" -DTW="$w" "-DTSO=4'h${m:0:1}" "-DTSI=4'h${m:1:1}" "-DTGO=4'h${m:2:1}" "-DTGI=4'h${m:3:1}" "$@" \
    "$D/test/tb_svc_sox_reg.sv" "$O/ref.sv" "$O/$n/dut.sv" "$D/dsdv_svc_sx_hrow.sv" "${SRC[@]}" > "$O/$n/build.log" 2>&1 || { echo "$n BUILD-FAILED" | tee "$O/$n/result"; return; }
  r=$("$O/obj_$C/Vtb" "+n=$c" | grep -E '^SOX'); v=$(grep -oE 'PASS|DIFFERENT' <<< "$r")
  echo "$([ "$v" = "$want" ] && echo OK || echo UNEXPECTED) $n $r" | tee "$O/$n/result"; }
C=q; [ "${ONLY:-}" = quick ] && { t PASS s10 10 1 18 a33a "$BOTH" 40000; t DIFFERENT s10_one_bit_short 10 1 18 a33a "-DOT_SVC_SOX_10=17" 5000; grep -hvc '^OK' "$O"/*/result | grep -qv '^0$' && exit 1; exit 0; }
( C=a; t PASS s10 10 1 18 a33a "$BOTH" 40000; t DIFFERENT s10_data_without_valid 10 1 18 a33a "$BOTH -DOT_SVC_SOX_MUT=1" 5000
  t DIFFERENT s10_valid_without_data 10 1 18 a33a "$BOTH -DOT_SVC_SOX_MUT=2" 5000; t DIFFERENT s10_one_bit_short 10 1 18 a33a "-DOT_SVC_SOX_10=17" 5000 ) &
( C=b; t PASS s12 12 3 1033 8888 "$BOTH" 40000; t DIFFERENT s12_data_without_valid 12 3 1033 8888 "$BOTH -DOT_SVC_SOX_MUT=1" 5000
  t DIFFERENT s12_valid_without_data 12 3 1033 8888 "$BOTH -DOT_SVC_SOX_MUT=2" 5000; t DIFFERENT s12_one_bit_short 12 3 1033 8888 "-DOT_SVC_SOX_12=1032" 5000 ) &
( C=c; t PASS s10_only_12_set 10 1 18 a33a "-DOT_SVC_SOX_12=1033" 40000 -DTNONE; t PASS s2_unchanged 2 0 1076 1111 "$BOTH" 40000 -DTNONE
  t PASS s3_unchanged 3 3 1076 c66c "$BOTH" 20000 -DTNONE; t PASS s13_unchanged 13 1 1076 aaaa "$BOTH" 20000 -DTNONE; t PASS unknown_masks_unchanged 10 1 1076 ffff "$BOTH" 20000 -DTNONE ) &
wait; n=$(cat "$O"/*/result | grep -c '^OK'); echo "SOX_BENCH $n of 13 as expected"; [ "$n" = 13 ]
