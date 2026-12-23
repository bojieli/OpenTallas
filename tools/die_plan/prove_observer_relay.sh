#!/bin/bash
# ROW-18: yosys temporal induction of the observer ready relay (tools/die_plan/gen_observer_relay_formal.py).
# usage: prove_observer_relay.sh [mutation]   env: YOSYS (default yosys-0.68), LANDING_SV (default <repo>/rtl/common/ot_dp_clk_landing.sv), WORK
# no mutation: must print "proof PASS"; with a mutation: must print "proof FAILED (expected)" and exit 0 (a mutation that still proves is exit 1)
set -u
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
YOSYS=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
LANDING_SV=${LANDING_SV:-$REPO/rtl/common/ot_dp_clk_landing.sv}
WORK=${WORK:-$(mktemp -d "${TMPDIR:-/tmp}/prove_observer_relay.XXXXXX")}; mkdir -p "$WORK"
MUT=${1:-}
python3 -I "$HERE/gen_observer_relay_formal.py" "$LANDING_SV" "$WORK/relay_formal.sv" $MUT || exit 2
cat > "$WORK/prove.ys" <<YS
read_verilog -sv -formal $WORK/relay_formal.sv
hierarchy -check -top formal_top
proc
setattr -mod -unset keep_hierarchy =*
flatten
async2sync
dffunmap
opt_clean
sat -tempinduct -prove-asserts -set-assumes -set-init-zero -seq 1 -verify formal_top
YS
"$YOSYS" -q -l "$WORK/prove.log" "$WORK/prove.ys" >"$WORK/prove.out" 2>&1; rc=$?
if [ -z "$MUT" ]; then
  if [ $rc -eq 0 ] && grep -q "Induction step proven" "$WORK/prove.log" && ! grep -q "proof did fail" "$WORK/prove.log"; then echo "proof PASS ($WORK)"; exit 0; fi
  echo "proof FAILED ($WORK)"; exit 1
else
  if grep -q "proof did fail\|SUCCESS!\s*$" "$WORK/prove.log" && grep -q "proof did fail" "$WORK/prove.log"; then echo "proof FAILED (expected) mutation=$MUT ($WORK)"; exit 0; fi
  echo "MUTATION $MUT STILL PROVES ($WORK)"; exit 1
fi
