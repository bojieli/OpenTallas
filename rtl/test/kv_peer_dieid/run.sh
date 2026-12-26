#!/bin/bash
# usage: run.sh REPO OUT      (VERILATOR=verilator 5.050)
# FORM=r3 runs the sources the counted core is built from (rtl/qwen_sys/peer_rf_r3_1105); default = the wrappers_s form.
# The eight-die bench (gen_tb.py).  Expected: good = PASS with and without +ABORT; wrong3 (die 3 told 5) and
# all0 (every die told 0, today's core) = FAIL.  Ends with KV-PEER-DONE ok=1 only if all four are as expected.
set -u
R=$(cd "$1" && pwd); mkdir -p "$2"; O=$(cd "$2" && pwd); V=${VERILATOR:-verilator}
W=physical/die_plan/qwen_kvsys/bind/kv_host_wi/wrappers_s/qkd_hr_core_peer/qkd_hr_core_peer.sv
[ "${FORM:-}" = r3 ] && W=rtl/qwen_sys/peer_rf_r3_1105/qkd_hr_core_peer.sv
python3 -I "$R/rtl/test/kv_peer_dieid/gen_tb.py" "$R" "$O/tb.sv" "$W" || exit 2
cd "$R"
F="$(grep -v tb_mu_peer_e2e rtl/test/mu_qwen_1018/lists/tb_mu_peer_e2e.f)
rtl/qwen_sys/host_integrated_20261014/qkd_host_peer_link.sv
rtl/qwen_sys/host_integrated_20261014/qkd_host_peer_root_mux.sv
$W"
[ "${FORM:-}" = r3 ] && F="$F
$(ls rtl/qwen_sys/peer_rf_r3_1105/*_r3.sv)"
F=$(echo "$F" | awk '!s[$0]++')
ok=1
one(){ # name expect(PASS|FAIL) plusarg build-args...
  local n=$1 want=$2 pa=$3; shift 3
  if [ ! -x "$O/o_$n/s" ]; then
    "$V" --binary --timing -O1 -j ${VJ:-4} --output-split 8000 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-WIDTH \
      -DOT_KV_PEER_DIEID --top-module tb_mu_peer_e2e "$@" --Mdir "$O/o_$n" -o s $F "$O/tb.sv" > "$O/$n.build" 2>&1 \
      || { echo "$n BUILD-FAIL"; grep -m10 '%Error' "$O/$n.build"; ok=0; return; }
  fi
  timeout 1800 "$O/o_$n/s" $pa > "$O/$n$pa.log" 2>&1
  local got; got=$(grep -E '^(PASS|FAIL)' "$O/$n$pa.log" | tail -1)
  echo "CASE $n $pa want $want: ${got:0:200}"; grep '^SUMMARY die' "$O/$n$pa.log"
  case "$got" in "$want"*) ;; *) ok=0; echo "  NOT AS EXPECTED"; grep -E '^(ERR|FAULT)' "$O/$n$pa.log" | head -5;; esac
}
one good PASS ""
timeout 1800 "$O/o_good/s" +ABORT > "$O/good+ABORT.log" 2>&1
got=$(grep -E '^(PASS|FAIL)' "$O/good+ABORT.log" | tail -1); echo "CASE good +ABORT want PASS: ${got:0:200}"; grep '^SUMMARY die' "$O/good+ABORT.log"
case "$got" in PASS*) ;; *) ok=0; echo "  NOT AS EXPECTED";; esac
one wrong3 FAIL "" -GWRONG_D=3 -GWRONG_ID=5
one all0 FAIL "" -GALL0=1
echo "KV-PEER-DONE ok=$ok"
