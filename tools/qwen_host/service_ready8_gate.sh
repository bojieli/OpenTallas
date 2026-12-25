#!/bin/bash
# service_ready8_gate.sh OUT: 8-die bench of the readiness advertisement vs the staged die-reset legs (iverilog).
# Exit 0 only if every case gives its expected verdict (fix cases PASS, ungated / short-gate cases FAIL).
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd); out=$(realpath -m "$1"); mkdir -p "$out"; cd "$root"
H=rtl/qwen_sys/host_20261013
PYTHONDONTWRITEBYTECODE=1 python3 - "$out" <<'PY'
import re, sys
from pathlib import Path
sys.path.insert(0, "tools/die_plan")
import spine_relays
settle = re.search(r"module kvhw_settle #.*?endmodule\n", Path("tools/die_plan/kv_hubwi_parent_stations.py").read_text(), re.S).group(0)
sync = re.search(r"module ot_dp_rsync #.*?endmodule\n", Path("tools/die_plan/bind.py").read_text(), re.S).group(0)
(Path(sys.argv[1]) / "cells.sv").write_text(settle + "\n" + spine_relays.CELL_RTL + "\n" + sync)
PY
src=("$out/cells.sv" $H/qkd_host_guard_fifo.sv $H/qkd_host_service_guard.sv $H/qkd_host_ctrl_service_packet.sv $H/qkd_host_ctl_service_pins.sv)
for m in qkd_host_ctl ot_qfd_pkgctl; do src+=("$(grep -rl "^module $m\b" rtl --include=*.sv --include=*.v | grep -v test | head -1)"); done
top=tb_qkd_host_service_ready8; rc=0
run() { n=$1; want=$2; shift 2; P=(); for a in "$@"; do P+=("-P$top.$a"); done
  iverilog -g2012 -s $top "${P[@]}" -o "$out/$n.vvp" "${src[@]}" rtl/test/qwen_host/$top.sv > "$out/$n.build.log" 2>&1 || { echo "$n BUILD FAIL"; rc=1; return; }
  vvp "$out/$n.vvp" > "$out/$n.log" 2>&1 || true
  line=$(grep -E '^SRDY8' "$out/$n.log" | tail -1)
  case "$line" in "SRDY8 $want "*) echo "OK   $n: $line" ;; *) echo "BAD  $n (want $want): $line"; rc=1 ;; esac
}
run fix_latepeer      PASS GCTL=128 GADV=128 LATE=5
run fix_late_role0    PASS GCTL=128 GADV=128 LATE=0
run fix_together      PASS GCTL=128 GADV=128 LATE=-1
run fix_epoch         PASS GCTL=128 GADV=128 LATE=-1 EPOCH=1
run nogate            FAIL GCTL=0   GADV=0   LATE=-1
run ctlonly_together  PASS GCTL=128 GADV=0   LATE=-1
run ctlonly_latepeer  FAIL GCTL=128 GADV=0   LATE=5
run mut_adv8          FAIL GCTL=128 GADV=8   LATE=5
run mut_adv64         FAIL GCTL=128 GADV=64  LATE=5
run ctl64_redundant   PASS GCTL=64  GADV=128 LATE=-1
[ $rc = 0 ] && echo SERVICE_READY8_GATE PASS || echo SERVICE_READY8_GATE FAIL
exit $rc
