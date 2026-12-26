#!/bin/bash
# run_kv_context.sh WORKDIR : the KV PC cores that follow the running context (rtl_rf5), with the real landing group and writer.
# die_groups.tsv = the group offsets of the die (KV-HUB-HGI 12-25, plan table t4); GROUPS_TSV=file runs others.
# Every row states what must happen (PASS or FAIL); the last line is KV-CONTEXT PASS or FAIL, exit 1 on any row that differs.
# FULL=1 adds every context 1..8,192 (64 runs of 128 passes).  JOBS = parallel runs.  Needs verilator 5.
set -u
W=$(mkdir -p "${1:?WORKDIR}" && cd "$1" && pwd); J=${JOBS:-32}
B=$(cd "$(dirname "$0")" && pwd); R=$(cd "$B/../../../.." && pwd); L=$R/rtl/qwen_sys/static_kv_20261014
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; export OBJCACHE=
TILE=${TILE:-$R/rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32_ldx.sv}
python3 "$B/ctx_prep.py" src "$W" || exit 1
build(){ n=$1; form=$2; shift 2
  "$V" --binary -j 8 --timing -O3 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH -Wno-TIMESCALEMOD --top-module tb "$@" \
    -Mdir "$W/$n" -o Vtb "$B/tb_kv_context.sv" "$B/../kv_window/hbm_cmd_chk.sv" "$W/$form.sv" "$W/lib.sv" "$TILE" \
    "$L/qkd_kv_static_writer.sv" "$L/qkd_kv_landing_cal.sv" "$R/physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv" \
    "$R/rtl/model/hbm_pc40_native_sim_20261003/ot_sram_1r1w_128x256_m1_r2c2_sim.sv" > "$W/$n.log" 2>&1 || { echo "BUILD FAIL $n"; grep %Error "$W/$n.log" | head; return 1; }; }
build new new & a=$!; build head new -DHEAD & b=$!; build old old & c=$!
wait $a && wait $b && wait $c || exit 1
T=$W/cases.txt; : > "$T"; D=$W/words; mkdir -p "$D"
# kgo reaches the landing calendar of group n of a stack TAP[n] cycles after a group without local delay (group_r2c_native.sv tap_of)
TAP=(8 12 16 20 0 4 24 28)
# case_ WANT NAME BUILD [G= DG= VG= SH= KGW= | plusargs]: SH = shift of the group, KGW / VGW = K / V gap of the PC programme (V: of the group's calendars too)
case_(){ local want=$1 name=$2 bld=$3 g=1 dg=335 vg=1200 sh=0 kgw=2 ctx=1 ck=0 cv=0 vgw=6 h0= x p=(); shift 3; [ $bld = head ] && g=4; [ $bld = old ] && ctx=0
  for x in "$@"; do case $x in G=*) g=${x#G=};; DG=*) dg=${x#DG=};; VG=*) vg=${x#VG=};; SH=*) sh=${x#SH=};; KGW=*) kgw=${x#KGW=};; CK=*) ck=${x#CK=};; CV=*) cv=${x#CV=};; H0=*) h0=${x#H0=};; VGW=*) vgw=${x#VGW=};; *) p+=("$x");; esac; done
  local a=${TAP[$((g%8))]} w=$D/g${g}_${dg}_${vg}_${sh}_${kgw}_${ctx}_$vgw; [ -f "$w/land.hex" ] || python3 "$B/ctx_prep.py" words "$w" $g $dg $vg $sh $kgw $ctx $vgw || exit 1
  echo "$want $name $bld +DIR=$w +GROUP=$g +DG=$dg +VG=$vg +H0=${h0:-$((211+sh))} +CK=$((302+a+sh+ck)) +CV=$((288+a+sh+cv)) ${p[*]}" >> "$T"; }
