#!/usr/bin/env bash
# qfd_ucie_static_share with OT_UCIE_RELAY = the build without it, delayed by its stage counts (2 sender, 1 receiver as the face builds it; also 1/1).
# Red controls: the receive slot registered, the select copies not delayed, the R frame skipping a stage, a stage count built unlike the one expected, no relay.
# The parent calendar is checked by run_ucie_relay_face.sh.
# $1 = work dir (iverilog)
set -eu
R=$(cd "$(dirname "$0")/../.." && pwd); W=${1:-$(mktemp -d)}; mkdir -p "$W"; S=$R/rtl/physical/ot_qfd_ucie_static_share.sv
# reference: the same file with the relay block cut out of the text, so OT_UCIE_RELAY cannot reach it
sed -e 's/module qfd_ucie_static_share/module share_old/' -e 's/`ifdef OT_UCIE_RELAY/`ifdef OT_UCIE_RELAY_NEVER/' "$S" > "$W/share_old.sv"
sed 's/module qfd_ucie_static_share/module share_new/' "$S" > "$W/share_new.sv"
run() {  # name expect(pass|fail) defines...
  n=$1; e=$2; shift 2
  iverilog -g2012 -s tb_ucie_share_relay "$@" -o "$W/$n" "$W/share_old.sv" "$W/share_new.sv" "$R/rtl/test/tb_ucie_share_relay.sv" > "$W/$n.build" 2>&1 || { echo "FAIL $n: build"; cat "$W/$n.build"; exit 1; }
  vvp -n "$W/$n" > "$W/$n.log" 2>&1 || { echo "FAIL $n: run"; exit 1; }
  if grep -q '^UCIE_RELAY_PASS' "$W/$n.log" && ! grep -q 'LATENCY_FAIL' "$W/$n.log"; then g=pass; else g=fail; fi
  grep -q '^checked ' "$W/$n.log" || { echo "FAIL $n: no result line"; exit 1; }
  [ $g = "$e" ] || { echo "FAIL $n (got $g)"; tail -4 "$W/$n.log"; exit 1; }
  echo "ok $n ($(grep '^checked ' "$W/$n.log"))"
}
run plain pass -DOT_UCIE_RELAY
run timing pass -DOT_UCIE_RELAY -DOT_UCIE_TIMING
run one_one pass -DOT_UCIE_RELAY -DOT_UCIE_TIMING -Ptb_ucie_share_relay.TXS=1
run red_slot fail -DOT_UCIE_RELAY -DOT_UCIE_SHARE_MUT_RELAY_SLOTREG
run red_slot_timing fail -DOT_UCIE_RELAY -DOT_UCIE_TIMING -DOT_UCIE_SHARE_MUT_RELAY_SLOTREG
run red_sel fail -DOT_UCIE_RELAY -DOT_UCIE_TIMING -DOT_UCIE_SHARE_MUT_RELAY_SEL
run red_skip fail -DOT_UCIE_RELAY -DOT_UCIE_SHARE_MUT_RELAY_SKIP
run red_skip_timing fail -DOT_UCIE_RELAY -DOT_UCIE_TIMING -DOT_UCIE_SHARE_MUT_RELAY_SKIP
run red_count_tx fail -DOT_UCIE_RELAY -Ptb_ucie_share_relay.TXS=1 -Ptb_ucie_share_relay.ETXS=2
run red_count_rx fail -DOT_UCIE_RELAY -Ptb_ucie_share_relay.RXS=2 -Ptb_ucie_share_relay.ERXS=1
run red_no_relay fail
echo UCIE_SHARE_RELAY_PASS
