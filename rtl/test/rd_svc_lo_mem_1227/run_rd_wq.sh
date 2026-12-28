#!/usr/bin/env bash
# run_rd_wq.sh OUTDIR [variant ...]   variants: base (PASS), mut1..mut4 (tile mutants, FAIL), mutpend (reads pass a write
# in flight, FAIL).  BASE_REF = git ref of the pristine dsdv_svc_att.sv (default origin/main).  Prints RDWQ_GATE.
set -u
R=$(cd "$(dirname "$0")/../../.." && pwd); mkdir -p "$1"; O=$(cd "$1" && pwd); shift; VARS=${*:-"base mut1 mut2 mut3 mut4 mutpend"}
VL=${VL:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
cd "$R" || exit 2
D=rtl/dsrom_sys/s81_dv/svc_rs
ren() { sed -e "s/^module dsdv_svc_att #(/module att_$1 #(/" -e "s/dsdv_pv_source_identity/pvsi_$1/g"; }
git show "${BASE_REF:-origin/main}:$D/dsdv_svc_att.sv" | ren a > "$O/att_a.sv"
ren c < $D/dsdv_svc_att.sv > "$O/att_c.sv"
ren b < $D/dsdv_svc_att.sv > "$O/att_b.sv"
echo '`define OT_RDMEM_WQ' > "$O/def_on.sv"
awk '/^module ot_hdc_v41x_attn_s\y/{p=1} p{print} p&&/^ *\);/{print "endmodule"; exit}' rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv > "$O/eng_stub.sv"
SRC="rtl/common/ot_rd_link.sv $O/eng_stub.sv rtl/hdc/v41x/ot_hdc_v41x_kreg.sv rtl/hdc/ot_hdc_delay.sv
 physical/asap7_memory_macros/ot_sram_1r1w_256x256_m2_r2c2/ot_sram_1r1w_256x256_m2_r2c2.v
 physical/asap7_memory_macros_v2/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v
 $O/att_a.sv $O/att_c.sv $O/def_on.sv $O/att_b.sv $D/dsdv_svc_wqt.sv $D/test/tb_rd_wq.sv"
bad=0
for v in $VARS; do
  case $v in base) X="";; mutpend) X=-DOT_RDMEM_WQ_MUT_PEND;; mut*) X=-DOT_RDMEM_WQ_MUT=${v#mut};; *) echo "variant? $v"; exit 2;; esac
  $VL --binary --timing -j 8 --build-jobs 8 -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-TIMESCALEMOD -DOT_RD_SLICE $X \
    --top-module tb_rd_wq -Mdir "$O/obj_$v" $SRC > "$O/build_$v.log" 2>&1 || { echo "BUILD_FAIL $v"; grep '%Error' "$O/build_$v.log" | head; bad=1; continue; }
  for s in ${SEEDS:-1 2 3}; do
    "$O/obj_$v/Vtb_rd_wq" +seed=$s > "$O/run_${v}_s$s.log" 2>&1
    l=$(grep -h '^RDWQ ' "$O/run_${v}_s$s.log" | tail -1); echo "$v: $l"
    if [ "$v" = base ]; then case "$l" in *verdict=PASS) ;; *) bad=1;; esac
    else case "$l" in *verdict=FAIL) ;; *) echo "MUTANT_NOT_CAUGHT $v s$s"; bad=1;; esac; fi
  done
done
[ $bad = 0 ] && echo "RDWQ_GATE PASS" || echo "RDWQ_GATE FAIL"; exit $bad
