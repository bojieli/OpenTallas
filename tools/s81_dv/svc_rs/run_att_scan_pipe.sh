#!/usr/bin/env bash
# PVSO-ATT-SCAN: dsdv_svc_att without (reference) and with -DOT_SVC_ATT_RDPIPE / -DOT_SVC_ATT_SCPIPE, latency-aware
# lock-step (tb_svc_att_scan_pipe).  Run from the repo root:  run_att_scan_pipe.sh OUT_DIR
#   CFG=rd    RDPIPE only: every output also equal on every cycle (cycle-exact)
#   CFG=sc    RDPIPE + SCPIPE (default): equal in order, one stage later
#   CFG=rst   RDPIPE + RSTPIPE: cycle-exact when the inputs are idle for two edges after the as-built release
#   CFG=fan   RDPIPE + SCPIPE + SCFAN;  CFG=all  fan + RSTPIPE
#   CFG=mut_fan | mut_fanq | mut_rst | mut_rst2   negative controls of SCFAN and RSTPIPE: each must FAIL
#   CFG=mut_occ | mut_bank | mut_rd   negative controls (occupancy without the stage entry; FIFO bank from the
#             unregistered sid; RDPIPE head register not loaded on a push into an empty FIFO): each must FAIL
# Plusargs in ARGS, seeds in SEEDS.
set -euo pipefail
O=$(realpath -m "$1"); SEEDS=${SEEDS:-"1 2 3"}; ARGS=${ARGS:-}; CFG=${CFG:-sc}
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
source tools/s81_dv/svc_rs/rs_files.sh
mkdir -p "$O"
A=rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv
# reference: the module dsdv_svc_att only, renamed, with the two new switches bound to names nobody defines
python3 - "$A" "$O/dsdv_svc_att_ref.sv" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
a = s.index("module dsdv_svc_att #(")
b = s.index("\nendmodule", a) + len("\nendmodule\n")
pre = s[:a]
body = s[a:b].replace("module dsdv_svc_att #(", "module dsdv_svc_att_ref #(", 1)
out = re.sub(r"OT_SVC_ATT_(RDPIPE|SCPIPE|SCFAN|RSTPIPE)", r"OTREF_SVC_ATT_\1", pre + body)
open(sys.argv[2], "w").write(out)
PY
EXACT=0
FAN=(-DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_SCPIPE -DOTP_SVC_ATT_SCPIPE -DOT_SVC_ATT_SCFAN -DOTP_SVC_ATT_SCFAN)
case $CFG in
  rd)       DEF=(-DOT_SVC_ATT_RDPIPE); EXACT=1 ;;
  sc)       DEF=(-DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_SCPIPE -DOTP_SVC_ATT_SCPIPE) ;;
  mut_occ)  DEF=(-DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_SCPIPE -DOTP_SVC_ATT_SCPIPE -DOT_SVC_ATT_SCPIPE_MUT) ;;
  mut_bank) DEF=(-DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_SCPIPE -DOTP_SVC_ATT_SCPIPE -DOT_SVC_ATT_SCPIPE_MUT2) ;;
  mut_rd)   DEF=(-DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_SCPIPE -DOTP_SVC_ATT_SCPIPE -DOT_SVC_ATT_RDPIPE_MUT2) ;;
  rst)      DEF=(-DOT_SVC_ATT_RDPIPE -DOT_SVC_ATT_RSTPIPE); EXACT=1 ;;
  fan)      DEF=("${FAN[@]}") ;;
  all)      DEF=("${FAN[@]}" -DOT_SVC_ATT_RSTPIPE) ;;
  mut_fan)  DEF=("${FAN[@]}" -DOT_SVC_ATT_SCFAN_MUT) ;;
  mut_fanq) DEF=("${FAN[@]}" -DOT_SVC_ATT_SCFAN_MUT2) ;;
  mut_rst)  DEF=("${FAN[@]}" -DOT_SVC_ATT_RSTPIPE -DOT_SVC_ATT_RSTPIPE_MUT) ;;
  mut_rst2) DEF=("${FAN[@]}" -DOT_SVC_ATT_RSTPIPE -DOT_SVC_ATT_RSTPIPE_MUT2) ;;
  *) echo "CFG $CFG"; exit 2 ;;
esac
SRC=(); for f in "${RS_SRC[@]}"; do [ "$f" = "$D/dsdv_svc_rs.sv" ] || SRC+=("$f"); done
printf "%s\n" "${SRC[@]}" | grep -qx "$A" || SRC+=("$A")
SRC+=(rtl/hdc/v41x/ot_s81c_attn_hcore.sv rtl/hdc/v41x/ot_s81c_attn_hcore_h8.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv)
M=physical/asap7_memory_macros_v2
FL=(-Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --unroll-count 64 --unroll-limit 131072 -I"$D"
  -DOT_SVC_ALLQ -DOT_SVC_H8 -DOT_SVC_H8_REUSE_RT2 -DOT_ATTN_HCORE -DOT_S81C_HCORE_CTLA -DOT_S81C_HCORE_RST_TIMED -DSU_SMU_T
  -DOT_SVC_ATT_MEM_MACRO -DOT_SVC_BCAST -DSP_EXACT=$EXACT "${DEF[@]}" "${RS_DEF[@]}"
  "$O/dsdv_svc_att_ref.sv"
  rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_ar.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_la.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_lr.sv
  $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v
  rtl/lib/ot_reset_sync.sv "${SRC[@]}" "${RS_LIB[@]}" rtl/dsrom_sys/s81_dv/svc_rs/tb_svc_att_scan_pipe.sv)
"$VL" --binary --top-module tb_svc_att_scan_pipe -Mdir "$O/obj" -j 16 -CFLAGS -O1 "${FL[@]}" > "$O/build.log" 2>&1 \
  || { grep -m20 -E "%Error|%Warning-MODDUP" "$O/build.log"; tail -5 "$O/build.log"; exit 1; }
pids=()
for s in $SEEDS; do
  "$O/obj/Vtb_svc_att_scan_pipe" +seed=$s $ARGS > "$O/run_s$s.log" 2>&1 &
  pids+=("$!")
done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
for s in $SEEDS; do
  echo "== seed $s"
  grep -E "^SCAN_PIPE|^FIRST_MISMATCH|^COUNT_MISMATCH|^TIMEOUT|^FAIL" "$O/run_s$s.log" | cut -c1-600 | head -8 || true
  grep -q "^SCAN_PIPE_VERDICT PASS " "$O/run_s$s.log" || rc=1
done
exit "$rc"
