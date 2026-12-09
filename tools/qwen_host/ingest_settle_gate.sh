#!/bin/bash
# ingest_settle_gate.sh OUT: 8-die bench of ingest_permission vs the staged die-reset legs, on the die's MU guard and MU
# control packet (successor _mu_sa, SETTLE_ACK).  The lockstep cases compare against the original packet every cycle.
# Exit 0 only if every case gives its expected verdict and the SETTLE_ACK=0 lockstep has 0 mismatches.
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd); out=$(realpath -m "$1"); mkdir -p "$out"; cd "$root"
M=rtl/qwen_sys/mu_qwen_20261018
PYTHONDONTWRITEBYTECODE=1 python3 - "$out" <<'PY'
import re, sys
from pathlib import Path
sys.path.insert(0, "tools/die_plan")
import spine_relays
settle = re.search(r"module kvhw_settle #.*?endmodule\n", Path("tools/die_plan/kv_hubwi_parent_stations.py").read_text(), re.S).group(0)
sync = re.search(r"module ot_dp_rsync #.*?endmodule\n", Path("tools/die_plan/bind.py").read_text(), re.S).group(0)
(Path(sys.argv[1]) / "cells.sv").write_text(settle + "\n" + spine_relays.CELL_RTL + "\n" + sync)
PY
src=("$out/cells.sv" $M/hr_tx_predecode/qkd_host_ctrl_token_service_packet_collected_mu_sa.sv
     $M/hr_tx_predecode/qkd_host_ctrl_token_service_packet_collected_mu.sv $M/qkd_host_root_admission_mu.sv
     rtl/qwen_sys/host_20261013/qkd_host_guard_fifo.sv
     physical/asap7_memory_macros/ot_sram_1r1w_128x64_m1_p192/ot_sram_1r1w_128x64_m1_p192.v)
top=tb_qkd_host_ingest_settle; rc=0
run() { n=$1; want=$2; shift 2; P=(); for a in "$@"; do P+=("-P$top.$a"); done
  iverilog -g2012 -s $top "${P[@]}" -o "$out/$n.vvp" "${src[@]}" rtl/test/qwen_host/$top.sv > "$out/$n.build.log" 2>&1 || { echo "$n BUILD FAIL"; rc=1; return; }
  vvp "$out/$n.vvp" > "$out/$n.log" 2>&1 || true
  line=$(grep -E '^ING ' "$out/$n.log" | tail -1)
  case "$line" in "ING $want "*) echo "OK   $n: $line" ;; *) echo "BAD  $n (want $want): $line"; rc=1 ;; esac
}
run old_begin_in_window FAIL SA=0 CASE=1
run new_begin_in_window PASS SA=1 CASE=1
run old_late_peer       FAIL SA=0 CASE=2 GADV=0
run new_late_peer       PASS SA=1 CASE=2
run old_lost_peer       FAIL SA=0 CASE=3
run new_lost_peer       PASS SA=1 CASE=3
run old_soft_reset      FAIL SA=0 CASE=4
run new_soft_reset      PASS SA=1 CASE=4
run new_after_settle    PASS SA=1 CASE=0
run on_tied_lockstep    PASS SA=1 CASE=0 LOCK=1 TIE=1
run mut1_self_ack       FAIL SA=1 CASE=1 SAMUT=1
run mut2_root_takes_ack FAIL SA=1 CASE=2 SAMUT=2
run mut3_perm_ignores   FAIL SA=1 CASE=4 SAMUT=3
# SETTLE_ACK=0 against the original: the cases fail on the exposure itself, the lockstep must not differ
for c in 1 4; do
  run off_lockstep_c$c FAIL SA=0 CASE=$c LOCK=1
  grep -q "mismatches=0 " "$out/off_lockstep_c$c.log" || { echo "BAD  off_lockstep_c$c differs from the original"; rc=1; }
done
# CAPQ=1: with the capture flop the core_tx wrapper puts on `settled`
run cap_begin_in_window PASS SA=1 CASE=1 CAPQ=1
run cap_late_peer       PASS SA=1 CASE=2 CAPQ=1
run cap_lost_peer       PASS SA=1 CASE=3 CAPQ=1
run cap_soft_reset      PASS SA=1 CASE=4 CAPQ=1
run cap_after_settle    PASS SA=1 CASE=0 CAPQ=1
run cap_mut1_self_ack   FAIL SA=1 CASE=1 SAMUT=1 CAPQ=1
run cap_mut2_root_ack   FAIL SA=1 CASE=2 SAMUT=2 CAPQ=1
run cap_mut3_perm       FAIL SA=1 CASE=4 SAMUT=3 CAPQ=1
# OPEN OBLIGATION (TOKEN 12-08): a die soft reset in an open epoch is NOT turned into an abort by any hardware; expected
# FAIL until something does (then change to PASS).  The recovery a host must perform (new BEGIN + re-send) works.
run open_obligation_no_abort FAIL SA=1 CASE=5 CAPQ=1
run host_recovery_new_begin  PASS SA=1 CASE=6 CAPQ=1
[ $rc = 0 ] && echo INGEST_SETTLE_GATE PASS || echo INGEST_SETTLE_GATE FAIL
exit $rc
