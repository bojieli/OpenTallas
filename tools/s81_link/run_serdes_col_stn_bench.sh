#!/usr/bin/env bash
# run_serdes_col_stn_bench.sh MODE OUTDIR [NB]: S81-ROWS-R2/SERDES 12-01 column-level check of OT_S81_SERDES_INCORE_STN + OT_S81_LPR_FOREST on the
# serdes__t3/t4 kit define set (verilator; two-die link bench tb_s81_pdie_col: >= NB-400 beats exact and in order, st(B) live, no fault).
# MODE: ref (kit defines as the live plan 866fe34574fb) | dut (+ OT_S81_SERDES_INCORE_STN + OT_S81_LPR_FOREST) | dutstn (+ INCORE_STN only) | dutforest (+ LPR_FOREST only)
set -u
mode=${1:?ref|dut|dutstn|dutforest}; out=${2:?outdir}; nb=${3:-1500}; mkdir -p "$out"
R=$(cd "$(dirname "$0")/../.." && pwd); L=$R/rtl/dsrom_sys/s81_link; M=$R/physical/asap7_memory_macros
K="OT_S81_SERDES_TXPIPE OT_S81_SERDES_RXPIPE OT_S81_SERDES_RXNEG OT_S81_KP4_AM_FACE3 OT_S81_RCK_RELAY4 OT_S81_SERDES_RM_RPC8 OT_S81_SERDES_BOOT_RELEASE3 OT_S81_LPL_CHUNK OT_S81_SERDES_RM_LOCAL_EMPTY8 OT_S81_SERDES_RM_WPL8 OT_S81_KP4_AMOK_PIPE OT_S81_SERDES_TXL4 OT_S81_KP4_ENC_PW16 OT_S81_LPL_MIDVLD OT_S81_DCHN_KLOCK OT_S81_KP4_SYN_NG12 OT_S81_KP4_SYN_SCOPY OT_S81_KP4_ENC_LA OT_S81_SERDES_RM_BANKWRITE"
case $mode in ref) X="";; dut) X="OT_S81_SERDES_INCORE_STN OT_S81_LPR_FOREST";; dutstn) X="OT_S81_SERDES_INCORE_STN";; dutforest) X="OT_S81_LPR_FOREST";; *) echo "COL_STN BAD_MODE"; exit 2;; esac
export PATH=/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin:$PATH
vd=""; for k in $K $X; do vd="$vd -D$k"; done
verilator --binary --timing -j ${COL_J:-1} $vd -GNB=$nb -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-UNOPTFLAT -Wno-MULTITOP +incdir+$L \
  --top-module tb_s81_pdie_col --Mdir "$out/obj" -o tb "$L/ot_s81_kp4_common.sv" "$L/ot_s81_kp4_enc.sv" "$L/ot_s81_kp4_enc_core.sv" "$L/ot_s81_kp4_bm.sv" \
  "$L/ot_s81_kp4_dsyn.sv" "$L/ot_s81_kp4_ddly.sv" "$L/ot_s81_kp4_dchn.sv" "$L/ot_s81_kp4_dout.sv" "$L/ot_s81_kp4_dec.sv" \
  "$L/ot_pdie_serdes.sv" "$L/native/ot_s81_kp4_dec_native_flat.sv" "$L/lp/ot_s81_kp4_dec_native_flat_lp.sv" "$L/lp/ot_s81_kp4_dec_lp_core.sv" \
  "$R/rtl/common/landed_parent/ot_pl_land.sv" "$R/rtl/common/landed_parent/ot_pl_land_field_copies.sv" "$R/rtl/common/landed_parent/ot_pl_land_reset_forest.sv" "$L/ot_pdie_serdes_locksafe.sv" "$L/col/ot_pdie_serdes_col.sv" \
  "$M/ot_sram_1r1w2c_64x546_m1/ot_sram_1r1w2c_64x546_m1.v" "$M/ot_sram_1r1w_32x546_m1/ot_sram_1r1w_32x546_m1.v" \
  "$L/col/tb_s81_pdie_col.sv" > "$out/build.log" 2>&1 || { echo "COL_STN BUILD_FAIL $mode"; tail -8 "$out/build.log"; exit 2; }
"$out/obj/tb" +verilator+seed+${COL_SEED:-11} > "$out/run.log" 2>&1
grep '^ERR' "$out/run.log" | head -3
grep '^TB_S81_PDIE_COL' "$out/run.log" | tail -3
grep -q '^TB_S81_PDIE_COL PASS$' "$out/run.log"
