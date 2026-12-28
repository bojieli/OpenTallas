#!/usr/bin/env bash
# OT_UCIE_RELAY at the face: eight dies, real face + codec + share + gearbox (tools/qwen_coll_tp8_static_links_bench.py --six-five), the face's one
# rx_expect driving both the share's rx_slot and the codec.  Green: define off (PU 20, LU 53), define on (PU 23: 2 sender + 1 receiver stages, LU 56:
# the calendar minimum grows with PU, so the relay costs the link 3 cycles).  Red: the receive slot registered too
# (PR 1862's first form), the R frame skipping a stage, the define
# with the old PU 20 or the one-short PU 22 calendar, LU one short (55), and PU 23 without the define.  $1 = work dir, VERILATOR via OT_VERILATOR
set -u
R=$(cd "$(dirname "$0")/../.." && pwd); W=${1:-$(mktemp -d)}; mkdir -p "$W"
B="python3 $R/tools/qwen_coll_tp8_static_links_bench.py --six-five --production --lats 376 --relays 5 0 0 5 --duty50"
ONE="--only qwen_layer_2x256w\$"
rc=0
run() {  # name expect(pass|fail) bench-args...
  n=$1; e=$2; shift 2
  if (cd "$R" && $B --out "$W/$n" "$@") > "$W/$n.log" 2>&1; then g=pass; else g=fail; fi
  if ! grep -qE "^case |\$error|six_five \(r10" "$W/$n.log"; then g="no-result"; fi
  if [ $g = "$e" ]; then echo "ok $n"; else echo "FAIL $n (got $g)"; rc=1; fi
}
R56="--latu 56 --physical-define OT_UCIE_RELAY"
run off pass --latu 53
run relay pass $R56
run red_slot_registered fail $R56 --physical-define OT_UCIE_SHARE_MUT_RELAY_SLOTREG $ONE
run red_old_calendar fail $R56 --phy-ucie 20 $ONE
run red_one_short_calendar fail $R56 --phy-ucie 22 $ONE
run red_skip_stage fail $R56 --physical-define OT_UCIE_SHARE_MUT_RELAY_SKIP $ONE
run red_lu_one_short fail --latu 55 --physical-define OT_UCIE_RELAY --only 'qwen_argmax_1w$'
run red_calendar_without_relay fail --latu 56 --phy-ucie 23 $ONE
[ $rc = 0 ] && echo UCIE_RELAY_FACE_PASS
exit $rc
