#!/usr/bin/env bash
# Flat serdes link (flat decoder) under OT_S81_KP4_AM_FACE3, with a red control (am_face3 left unconnected).
# Usage: tools/s81_link/run_serdes_flat_am3_bench.sh BUILD_DIR     (needs verilator on PATH; run under ot-run)
set -euo pipefail
cd "$(dirname "$0")/../.."
D=${1:?usage: $0 BUILD_DIR}; mkdir -p "$D"; D=$(cd "$D" && pwd)
L=rtl/dsrom_sys/s81_link; M=physical/asap7_memory_macros
DEC=$L/ot_s81_kp4_dec.sv
grep -q '\.am_face3(face_parts)' $DEC || { echo "no am_face3 connection in $DEC"; exit 1; }
sed 's/\.am_face3(face_parts)/.am_face3()/' $DEC > "$D/dec_unconnected.sv"
src() { # $1 = decoder file
  echo $L/ot_s81_kp4_{common,enc,enc_core,bm,dsyn,ddly,dchn,dout}.sv "$1" $L/ot_pdie_serdes.sv \
    $L/native/ot_s81_kp4_dec_native_flat.sv $L/lp/ot_s81_kp4_dec_native_flat_lp.sv $L/lp/ot_s81_kp4_dec_lp_core.sv \
    rtl/common/landed_parent/ot_pl_land{,_field_copies,_reset_forest}.sv $L/ot_pdie_serdes_locksafe.sv \
    $L/col/ot_pdie_serdes_col.sv $M/ot_sram_1r1w2c_64x546_m1/ot_sram_1r1w2c_64x546_m1.v \
    $M/ot_sram_1r1w_32x546_m1/ot_sram_1r1w_32x546_m1.v
}
KIT="OT_KP4_DEC_HARD OT_S81_SERDES_TXPIPE OT_S81_SERDES_RXPIPE OT_S81_SERDES_RXNEG OT_S81_KP4_AM_FACE3 OT_S81_RCK_RELAY4
 OT_S81_SERDES_RM_RPC8 OT_S81_SERDES_BOOT_RELEASE3 OT_S81_LPL_CHUNK OT_S81_SERDES_RM_LOCAL_EMPTY8 OT_S81_SERDES_RM_WPL8
 OT_S81_KP4_AMOK_PIPE OT_S81_SERDES_TXL4 OT_S81_KP4_ENC_PW16 OT_S81_LPL_MIDVLD OT_S81_DCHN_KLOCK OT_S81_KP4_SYN_NG12
 OT_S81_KP4_SYN_SCOPY OT_S81_KP4_ENC_LA OT_S81_SERDES_RM_BANKWRITE OT_S81_SERDES_RST_TREE"
go() { # name expect decoder defines...
  local n=$1 want=$2 dec=$3 got=FAIL; shift 3
  verilator --binary --timing -j 4 -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-UNOPTFLAT -Wno-MULTITOP +incdir+$L \
    --top-module tb_s81_pdie_link "${@/#/-D}" -GSERDES=1 --Mdir "$D/$n" -o tb $(src "$dec") $L/tb_s81_pdie_link.sv > "$D/$n.build" 2>&1 \
    || { echo "$n BUILD_FAIL"; tail -5 "$D/$n.build"; exit 1; }
  "$D/$n/tb" +verilator+seed+11 > "$D/$n.run" 2>&1 || true
  grep -q '^TB_S81_PDIE_LINK .* PASS' "$D/$n.run" && got=PASS
  echo "$n $got (want $want) $(grep -m1 '^TB_S81_PDIE_LINK' "$D/$n.run" || true)"
  [ $got = $want ]
}
go am3_only PASS $DEC OT_S81_KP4_AM_FACE3
go am3_kit PASS $DEC $KIT
go am3_unconnected FAIL "$D/dec_unconnected.sv" $KIT
echo FLAT_AM3_BENCH PASS
