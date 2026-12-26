#!/bin/bash
# LEP-PERR-ST bench: PERR_ST 1 against 0 (all outputs equal, sticky fault one edge later), the unmodified source (its HASH line must
# equal the one of the first case), and one mutant (must FAIL).   Usage: head_lep_perr_st_bench.sh KIT_RTL_DIR WORK_DIR
# KIT_RTL_DIR = rtl/ of a generated hd_lep0N kit.  Exit 0 only when every verdict is the expected one.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd); R=$(cd "$1" && pwd); mkdir -p "$2"; cd "$2"
export PATH=$HOME/.local/opentallas-tools/bin:$PATH
O=$R/ot_s81hd_lep0N_split_tx_io_stages.sv; bad=0
python3 -I "$HERE/head_lep_perr_st.py" "$O" off.sv --perr-st 0 && cmp "$O" off.sv && echo "OFF byte-identical" || bad=1
python3 -I "$HERE/head_lep_perr_st.py" "$O" on.sv --perr-st 1 || exit 1
L=$(cd "$R"; ls *.sv | grep -vE 'lep0N|lep_pair' | sed "s|^|$R/|")
run() {  # name expect source defines...
  local n=$1 exp=$2 f=$3; shift 3
  verilator --binary --timing -j 4 --build-jobs 8 -Wno-fatal -Wno-lint -Wno-style --top-module tb_head_lep_perr_st --Mdir "c_$n" \
    -DSYNTHESIS -DOT_COLL_NATIVE32 -DOT_COLL_NATIVE32_OFF -DOT_HEAD_LEP_EAST_RX_NZ_PREDICT "$@" $L "$f" \
    "$HERE/testdata/perr_st/sram_sim.v" "$ROOT/rtl/dsrom_sys/s81_head/test/tb_head_lep_perr_st.sv" > "c_$n.build" 2>&1 \
    || { echo "CASE $n BUILD_FAIL"; grep -m5 "%Error" "c_$n.build"; bad=1; return; }
  timeout 1500 "c_$n/Vtb_head_lep_perr_st" > "c_$n.run" 2>&1
  local got=FAIL; grep -q "LEP_PERR_ST PASS" "c_$n.run" && got=PASS
  [ $got = "$exp" ] || bad=1
  echo "CASE $n expect=$exp got=$got $(grep HASH "c_$n.run")"
}
run on PASS on.sv; run orig PASS "$O" -DORIG; run mut_perrskew FAIL on.sv -DOT_S81HD_LEPK_MUT_PERRSKEW
[ -n "$(awk '/HASH/{print $2}' c_on.run)" ] && [ "$(awk '/HASH/{print $2}' c_on.run)" = "$(awk '/HASH/{print $2}' c_orig.run)" ] || { echo "HASH differs from the unmodified source"; bad=1; }
[ $bad = 0 ] && echo "LEP_PERR_ST_BENCH PASS" || echo "LEP_PERR_ST_BENCH FAIL"; exit $bad
