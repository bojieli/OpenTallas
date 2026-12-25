#!/usr/bin/env bash
# SLE-CTL-RTL: qfd_dv_s8_rp1_la (pad look-ahead form) against qfd_dv_s8_rp1, cycle exact, plus mutants that must fail.
# usage: tools/qwen_dv/run_s8_rp1_la.sh [OUT_DIR] [CYCLES per run]      (from the repository root; iverilog + vvp)
# Runs in parallel: PRE 1 / 2 / 3 / 6 with NC 536, PRE 2 and 3 with NC 1038, two seeds each; then four mutants of the
# leaf at PRE 2 (a mutant passes = the bench is blind = exit 1).
set -uo pipefail
out=${1:-bench_s8_rp1_la}; cyc=${2:-6000}
mkdir -p "$out"
la=tools/die_plan/pad_lookahead/qfd_dv_s8_rp1_la.sv
rest=(rtl/qwen_dv/s5/s8/qfd_dv_s8_rp1.sv rtl/qwen_dv/s5/s8/qfd_dv_s8_crh_rp1.sv rtl/qwen_dv/s5/s8/qfd_dv_s8_kept.sv rtl/qwen_dv/s5/qfd_dv_s5_leaves.sv rtl/qwen_dv/s5/qfd_dv_s5_vm8x.sv rtl/test/qwen_dv/s5/sram_models_nofatal.sv rtl/test/qwen_dv/s8/tb_rp1_la.sv)
run() {   # name la-file PRE NC SEED
  iverilog -g2012 -s tb_rp1_la -P tb_rp1_la.PRE="$3" -P tb_rp1_la.NC="$4" -P tb_rp1_la.SEED="$5" -P tb_rp1_la.CYC="$cyc" \
    -o "$out/$1.vvp" "$2" "${rest[@]}" > "$out/$1.build.log" 2>&1 || { echo "BUILD FAILED $1"; return 3; }
  vvp "$out/$1.vvp" > "$out/$1.log" 2>&1
}
names=(); pids=()
for cfg in "1 536" "2 536" "3 536" "6 536" "2 1038" "3 1038"; do
  set -- $cfg
  for seed in 1 2; do
    n="pre$1_nc$2_s$seed"; run "$n" "$la" "$1" "$2" "$seed" & pids+=($!); names+=("$n")
  done
done
# mutants: one matching delay dropped / added
sed 's/qfd_s8k_la_dly #(.W(1024),.D(PRE)) u_twd/qfd_s8k_la_dly #(.W(1024),.D(PRE-1)) u_twd/' "$la" > "$out/mut_tw_short.sv"
sed 's/always @(posedge ck) p <= p_d;/reg p0; always @(posedge ck) begin p0 <= p_d; p <= p0; end/' "$la" > "$out/mut_sel_late.sv"
sed 's/qfd_s8k_la_dly #(.W(PRE_NC),.D(PRE)) u_ca/qfd_s8k_la_dly #(.W(PRE_NC),.D(PRE+1)) u_ca/' "$la" > "$out/mut_ctl_long.sv"
sed 's/qfd_s8k_la_dly #(.W(512),.D(PRE)) u_dlo/qfd_s8k_la_dly #(.W(512),.D(PRE-1)) u_dlo/' "$la" > "$out/mut_data_short.sv"
sed 's/qfd_s8k_la_dly #(.W(27),.D(PRE)) u_twc/qfd_s8k_la_dly #(.W(27),.D(PRE-1)) u_twc/' "$la" > "$out/mut_twctl_short.sv"
muts=(mut_tw_short mut_sel_late mut_ctl_long mut_data_short mut_twctl_short); mpids=()
for m in "${muts[@]}"; do
  cmp -s "$la" "$out/$m.sv" && { echo "MUTANT $m did not change the source"; exit 1; }
  run "$m" "$out/$m.sv" 2 536 1 & mpids+=($!)
done
rc=0
for i in "${!names[@]}"; do
  wait "${pids[$i]}"; r=$?
  grep -h '^COUNTS\|^PASS\|^FAIL' "$out/${names[$i]}.log" | sed "s/^/${names[$i]}: /"
  if [ $r != 0 ] || ! grep -q '^PASS rp1_la' "$out/${names[$i]}.log"; then echo "FAILED ${names[$i]}"; rc=1; fi
done
for i in "${!muts[@]}"; do
  wait "${mpids[$i]}"; r=$?
  grep -h '^FAIL\|^PASS' "$out/${muts[$i]}.log" | sed "s/^/${muts[$i]}: /"
  if [ $r = 0 ] || ! grep -q '^FAIL rp1_la.*mismatching' "$out/${muts[$i]}.log"; then echo "MUTANT ESCAPED ${muts[$i]}"; rc=1; fi
done
[ $rc = 0 ] && echo "PASS rp1_la equal to rp1 in ${#names[@]} runs of $cyc cycles; ${#muts[@]} mutants caught"
exit $rc
