#!/bin/bash
# run_rd_pv.sh OUT: RD-KV-PV benches (Verilator).  Positive runs must PASS, planted mutants must FAIL / DIFFER.
# env VERILATOR; OT_RD_LINK = path of rtl/common/ot_rd_link.sv (lane RD-CONTRACT) until it is on main.
set -u
O=$1; mkdir -p "$O"; VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
LINK=${OT_RD_LINK:-rtl/common/ot_rd_link.sv}
F="--binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Wno-WIDTH --build-jobs ${BUILD_JOBS:-16}"
CTL="rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv rtl/qwen_sys/kv_pv_rd_20261227/ot_qwen_tp8_pv_wide_ctl_tbf_ii.sv rtl/lib/ot_rst_relay_bounded32.sv"
rc=0
note(){ echo "$1" | tee -a "$O/summary.txt"; }
for II in 1 2; do
 $VL $F --top-module tb_rd_ctl_eq -GII=$II --Mdir "$O/ctl$II" $CTL rtl/test/kv_pv_rd_1227/tb_rd_ctl_eq.sv > "$O/ctl$II.build" 2>&1 || { note "FAIL build ctl$II"; exit 1; }
 l=$("$O/ctl$II/Vtb_rd_ctl_eq" | grep ^CTL_EQ); note "$l"
 want=SAME; [ $II = 2 ] && want=DIFFER; case "$l" in *" $want") ;; *) rc=1;; esac
done
PF="$LINK rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_pair.sv rtl/qwen_sys/kv_pv_rd_20261227/ot_qwen_tp8_pv_wide_pair_rd.sv rtl/hdc/nearhbm/ot_qwen_tp8_pv16_slice_gen.sv rtl/hdc/nearhbm/ot_qwen_tp8_pv_slice_lc_gen.sv rtl/hdc/nearhbm/ot_qwen_nearhbm_prod.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fpu.sv physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v rtl/test/kv_pv_rd_1227/tb_qwen_tp8_pv_wide_pair_rd.sv"
build(){ # name defines params; an existing binary is kept
 [ -x "$O/$1/Vtb_qwen_tp8_pv_wide_pair_rd" ] && return 0
 $VL $F --hierarchical --top-module tb_qwen_tp8_pv_wide_pair_rd $2 $3 --Mdir "$O/$1" tools/qwen_attention_native/rate_1015/pv_pair_bench.vlt $CTL $PF > "$O/$1.build" 2>&1 || { note "FAIL build $1"; rc=1; return 1; }; }
run(){ # name T pair expect plusargs
 v="$O/vec_$2_$3"; [ -f "$v/gold.hex" ] || python3 tools/qwen_attention_native/rate_1015/pv_pair_ref.py --ctx $2 --pair $3 --seed $2 --out "$v" >/dev/null || { note "FAIL golden"; rc=1; return; }
 l=$("$O/$1/Vtb_qwen_tp8_pv_wide_pair_rd" +VEC="$v" +CTX=$2 ${5:-} | grep -E "^PV_PAIR_RD" | tail -1); note "$1 T=$2 ${5:-} $l"
 case "$l" in "PV_PAIR_RD $4"*) ;; *) note "UNEXPECTED $1 T=$2 want $4"; rc=1;; esac; }
# the pair builds are slow and single-threaded each: build them side by side, then run
for P in 0 1; do build off_p$P "" "-GPAIR=$P" & build on_p$P "+define+OT_RD_SLICE" "-GPAIR=$P" & done
for M in 1 2 3; do build mut$M "+define+OT_RD_SLICE" "-GMUTL=$M" & done
wait
for P in 0 1; do
 for T in 1 300 1000 2049; do run off_p$P $T $P PASS; done
 for T in 1 129 300 1000 2049 4097; do run on_p$P $T $P PASS; done
done
run on_p0 1000 0 FAIL +NOFIA
for M in 1 2 3; do run mut$M 1000 0 FAIL; done
grep -q "FAIL build\|UNEXPECTED" "$O/summary.txt" && rc=1
note "RD_PV exit $rc"; exit $rc
