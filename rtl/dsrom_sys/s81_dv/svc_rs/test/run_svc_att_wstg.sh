#!/usr/bin/env bash
# FUND-SVCATT: build + run the OT_SVC_ATT_WSTG exact bench (tb_dsdv_svc_att_wstg).  usage (repo root):
#   rtl/dsrom_sys/s81_dv/svc_rs/test/run_svc_att_wstg.sh OUT [arm ...]
# arms: {off,on}_{mac,rd,flop}: mac = -DOT_SVC_ATT_MEM_MACRO (the kit form), rd = mac + RDPIPE + LOOPX, flop = behavioral
# arrays; on = + -DOT_SVC_ATT_WSTG (run-time mutants +WSMUT).  Then att_wstg_check.py.  BUILD_ONLY / CHECK_ONLY=1.
set -uo pipefail
O=$(realpath -m "$1"); shift; ARMS=${*:-"off_mac on_mac off_rd on_rd"}
VL=${VL:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; J=${J:-8}
source tools/s81_dv/svc_rs/rs_files.sh
M=physical/asap7_memory_macros_v2; mkdir -p "$O"
SRC=(); for f in "${RS_SRC[@]}"; do [ "$f" = "$D/dsdv_svc_rs.sv" ] || SRC+=("$f"); done
SRC+=(rtl/hdc/v41x/ot_s81c_attn_hcore.sv rtl/hdc/v41x/ot_s81c_attn_hcore_h8.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv
  $D/dsdv_svc_mem_ar.sv $D/dsdv_svc_mem_la.sv $D/dsdv_svc_mem_lr.sv $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v
  $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v)
if [ "${CHECK_ONLY:-0}" != 1 ]; then
for a in $ARMS; do
  DEF=()
  case $a in *_mac) DEF=(-DOT_SVC_ATT_MEM_MACRO);; *_rd) DEF=(-DOT_SVC_ATT_MEM_MACRO -DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_LOOPX);; *) ;; esac
  case $a in on_mac|on_rd|on_flop) DEF+=(-DOT_SVC_ATT_WSTG -DOT_SVC_ATT_WSTG_MUTSEL);; esac
  S=("${SRC[@]}")
  case $a in *_kit)                      # the KIT's att (row overlay OT_SVC_ATT_LAND_SRAM, not on main); KITDIR = att.kit.sv, att.sv, mem_ar
      DEF=(-DOT_SVC_ATT_MEM_MACRO -DOT_SVC_ATT_LAND_SRAM); K=${KITDIR:?KITDIR}
      case $a in on_*) A=$K/dsdv_svc_att.sv;; *) A=$K/dsdv_svc_att.kit.sv;; esac
      S=(); for f in "${SRC[@]}"; do case $f in */dsdv_svc_att.sv) S+=($A);; */dsdv_svc_mem_ar.sv) S+=($K/dsdv_svc_mem_ar.sv);; *) S+=($f);; esac; done;; esac
  case $a in on_kit) DEF+=(-DOT_SVC_ATT_WSTG -DOT_SVC_ATT_WSTG_MUTSEL);; esac
  [ -x $O/$a/obj/Vtb_dsdv_svc_att_wstg ] && continue
  mkdir -p $O/$a
  /usr/bin/time -v $VL --binary --timing --top-module tb_dsdv_svc_att_wstg -Mdir $O/$a/obj -j $J -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD \
    -Wno-MULTIDRIVEN --unroll-count 16 --unroll-limit 131072 -CFLAGS -O1 -I$D -DOT_SVC_ALLQ -DOT_SVC_H8 -DOT_SVC_H8_REUSE_RT2 \
    -DOT_ATTN_HCORE -DOT_S81C_HCORE_CTLA -DOT_S81C_HCORE_RST_TIMED "${RS_DEF[@]}" "${DEF[@]}" "${S[@]}" "${RS_LIB[@]}" \
    $D/test/tb_dsdv_svc_att_wstg.sv > $O/$a/build.log 2>&1 || { echo "BUILD_FAIL $a"; grep -m10 -A4 '^%Error' $O/$a/build.log; tail -5 $O/$a/build.log; exit 1; }
  echo "built $a peak_kb=$(grep 'Maximum resident' $O/$a/build.log | awk '{print $NF}')"
done
fi
[ "${BUILD_ONLY:-0}" = 1 ] && exit 0
sha256sum $D/dsdv_svc_att.sv $D/test/tb_dsdv_svc_att_wstg.sv tools/s81_dv/svc_rs/att_wstg_check.py > $O/sources.sha256
python3 tools/s81_dv/svc_rs/att_wstg_check.py $O
