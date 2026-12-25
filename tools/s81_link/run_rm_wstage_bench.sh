#!/usr/bin/env bash
# S81-SERDES2 12-09: bench of the RM_WSTAGE form of ot_s81_rate_match_rt (rtl/dsrom_sys/s81_link/col/ot_pdie_serdes_col.sv).
# usage: run_rm_wstage_bench.sh MODE OUTDIR      (mutants are applied to a COPY in OUTDIR and verified to have landed)
#   base          BANKWRITE form, no WSTAGE            -> PASS (same data + pointer checks; wp_g1 and mem exist in both forms)
#   wstage        RM_WSTAGE form                       -> RM_WSTAGE_BENCH PASS
#   mut_slice     one enable slice never written       -> FAIL (data)
#   mut_early_wp  write pointer published without the extra wclk -> FAIL (pointer-timing check; the data check alone passes)
set -u
mode=${1:?base|wstage|mut_slice|mut_early_wp}; out=${2:?fresh output directory}; mkdir -p "$out"
R=$(cd "$(dirname "$0")/../.." && pwd); L=$R/rtl/dsrom_sys/s81_link/col
awk '/^module ot_s81_rate_match_rt/{p=1} p{print} p&&/^endmodule/{exit}' "$L/ot_pdie_serdes_col.sv" > "$out/rm.sv"
[ -s "$out/rm.sv" ] || { echo "RM_WSTAGE_BENCH NO_MODULE"; exit 2; }
mut() { python3 - "$out/rm.sv" "$1" "$2" <<'PY' || { echo "RM_WSTAGE_BENCH MUTANT_NOT_APPLIED $mode"; exit 2; }
import sys
p, a, b = sys.argv[1:]
t = open(p).read(); assert t.count(a) == 1, a; open(p, "w").write(t.replace(a, b))
PY
}
D="-DOT_S81_SERDES_RM_RPC8 -DOT_S81_SERDES_RM_LOCAL_EMPTY8 -DOT_S81_SERDES_RM_WPL8 -DOT_S81_SERDES_RM_BANKWRITE"
case $mode in
  base) ;;
  wstage) D="$D -DOT_S81_SERDES_RM_WSTAGE";;
  mut_slice) D="$D -DOT_S81_SERDES_RM_WSTAGE"; mut 'we_q <= wrst_n && bank_push;' 'we_q <= wrst_n && bank_push && !(write_bank==2 && ws==3);';;
  mut_early_wp) D="$D -DOT_S81_SERDES_RM_WSTAGE"; mut 'wp_g1 <= wp_g_pub;' 'wp_g1 <= wp_g;';;
  *) echo "RM_WSTAGE_BENCH BAD_MODE $mode"; exit 2;;
esac
tb="$L/tb_s81_rm_wstage.sv"
iverilog -g2012 -s tb_s81_rm_wstage $D -o "$out/sim.vvp" "$tb" "$out/rm.sv" > "$out/build.log" 2>&1 || { echo "RM_WSTAGE_BENCH BUILD_FAIL"; tail -5 "$out/build.log"; exit 2; }
vvp -n "$out/sim.vvp" > "$out/run.log" 2>&1
grep -E '^(MISMATCH|POINTER|COUNT|FAULT)' "$out/run.log" | head -4
line=$(grep '^TB_S81_RM_WSTAGE' "$out/run.log" | tail -1); echo "$line"
case "$line" in *" PASS "*) echo "RM_WSTAGE_BENCH PASS mode=$mode";; *) echo "RM_WSTAGE_BENCH FAIL mode=$mode"; exit 1;; esac
