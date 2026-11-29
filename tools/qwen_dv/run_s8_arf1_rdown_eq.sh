#!/usr/bin/env bash
# QC-R3-FW: bench for OT_ARF_RDOWN (zero-cycle registered arf_last).  Primary = old vs new cycle-exact random equivalence;
# the existing tb_arf1 must also pass with the define.  Mutant (new form terminal count off by one) must be caught.
set -euo pipefail
out=${1:-bench_s8_arf1_rdown};mkdir -p "$out"
S=rtl/qwen_dv/s5/s8/qfd_dv_s8_fdn_arf1.sv
base=(rtl/qwen_dv/s5/s8/qfd_dv_s8_kept.sv rtl/qwen_dv/s5/s6/qfd_dv_s6_leaves.sv)
iverilog -g2012 -E -DOT_ARF_RDOWN -o "$out/new_pp.sv" "$S"
sed 's/module qfd_dv_s8_fdn_arf1 /module qfd_dv_s8_fdn_arf1_rd /' "$out/new_pp.sv" > "$out/new_rd.sv"
iverilog -g2012 -s tb_arf1_eq -o "$out/eq" "$S" "$out/new_rd.sv" "${base[@]}" tools/qwen_dv/tb_arf1_eq.sv > "$out/build.log" 2>&1
vvp "$out/eq" | tee "$out/eq.log" | tail -3
grep -q '^PASS ARF RDOWN eq' "$out/eq.log"
iverilog -g2012 -DOT_ARF_RDOWN -s tb_arf1 -o "$out/tb1" "$S" "${base[@]}" rtl/test/qwen_dv/s8/tb_arf1.sv > "$out/build1.log" 2>&1
vvp "$out/tb1" > "$out/tb1.log" 2>&1; cat "$out/tb1.log"
grep -q "^PASS ARF1" "$out/tb1.log" && ! grep -qi "fatal\|error" "$out/tb1.log"
sed "s/arf_last_q<=(arf_rem==16'd1)/arf_last_q<=(arf_rem==16'd2)/" "$out/new_rd.sv" > "$out/mut_rd.sv"
iverilog -g2012 -s tb_arf1_eq -o "$out/mut" "$S" "$out/mut_rd.sv" "${base[@]}" tools/qwen_dv/tb_arf1_eq.sv > "$out/build_m.log" 2>&1
if vvp "$out/mut" > "$out/mut.log" 2>&1; then echo 'TERMINAL-COUNT MUTANT ESCAPED'; exit 1; fi
echo 'PASS rdown eq + tb_arf1 + mutant caught'
