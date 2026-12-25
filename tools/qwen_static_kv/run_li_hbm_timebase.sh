#!/bin/bash
# run_li_hbm_timebase.sh OUT [N] [SEEDS]: LI-RESETORIGIN 12-06 bench of verilog define OT_LI_HBM_TIMEBASE (opt-in, default
# off): the KV PC controller scheduler origin (row-slot parity + refresh phase, period 144 controller edges with
# CORE_CLOCK 1 = the KV plan binding, 118 with CORE_CLOCK 0) taken from the forwarded die
# timebase (rtl/lib/ot_li_timebase.sv) instead of the controller's own reset release.  Run from the repository root.
# Both clock modes are run.  N = largest release skew in edges (default 300 > two refresh periods), SEEDS random cases (default 64), J jobs.
#   0  define off: comment-stripped preprocessed text of qkd_ctrl_pc_nc.sv == the pinned pre-change text
#   1  fixed-release form: zero skew PASS; release skew 1..N on all PCs: reported (>= 1 must FAIL; only multiples of the period pass)
#   2  LI form: skew 0..N on all PCs; SEEDS random cases (per-PC skew 0..N, per-PC timebase relay depth 0..16): all PASS
#   3  mutants: origin one edge early / late (parity flip + refresh shift), origin 59 edges off (parity flip): all FAIL;
#      control: a root origin other than the plan-equivalent one differs from the fixed-release compile (FAIL)
# Checked per hclk edge against a zero-skew fixed-release copy: scheduler parity, refresh counter mod 118, REFpb edges,
# no row-bus collision inside a channel pair, no fault.  One RESULT line; exit 0 iff every expectation holds.
set -u
O=${1:?OUT}; N=${2:-300}; SEEDS=${3:-64}; J=${J:-8}; mkdir -p "$O"
K=rtl/qwen_sys/static_kv_20261014; T=rtl/test/qwen_static_kv
rc=0; : > "$O/summary.txt"; say(){ echo "$*" | tee -a "$O/summary.txt"; }
norm(){ iverilog -g2012 -E -o - "$1" | sed 's://.*$::; s/[ \t]*$//' | grep -v '^$' | sha256sum | cut -c1-64; }
[ "$(norm $K/qkd_ctrl_pc_nc.sv)" = c73a16329b9e9b06e246edfbe9c937df1aa649281078c4d1b7aaf8b3a904622d ] && say "0 define-off text identity: PASS" || { say "0 define-off text identity: FAIL"; rc=1; }
# GOLD = the fixed-release scheduler module under another name (define never set)
{ echo '`timescale 1ns/1ps'; sed 's/^module qkd_ctrl_pc_sched_nc /module qkd_ctrl_pc_sched_nc_gold /; s/OT_LI_HBM_TIMEBASE/OT_LI_NEVER/g' $K/qkd_ctrl_pc_nc.sv | awk '/^module qkd_ctrl_pc_sched_nc_gold /{p=1} p{print} /^endmodule/{if(p){exit}}'; } > "$O/gold.sv"
S="-s tb_li_hbm_timebase $T/tb_li_hbm_timebase.sv $O/gold.sv $K/qkd_ctrl_pc_nc.sv $K/ot_qkd_static_ctrl_pc_emb.sv $K/ot_qkd_static_kv_timing.sv rtl/qwen_sys/kv_die_20261009/ot_qkvd_kcmd_tap.sv rtl/lib/ot_li_timebase.sv"
b(){ o=$1; shift; iverilog -g2012 "$@" $S -o "$O/$o.vvp" > "$O/$o.build.log" 2>&1 || { say "BUILD FAIL $o"; tail -3 "$O/$o.build.log"; rc=1; }; }
for cc in 1 0; do
 b ref$cc -Ptb_li_hbm_timebase.CC=$cc; b li$cc -DOT_LI_HBM_TIMEBASE -Ptb_li_hbm_timebase.CC=$cc
 for m in 1 2 3; do b m${m}_$cc -DOT_LI_HBM_TIMEBASE -DOT_LI_HBM_TIMEBASE_MUT=$m -Ptb_li_hbm_timebase.CC=$cc; done
done
[ $rc = 0 ] || { say "RESULT FAIL li_hbm_timebase build"; exit 1; }
JL="$O/jobs.txt"; : > "$JL"; j(){ echo "$1|$2|$3" >> "$JL"; }
for cc in 1 0; do
 j 1pass ref$cc ""
 for s in $(seq 1 "$N"); do j 1ref$cc ref$cc "+SALL=$s"; done
 for s in $(seq 0 "$N"); do j 2li li$cc "+SALL=$s +RALL=$((s % 17))"; done
 for s in $(seq 1 "$SEEDS"); do j 2li li$cc "+SEED=$s +NMAX=$N +RMAX=16"; done
 for m in 1 2 3; do j 3mut m${m}_$cc ""; j 3mut m${m}_$cc "+SEED=3 +NMAX=$N +RMAX=16"; done
 j 3origin li$cc "+TB0=6"; j 3origin li$cc "+TB0=64"
done
export O
xargs -a "$JL" -P "$J" -d '\n' -n 1 bash -c 'IFS="|" read -r g bin a <<< "$0"; l=$(timeout 600 vvp -n "$O/$bin.vvp" $a 2>&1 | grep "^RESULT" | tail -1); echo "$g|$bin|$a|${l:-RESULT NONE}"' > "$O/results.txt"
cnt(){ grep -c "^$1|.*|RESULT $2" "$O/results.txt"; }; tot(){ grep -c "^$1|" "$O/results.txt"; }
exp_all(){ if [ "$(cnt "$1" "$2")" = "$(tot "$1")" ] && [ "$(tot "$1")" != 0 ]; then say "$3: $(cnt "$1" "$2")/$(tot "$1") $2 (expected)"; else say "$3: $(cnt "$1" "$2")/$(tot "$1") $2  UNEXPECTED"; rc=1; fi; }
exp_all 1pass PASS "1 fixed-release, zero skew"
for cc in 1 0; do f=$(cnt 1ref$cc FAIL); p=$(grep "^1ref$cc|.*|RESULT PASS" "$O/results.txt" | sed -E "s/.*SALL=([0-9]+).*/\1/" | sort -n | tr "\n" " "); [ "$f" -ge 1 ] && say "1 fixed-release CORE_CLOCK $cc, release skew 1..$N: $f/$(tot 1ref$cc) FAIL (passing skews: ${p:-none})" || { say "1 fixed-release CORE_CLOCK $cc skew: 0 FAIL  UNEXPECTED"; rc=1; }; done
exp_all 2li PASS "2 LI, release skew 0..$N, timebase relay depth 0..16"
exp_all 3mut FAIL "3 mutants early / late / parity-flip origin"; exp_all 3origin FAIL "3 control: other root origin vs the fixed-release compile"
say "RESULT $([ $rc = 0 ] && echo OK || echo FAIL) li_hbm_timebase N=$N seeds=$SEEDS cases=$(wc -l < "$O/results.txt")"
exit $rc
