#!/bin/bash
# run_pair_link_lock.sh OUTDIR : a link fault on the KV die may only be left by the full reset of both dies (LINK_RST_LOCK = 1).  Under 1 min.
# 1. bench: locked link passes, the old behaviour (0) fails, a lock on only one of the two host lines fails too
# 2. proof (yosys, temporal induction over all inputs): locked, the bump to the ROM die is always 1; unlocked, a counterexample exists
set -u
W=$(cd "$(dirname "$0")/../.." && pwd); O=$(mkdir -p "${1:?OUTDIR}" && cd "$1" && pwd); F=$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_sfm.sv; T=tb_pair_link_lock; bad=0
sed -n '/^module ot_qwen_d2d_recovery_sfm /,/^endmodule/p' "$F" > "$O/rec.sv"; [ "$(grep -c '^endmodule' "$O/rec.sv")" = 1 ] || exit 2
sed "s/wire rst_req_l = .*/wire rst_req_l = reset_req;/" "$O/rec.sv" > "$O/mut_req.sv"
cmp -s "$O/rec.sv" "$O/mut_req.sv" && { echo "mutation did not change the source"; exit 2; }
c() { local n=$1 want=$2 src=$3 p a=(); shift 3; for p in "$@"; do a+=("-P$T.$p"); done
  iverilog -g2012 -s $T "${a[@]}" -o "$O/$n.vvp" "$O/$src.sv" "$W/test/qwen_split/$T.sv" && vvp -n "$O/$n.vvp" > "$O/$n.log" 2>&1
  local got; got=$(grep -oE '^PAIR_LINK_LOCK_(PASS|FAIL)' "$O/$n.log" | tail -1); [ "$got" = "PAIR_LINK_LOCK_$want" ] || bad=1; echo "$n want $want got ${got:-NO-RESULT}"; }
c locked      PASS rec     LOCK=1
c as_built    FAIL rec     LOCK=0
c locked_rnd1 PASS rec     LOCK=1 RND=1 SEED=1
c locked_rnd2 PASS rec     LOCK=1 RND=1 SEED=2
c as_built_rnd FAIL rec    LOCK=0 RND=1
c mut_req     FAIL mut_req LOCK=1
y() { yosys -p "read_verilog -sv $O/rec.sv; chparam -set LINK_RST_LOCK $1 ot_qwen_d2d_recovery_sfm; hierarchy -top ot_qwen_d2d_recovery_sfm; proc; async2sync; opt; sat -tempinduct -maxsteps 40 -set-init-zero -prove fwd_link_rst_n 1" > "$O/y$1.log" 2>&1
  if grep -q 'Induction step proven: SUCCESS' "$O/y$1.log"; then echo proven; elif grep -q 'SAT temporal induction proof finished - model found' "$O/y$1.log"; then echo refuted; else echo no-result; fi; }
a=$(y 1); b=$(y 0); echo "bump to the ROM die always 1: locked $a, unlocked $b"; [ "$a" = proven ] && [ "$b" = refuted ] || bad=1
[ $bad = 0 ] && echo PAIR_LINK_LOCK_BENCH_PASS || { echo PAIR_LINK_LOCK_BENCH_FAIL; exit 1; }
