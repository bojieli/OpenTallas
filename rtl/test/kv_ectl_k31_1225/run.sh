#!/bin/bash
# one head controller with its four real heads, K round trip 31: run.sh OUT   (about 6 min, 15 GB for the build)
# right results and no fault at 31; every other round trip (26, 30, 32), a head lane one cycle short and a wrong layer must be seen
export CCACHE_DISABLE=1; set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); T=$r/rtl/test/kv_ectl_k31_1225; o=$(realpath -m "$1"); mkdir -p "$o"; cd "$o" || exit 9
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
sed "s#^#$r/#" "$T/files.f" > f.f
"$V" --binary -j 8 --timing -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD --top-module tb_ectl_lanes -DHXB=48 -DKVD_ECSTMUT=0 -DKVD_HEADS=1 -DKVD_Q_FP32=1 -O1 -CFLAGS -O0 -Mdir obj -o sim -f f.f "$T/tb_ectl_round_trip.sv" > b.log 2>&1 || { grep -m3 %Error b.log; exit 1; }
E4="+O2=14 +O3=14 +R0=33 +R1=33 +R2=19 +R3=19"
r(){ n=$1; shift; ./obj/sim +OUT=$n.txt "$@" > $n.log 2>&1; }
r r31 +SEED=7 +RLL=31 $E4 & r r31w +SEED=7 +RLL=31 +O2=19 +O3=19 +R0=33 +R1=33 +R2=14 +R3=14 & r r31e +SEED=19 +RLL=31 +O2=13 +O3=13 +R0=33 +R1=33 +R2=20 +R3=20 &
r r26 +SEED=7 +RLL=26 $E4 & r r30 +SEED=7 +RLL=30 $E4 & r r32 +SEED=7 +RLL=32 $E4 & r lane18 +SEED=7 +RLL=31 +O2=14 +O3=14 +R0=33 +R1=33 +R2=18 +R3=19 & r layer +SEED=7 +RLL=31 +LY=3 $E4 & wait
g=0; ck(){ w=$1; n=$2; ok=$(python3 -I "$T/ectl_ref.py" $n.txt | grep -c 'HXK 48 .*: \[256, 256, 256, 256\]'); f=$(grep -c 'issuer/so: .* B -1/-1' $n.txt); x=seen; [ "$ok$f" = 11 ] && x=clean
 [ $x = $w ] && { g=$((g+1)); echo "ok $n $x"; } || echo "WRONG $n $x, want $w"; }
ck clean r31; ck clean r31w; ck clean r31e; ck seen r26; ck seen r30; ck seen r32; ck seen lane18; ck seen layer
[ $g = 8 ] && echo "ECTL_ROUND_TRIP PASS 8/8" || { echo "ECTL_ROUND_TRIP FAIL $g/8"; exit 1; }
