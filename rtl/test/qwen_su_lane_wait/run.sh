#!/bin/bash
# run.sh [OUTDIR] : one QC slice (8 su lanes, vector memories, CROM, ring adder, control) with the plan's transport delays between
# lanes and memories, bind 8 of plan 72927e3e.  Five programs: copy, times CROM, 4 sums of 32, sum of 128 squares, times WROM.
#   new_*            programmable wait lane qfd_dv_lane_h_su_waitp + start program: all right, no fault
#   sweep_*          the start check must name exactly the lane whose answer (LQ) or wrom answer (WQ) is one clock late / early
#   random_*         all memories and registers random at power-on (48 seeds), also with one clock errors
#   start_faults     a missing or wrong start instruction / value must end in a fault (case 11, request padding of one lane, is seen by the
#                    vector memory: the lanes no longer ask in the same clock; case 13 loads again between check A and check B, so that only B
#                    has passed for the loaded values: the lane must refuse the work)
#   old_e0           RED CONTROL: qfd_dv_lane_h_su_mem9 with its fixed wait of 9 must give wrong words
# Slice files are generated from the bound part; the wide adder is the readable qfd_dv_s5_red, stations / stream / SFU tiles are stubs.
set -u; here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$here/../../.." && pwd); out=${1:-$(mktemp -d)}; V=${VERILATOR:-verilator}; J=${JOBS:-12}; bad=0; mkdir -p "$out"; cd "$root" || exit 2
# Verilator 5.050 only: with the same sources 5.032 reports a su fault at the first boot load and every program missing (27 Dec, merge
# e5ed4ede: 5.050 ALL PASS, 5.032 NOT ALL PASS; cause of the difference not determined; other versions not tried).
ver=$($V --version 2>/dev/null | awk '{print $2; exit}')
[ "$ver" = 5.050 ] || { echo "FAIL Verilator 5.050 required (set VERILATOR=...): $V is version '${ver:-not found}'. Under 5.032 this bench fails at the first boot load on sources that pass with 5.050, so another version gives no verdict."; exit 2; }
build(){ # NAME SLICE TB
  $V --binary --timing -O1 --output-split 8000 --output-groups 24 --top-module tb -j 16 -CFLAGS -O0 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD \
   -Wno-WIDTHCONCAT -Wno-MULTIDRIVEN --x-assign unique --x-initial unique +define+OT_STATION_REGIONAL +define+OT_S5_HARD +define+OT_S6_SIM +define+OT_S8_SIM \
   +define+OT_QC_SRAM_MIF +define+OT_S8_CROM_ALIGN +define+OT_MEM_NO_INIT -f "$here/files.f" rtl/physical/qfd_dv_lane_h_su_waitp.sv "$here/sram_models.v" "$here/stubs.sv" "$here/$2" "$here/$3" \
   --Mdir "$out/$1" > "$out/$1.log" 2>&1 || { grep '%Error' "$out/$1.log" | head -5; echo "FAIL build $1"; exit 2; }; }
right(){ grep -c 'RESULT .* wrong 0  missing 0  elsewhere 0 .* faults red0 su0 vm0 ' "$1"; }
verdict(){ if [ "$2" = "$3" ]; then echo "PASS $1 $2 of $3 $4"; else echo "FAIL $1 $2 of $3 $4"; bad=1; fi; }
# run NAME DIR < lines "ID plusargs": all runs, J at a time, output DIR/ID
run(){ rm -rf "$out/$2"; mkdir -p "$out/$2"; xargs -P "$J" -I{} bash -c 'set -- {}; i=$1; shift; "'"$out/$1"'/Vtb" "$@" > "'"$out/$2"'/$i"'; }
named(){ n=0; for f in "$out/$1"/*; do l=${f##*_}; w=$(python3 -c "print(format(1<<$l,'08b'))"); if grep 'BOOT op 4' "$f" | grep -q "su fault 1 lane faults $w"; then n=$((n+1)); else echo "MISSED ${f##*/}" >&2; fi; done; echo $n; }
A_e0="+RT=414141413c3c3c3c +PQ=1111111100000000 +PW=0202020202020202"     # wait, request padding, wrom request padding; lane 0 = lowest byte
A_w0="+RT=424242423c3c3c3c +PQ=1212121200000000 +PW=0101010101010101"
for s in e0 w0; do a=A_$s; a=${!a}; build new_$s slice_new_$s.sv tb_new.sv; echo "p $a" | run new_$s new_$s.r; verdict new_$s "$(right "$out/new_$s.r/p")" 5 "programs right"
  for g in LQL LQE WQL WQE; do for l in 0 1 2 3 4 5 6 7; do echo "${g}_$l $a +$g=$(printf %02x $((1<<l)))"; done; done | run new_$s sweep_$s; verdict sweep_$s "$(named sweep_$s)" 32 "one clock errors found, right lane named"
  for r in $(seq 1 48); do echo "$r $a +verilator+rand+reset+2 +verilator+seed+$r"; done | run new_$s random_$s
  ok=0; for f in "$out/random_$s"/*; do if [ "$(right "$f")" = 5 ]; then ok=$((ok+1)); else echo "MISSED random_$s seed ${f##*/}"; fi; done; verdict random_$s $ok 48 "power-on seeds, all 5 programs right"
  verdict random_contents_$s "$(sed -n 's/^PEEK \(.*\) lane0.*/\1/p' "$out/random_$s"/* | sort -u | wc -l)" 48 "different vector memory contents at power-on"
  for r in $(seq 1 24); do l=$((r%8)); g=$(echo LQL LQE WQL WQE | cut -d' ' -f$((r/8%4+1))); echo "${g}_${r}_$l $a +$g=$(printf %02x $((1<<l))) +verilator+rand+reset+2 +verilator+seed+$r"; done | run new_$s rsweep_$s
  verdict random_sweep_$s "$(named rsweep_$s)" 24 "one clock errors found with random contents"; done
set -- $A_e0; i=0; { for x in +BOOT=0 +SKIP=4 +SKIP=5 +SKIP=6 +SKIP=7 +SKIP=8; do i=$((i+1)); echo "$i $A_e0 $x"; done
  for x in 414141413c3c3c3b 424141413c3c3c3c 410041413c3c3c3c 417f41413c3c3c3c; do i=$((i+1)); echo "$i +RT=$x $2 $3"; done; echo "11 $1 +PQ=1111111000000000 $3"; echo "12 $1 $2 +PW=0202020202020201"; echo "13 $A_e0 +RELOAD=1"; } | run new_e0 start
ok=0; for f in "$out/start"/*; do if grep RESULT "$f" | tail -1 | grep -qE 'faults red0 su(1 vm.|0 vm1) '; then ok=$((ok+1)); else echo "MISSED start fault ${f##*/}"; fi; done; verdict start_faults $ok 13 "missing or wrong start values end in a fault of the lane or of the vector memory address check"
build old_e0 slice_old_e0.sv tb_old.sv; echo p | run old_e0 old_e0.r; n=$(right "$out/old_e0.r/p"); t=$(grep -c RESULT "$out/old_e0.r/p")
if [ "$t" = 5 ] && [ "$n" = 0 ]; then echo "PASS old_e0 red control: 0 of 5 programs right with the fixed wait of 9"; else echo "FAIL old_e0 $n of $t right, expected 0 of 5"; bad=1; fi
[ $bad = 0 ] && echo "ALL PASS" || echo "NOT ALL PASS"; exit $bad