G="+GROW=1 +TOK=12 +LAY=2"
for t in 1 2 9 100 255 256 257 1000 4000 4096 4097 4400 6000 7753 7937 8192; do case_ PASS T$t new +TT=$t; done
for t in 1 120 250 505 4090 4215 7745 8180; do case_ PASS grow$t new +TT=$t $G; done
case_ PASS users2 new +TT=7745 +US=2 +GROW=1 +TOK=24 +LAY=2
case_ PASS users4 new +TT=7745 +US=4 +GROW=1 +TOK=48 +LAY=1
for t in 1 100 4090 8180; do case_ PASS head$t head +TT=$t $G; done
for s in -100 35; do for k in 300 1500 2700; do case_ PASS shift${s}_$k new SH=$s +TT=8180 $G +SK=$k; done; case_ PASS shift${s}_short new SH=$s +TT=990 $G; done
for g in 0 2 3 5 6 7 11 18 31; do case_ PASS group$g new G=$g +TT=4600 +US=4 +GROW=1 +TOK=16 +LAY=1; done
# the window of the K request (-9 .. +8) and of the V request (243 .. 429 after vgo)
case_ PASS k-9 new CK=-9 +TT=8192; case_ FAIL k-10 new CK=-10 +TT=8192; case_ PASS k+8 new CK=8 +TT=8192; case_ FAIL k+9 new CK=9 +TT=8192
case_ PASS v243 new CV=-57 +TT=8192; case_ FAIL v242 new CV=-58 +TT=8192; case_ PASS v429 new CV=129 +TT=8192; case_ FAIL v430 new CV=130 +TT=8192
for t in 2 100 1000 4000; do case_ PASS v243_T$t new CV=-57 +TT=$t; case_ FAIL v242_T$t new CV=-58 +TT=$t; case_ PASS v429_T$t new CV=129 +TT=$t; done
case_ FAIL vearly new CV=-434 VG=1538 +TT=1000     # today's V start: the request follows the context, vgo does not
# controls
case_ FAIL old1000 old +TT=1000; case_ FAIL old4090 old +TT=4090 $G; case_ PASS old8192 old +TT=8192
case_ FAIL ctx-1 new +TT=1026 +LCD=-1; case_ FAIL ctx+1 new +TT=1033 +LCD=1
case_ FAIL lost0 new +TT=7753 +DROP=0; case_ FAIL lost2 new +TT=7753 +DROP=2
case_ FAIL kgap3 new KGW=3 +TT=8192 +KG=3; case_ FAIL ld9 new +TT=1000 +LD=9; case_ FAIL ld11 new +TT=1000 +LD=11; case_ FAIL rc3 new +TT=1000 +RC=3
case_ FAIL h0+1 new +TT=1000 SH=35 H0=253
# V pause 8 (as fast as the V ports ask: one request every second cycle): window 243 .. 491
for s in -101 35; do case_ PASS vp8_243_$s new VGW=8 VG=1398 SH=$s CV=-57 +TT=8192; case_ FAIL vp8_242_$s new VGW=8 VG=1398 SH=$s CV=-58 +TT=8192
  case_ PASS vp8_491_$s new VGW=8 VG=1398 SH=$s CV=191 +TT=8192; case_ FAIL vp8_492_$s new VGW=8 VG=1398 SH=$s CV=192 +TT=8192; done
# every landing group with its own shift and V request time (die_groups.tsv: group, shift, V request after vgo at the slice pin)
while read -r g sh v; do b=new; [ $((g%8)) = 4 ] && b=head
  for x in -10 0 10; do c=$((v+x-(288+TAP[g%8]+sh)))
    for t in 1 1000 4096 7256 8192; do case_ PASS die${g}_${x}_T$t $b G=$g VG=1398 VGW=8 SH=$sh CV=$c +TT=$t; done
    case_ PASS die${g}_${x}_grow $b G=$g VG=1398 VGW=8 SH=$sh CV=$c +TT=8180 +GROW=1 +TOK=13 +LAY=1; done
done < <(grep -v '^#' "${GROUPS_TSV:-$B/die_groups.tsv}")
[ "${FULL:-0}" = 1 ] && for i in $(seq 0 63); do case_ PASS all$((i*128+1)) new +TT=$((i*128+1)) +GROW=1 +TOK=128 +LAY=1; done
one(){ read -r want name bld args <<< "$1"; timeout 1500 "$2/$bld/Vtb" $args < /dev/null > "$2/$name.out" 2>&1
  l=$(grep -m1 ^CTX "$2/$name.out"); r=WRONG; [ "$(echo "$l" | cut -d' ' -f2)" = "$want" ] && r=as-expected
  # an HBM command closer than its limit is wrong in a passing run; COL-COL_any 1 edge is the known open 9.6 Gb/s item
  [ $want = PASS ] && grep HBMSUM "$2/$name.out" | grep -oE "[A-Za-z_-]+=[0-9]+/[0-9]+" | grep -vx "COL-COL_any=1/2" | awk -F"[=/]" "\$2<\$3{f=1}END{exit !f}" && r=WRONG
  echo "$r want $want $name | ${l:-no output}"; }
export -f one; xargs -a "$T" -d '\n' -P "$J" -I{} bash -c 'one "$1" "$2"' _ {} "$W" | sort -k4,4V > "$W/result.txt"
cat "$W/result.txt"; n=$(wc -l < "$T"); bad=$((n-$(grep -c ^as-expected "$W/result.txt")))
echo "KV-CONTEXT $([ $bad = 0 ] && echo PASS || echo FAIL): $n rows, $bad not as expected"; [ $bad = 0 ]
