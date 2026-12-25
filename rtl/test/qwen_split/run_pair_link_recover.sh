#!/bin/bash
# run_pair_link_recover.sh OUTDIR : a link fault on the KV die may only be left by the full reset of both dies (RECOVER_BY_RESET = 1).  Under 1 min.
# 1. bench against a model of the host: passes for three faults in a row at two distances; the old behaviour (0) fails, and so do four
#    mutations: request not cut, answer noted only when the request arrives (the reset can be faster), "drained" not held over the reset (the die resets again and again), report not withdrawn
# 2. proof (yosys, temporal induction over all inputs): with the parameter, the bump to the ROM die is always 1; as built, a counterexample exists
set -u
W=$(cd "$(dirname "$0")/../.." && pwd); O=$(mkdir -p "${1:?OUTDIR}" && cd "$1" && pwd); F=$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_sfm.sv; T=tb_pair_link_recover; bad=0
sed -n '/^module ot_qwen_d2d_recovery_sfm /,/^endmodule/p' "$F" > "$O/rec.sv"; [ "$(grep -c '^endmodule' "$O/rec.sv")" = 1 ] || exit 2
m() { sed "$2" "$O/rec.sv" > "$O/$1.sv"; cmp -s "$O/rec.sv" "$O/$1.sv" && { echo "mutation $1 did not change the source"; exit 2; }; }
m mut_req   "s/wire rst_req_l = .*/wire rst_req_l = reset_req;/"
m mut_drop  "s/assign rcv_dr = due;/assign rcv_dr = trnd;/"
m mut_race  "s/if (rst_n && st == S_DRAINED) due/if (rst_n \&\& st == S_DRAINED \&\& reset_req) due/"
m mut_stick "s/else if (trnd && !reset_req)/else if (1'b0)/"
c() { local n=$1 want=$2 src=$3 p a=(); shift 3; for p in "$@"; do a+=("-P$T.$p"); done
  iverilog -g2012 -s $T "${a[@]}" -o "$O/$n.vvp" "$O/$src.sv" "$W/test/qwen_split/$T.sv" && vvp -n "$O/$n.vvp" > "$O/$n.log" 2>&1
  local got; got=$(grep -oE '^PAIR_LINK_RECOVER_(PASS|FAIL)' "$O/$n.log" | tail -1); [ "$got" = "PAIR_LINK_RECOVER_$want" ] || bad=1; echo "$n want $want got ${got:-NO-RESULT}"; }
c recover       PASS rec       RECOVER=1
c recover_near  PASS rec       RECOVER=1 LAT=3
c as_built      FAIL rec       RECOVER=0
c recover_rnd1  PASS rec       RECOVER=1 RND=1 SEED=1
c recover_rnd2  PASS rec       RECOVER=1 RND=1 SEED=2
c as_built_rnd  FAIL rec       RECOVER=0 RND=1
c mut_req       FAIL mut_req   RECOVER=1 RND=1
c mut_drop      FAIL mut_drop  RECOVER=1
c mut_race      FAIL mut_race  RECOVER=1
c mut_stick     FAIL mut_stick RECOVER=1
y() { yosys -p "read_verilog -sv $O/rec.sv; chparam -set RECOVER_BY_RESET $1 ot_qwen_d2d_recovery_sfm; hierarchy -top ot_qwen_d2d_recovery_sfm; proc; async2sync; opt; sat -tempinduct -maxsteps 40 -set-init-zero -prove fwd_link_rst_n 1" > "$O/y$1.log" 2>&1
  if grep -q 'Induction step proven: SUCCESS' "$O/y$1.log"; then echo proven; elif grep -q 'SAT temporal induction proof finished - model found' "$O/y$1.log"; then echo refuted; else echo no-result; fi; }
a=$(y 1); b=$(y 0); echo "bump to the ROM die always 1: with the parameter $a, as built $b"; [ "$a" = proven ] && [ "$b" = refuted ] || bad=1
[ $bad = 0 ] && echo PAIR_LINK_RECOVER_BENCH_PASS || { echo PAIR_LINK_RECOVER_BENCH_FAIL; exit 1; }
