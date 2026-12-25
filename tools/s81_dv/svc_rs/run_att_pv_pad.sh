#!/usr/bin/env bash
# SVC-RTL 12-25: the P.V pad and start offset of -DOT_SVC_GDX (tb_svc_att_pv_pad.sv).  Red control: ARGS="... +neighbour=1" must FAIL.
# Run from the repo root:  run_att_pv_pad.sh OUT_DIR   (SEEDS, ARGS="+pad=124 +gdx=196").  Needs about 40 GB for the build.
set -euo pipefail
O=$(realpath -m "$1"); SEEDS=${SEEDS:-"1 2 3"}; ARGS=${ARGS:-}
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
source tools/s81_dv/svc_rs/rs_files.sh
mkdir -p "$O"
A=rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv
SRC=(); for f in "${RS_SRC[@]}"; do [ "$f" = "$D/dsdv_svc_rs.sv" ] || SRC+=("$f"); done
printf "%s\n" "${SRC[@]}" | grep -qx "$A" || SRC+=("$A")
SRC+=(rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv ./rtl/dsrom_sys/s81_dv/ot_s81_svc_merge_h4.sv rtl/hdc/v41x/ot_s81c_attn_hcore.sv rtl/hdc/v41x/ot_s81c_attn_hcore_h8.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv)
M=physical/asap7_memory_macros_v2
# the stage set V3 with the relay taps of t3
STG=${STG--DOT_SVC_ATT_LAND_SRAM -DOT_SVC_BCAST -DOT_SVC_EIX=24 -DOT_SVC_ENG_XS -DOT_SVC_LSX=15 -DOT_SVC_MERGE_H4 -DOT_SVC_MWX=13 -DOT_SVC_PBX=15 -DOT_SVC_PTAP_D=14 -DOT_SVC_PVX=13 -DOT_SVC_SELX=15 -DOT_SVC_SETAP_D=18 -DOT_SVC_SRL=16 -DOT_SVC_SRX=16 -DOT_SVC_SRXA=31182 -DOT_SVC_TGX=10 -DOT_SVC_WTX=12 -DOT_SVC_XSX=12}
FL=(-Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --unroll-count 64 --unroll-limit 131072 -I"$D"
  -DOT_SVC_ALLQ -DOT_SVC_H8 -DOT_SVC_H8_REUSE_RT2 -DOT_ATTN_HCORE -DOT_S81C_HCORE_CTLA -DOT_S81C_HCORE_RST_TIMED -DSU_SMU_T
  -DOT_SVC_ATT_MEM_MACRO -DOT_SVC_GDX -DOT_SVC_NATIVE_RT2_CALENDAR $STG "${RS_DEF[@]}"
  rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_ar.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_la.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_lr.sv
  $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v
  "${SRC[@]}" "${RS_LIB[@]}" rtl/dsrom_sys/s81_dv/svc_rs/tb_svc_att_pv_pad.sv)
if [ "${LINT:-0}" = 1 ]; then
  "$VL" --lint-only --timing --top-module tb_svc_att_pv_pad "${FL[@]}" > "$O/lint.log" 2>&1; rc=$?
  grep -E "%Error" "$O/lint.log" | head -40; echo "LINT_RC $rc"; exit $rc
fi
if [ ! -x "$O/obj/Vtb_svc_att_pv_pad" ]; then
  /usr/bin/time -v "$VL" --binary --top-module tb_svc_att_pv_pad -Mdir "$O/obj" -j 16 -CFLAGS -O1 "${FL[@]}" > "$O/build.log" 2>&1 \
    || { tail -30 "$O/build.log"; exit 1; }
fi
pids=()
for s in $SEEDS; do
  "$O/obj/Vtb_svc_att_pv_pad" +seed=$s $ARGS > "$O/run_s$s.log" 2>&1 &
  pids+=("$!")
done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
for s in $SEEDS; do
  echo "== seed $s"
  grep -E "^PROG|^PVPAD|^FIRST_MISMATCH|^  |^PASS|^FAIL|^CAUGHT|^MISSED|^TIMEOUT" "$O/run_s$s.log" || true
  grep -q "^PVPAD_VERDICT PASS " "$O/run_s$s.log" || rc=1
done
exit "$rc"
