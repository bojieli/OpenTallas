#!/usr/bin/env bash
# run_kp4_dsyn_stn_bench.sh MODE OUTDIR: S81-ROWS-R2/SERDES 12-01 gate of OT_S81_SERDES_INCORE_STN (ot_s81_kp4_dsyn STN=1 = STN=0 delayed 2 clocks)
# MODE: base (PASS, AMPIPE 1 + AM_FACE3 as the kit) | direct (PASS, AMPIPE 0) | mutdut (STN=0 dut: FAIL) | mutword (STN_MUT_WORD: FAIL) | mutfsm (STN_MUT_FSM: FAIL)
# Simulator: verilator (default, fleet tool dir; iverilog 12 cannot elaborate the dsyn port arrays: SIM=iverilog is unsupported).  usage: run_kp4_dsyn_stn_bench.sh MODE OUTDIR
set -u
mode=${1:?base|direct|mutdut|mutword|mutfsm}; out=${2:?outdir}; mkdir -p "$out"
R=$(cd "$(dirname "$0")/../.." && pwd); L=$R/rtl/dsrom_sys/s81_link
d="-DOT_S81_KP4_AM_FACE3"; g=""
case $mode in base) ;; direct) g="A_PIPE=0";; mutdut) g="MUT_B=1";; mutword) d="$d -DSTN_MUT_WORD";; mutfsm) d="$d -DSTN_MUT_FSM";; *) echo "STN BAD_MODE"; exit 2;; esac
srcs="$L/ot_s81_kp4_common.sv $L/ot_s81_kp4_enc.sv $L/ot_s81_kp4_bm.sv $L/ot_s81_kp4_dsyn.sv $L/tb_s81_kp4_dsyn_stn.sv"
pre=""; [ "$mode" = mutdut ] || [ "$mode" = mutword ] || [ "$mode" = mutfsm ] || true
export PATH=/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin:$PATH
if [ "${SIM:-verilator}" = verilator ]; then
  gg=""; [ -n "$g" ] && gg="-G${g%%=*}=${g##*=}"
  verilator --binary --timing -j ${KP4_J:-8} -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-UNOPTFLAT -Wno-MULTITOP +incdir+$L \
    --top-module tb_s81_kp4_dsyn_stn $d $gg --Mdir "$out/obj" -o tb $srcs > "$out/build.log" 2>&1 || { echo "STN BUILD_FAIL"; tail -5 "$out/build.log"; exit 2; }
  "$out/obj/tb" +verilator+seed+${KP4_SEED:-11} > "$out/run.log" 2>&1
else
  gg=""; [ -n "$g" ] && gg="-Ptb_s81_kp4_dsyn_stn.$g"
  iverilog -g2012 -I "$L" $d $gg -s tb_s81_kp4_dsyn_stn -o "$out/tb.vvp" $srcs > "$out/build.log" 2>&1 || { echo "STN BUILD_FAIL"; tail -5 "$out/build.log"; exit 2; }
  vvp -n "$out/tb.vvp" > "$out/run.log" 2>&1
fi
grep '^ERR' "$out/run.log" | head -3
grep '^TB_S81_KP4_DSYN_STN' "$out/run.log" | tail -2
grep -q '^TB_S81_KP4_DSYN_STN PASS$' "$out/run.log"
