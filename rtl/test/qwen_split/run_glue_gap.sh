#!/bin/bash
# run_glue_gap.sh OUT     QC-REBUILD 2026-12-26: 17-bit gap of the face's token calendar (mk_glue_gap.py)
#  1 generator chain -> OUT/old (all stages, as before), + mk_glue_gap -> OUT/new; exactly 3 files change, the core in one line (u_cal_t), layer calendar untouched
#  2 GX 0 == the calendar before (yosys equivalence, NE 64 and 16); red control: a comparator off by one must stay unproven
#  3 token calendar + sequencer over 3 tokens: spacing 16640 / 17405 and a gap of exactly 2 x 16384 pass at GX 3, and 98305 (top gap bit); 15210 with one filler passes on the old RTL
#  4 red controls: 17405 is refused with the switch off; cut to 14 bits, or a 17-bit image on the old RTL, must raise the calendar check
set -eu
OUT=$(mkdir -p "$1" && readlink -f "$1"); H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); P=$R/physical/die_plan/qwen_compute/plan_of_record; G=$P/rtl_repair_glue
V=${VERILATOR:-/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin/verilator}; Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
Q=$R/rtl/qwen_split; D=$R/rtl/qwen_sys/d2d_static_20261015; C=ot_qwen_d2d_cal_sysface32_rr2; W=qfd_syscal_lctx3_rr2; rc=0
bad() { echo "GLUE_GAP_FAIL $*"; rc=1; }
rm -rf "$OUT/old" "$OUT/new"; mkdir -p "$OUT/old" "$OUT/new"
python3 -I $G/mk_glue_repair.py --all "$R" "$OUT/old" >/dev/null; python3 -I $G/mk_glue_cal23.py "$R" "$OUT/old" >/dev/null; python3 -I $G/mk_glue_armd.py "$OUT/old" >/dev/null
cp $G/qfd_sys_face_record_port_n32.sv $P/rtl_counted/qfd_sys_face_lctx3_wrapped.sv "$OUT/old/"; python3 -I $G/mk_glue_stages.py "$OUT/old" >/dev/null
cp "$OUT"/old/* "$OUT/new/"; python3 -I $G/mk_glue_gap.py "$OUT/new"
ch=$(cd "$OUT/new"; for f in *; do cmp -s "$f" "../old/$f" || echo "$f"; done | sort | tr '\n' ' ')
[ "$ch" = "$C.sv qfd_sys_face_lctx3_core.sv $W.sv " ] && [ "$(diff "$OUT/old/qfd_sys_face_lctx3_core.sv" "$OUT/new/qfd_sys_face_lctx3_core.sv" | grep '^>' | grep -c 'GX(3)) u_cal_t')" = 1 ] &&
 [ "$(diff "$OUT/old/qfd_sys_face_lctx3_core.sv" "$OUT/new/qfd_sys_face_lctx3_core.sv" | grep -c '^>')" = 1 ] && echo "changed files: $ch" || bad "changed files: $ch"
AND=$D/ot_qwen_d2d_cal_sysface32.sv
eq() { # NE new-file tag
 for s in old new; do f="$OUT/$s/$C.sv"; [ $s = new ] && f=$2; sed 's/(\* *keep_hierarchy *= *"yes" *\*)//' "$f" > "$OUT/eq_$3_$s.sv"; done
 sed -n '/module ot_qwen_syscal32_and(/,/endmodule/p' $AND | sed 's/(\* *keep_hierarchy *= *"yes" *\*)//' > "$OUT/and.sv"
 r() { echo "read_verilog -sv -DOT_QC_GS_GO -DOT_QC_GS_EMB $OUT/and.sv $OUT/eq_$1_$2.sv; chparam -set NE $3 $C; hierarchy -top $C; proc; flatten; async2sync; opt -full; rename -top $2; opt_clean -purge; design -stash s$2;"; }
 timeout "${EQ_S:-900}" "$Y" -Q -q -l "$OUT/eq_$3.log" -p "$(r $3 old $1) $(r $3 new $1) design -copy-from sold -as old old; design -copy-from snew -as new new; equiv_make old new e; hierarchy -top e; opt_clean; equiv_simple; equiv_induct; equiv_status -assert" >/dev/null 2>&1; }
for n in 64 16; do eq $n "$OUT/new/$C.sv" n$n && echo "GX 0 == before, NE $n: $(grep -oE '[0-9]+ are proven and 0 are unproven' "$OUT/eq_n$n.log" | tail -1)" || bad "equivalence NE $n"; done
sed "s/assign y=(cnt=={{(W-1){1'b0}},1'b1});/assign y=(cnt=={{(W-2){1'b0}},2'd2});/" "$OUT/new/$C.sv" > "$OUT/mut.sv"; cmp -s "$OUT/mut.sv" "$OUT/new/$C.sv" && bad "mutant not applied"
eq 16 "$OUT/mut.sv" mut && bad "mutant proven equal" || { grep -qE "Found [0-9]+ unproven" "$OUT/eq_mut.log" && echo "red control equivalence: $(grep -oE 'Found [0-9]+ unproven' "$OUT/eq_mut.log" | tail -1)" || bad "mutant run broke"; }
for s in old new; do "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -O3 -DOT_QC_GS_GO -DCSEQ=qfd_sysface_cseq_single_rom $([ $s = new ] && echo -DGXV=3) -I$Q --top-module tb --Mdir "$OUT/obj_$s" -o sim "$H/tb_glue_gap.sv" \
  "$OUT/$s/$C.sv" "$OUT/$s/$W.sv" $AND "$Q/qfd_sysface_cseq_single_rom.sv" "$Q/qfd_sysface_cseq_single.sv" $D/ot_qwen_d2d_cal_seq.sv $D/ot_qwen_d2d_cal_seq_rom64_core.sv > "$OUT/build_$s.log" 2>&1 || { bad "build $s"; tail -5 "$OUT/build_$s.log"; exit 1; }; done
run() { # want rtl spacing tail ext mode
 n="$OUT/c_$2_$3_$4_$5_$6"; m=$(python3 -B "$H/glue_gap_images.py" gen $3 $4 $5 $6 "$n") || { bad "image $n: $m"; return; }
 "$OUT/obj_$2/sim" +img="$n" $(cat "$n.args") > "$n.out" 2>&1 || true; e=$(grep END "$n.out" || echo "no END"); d=$(python3 -B "$H/glue_gap_images.py" cmp "$n") && ok=1 || ok=0
 echo "$e" | grep -q "starts matched 108 check faults 0 calendar fault 0 sequencer fault 0 level changes 3" || ok=0
 [ $ok = $1 ] && echo "$([ $1 = 1 ] && echo pass || echo 'red control') $2 $m ext $5 $6: $d, ${e#END }" || bad "$2 $m ext $5 $6 (want $1): $d, $e"; }
run 1 new 16640 20924 3 none; run 1 new 17405 21971 3 none; run 1 new 32768 21971 3 none; run 1 new 98305 100001 3 none; run 1 new 15210 20924 3 none; run 1 old 15210 20924 0 fill
m=$(python3 -B "$H/glue_gap_images.py" gen 17405 21971 0 none "$OUT/x" 2>&1) && bad "17405 accepted with the switch off" || echo "red control: $m"
m=$(python3 -B "$H/glue_gap_images.py" gen 17405 21971 0 fill "$OUT/x" 2>&1) && bad "fillers accepted" || echo "red control: $m"
run 0 old 17405 21971 0 wrap; run 0 old 17405 21971 3 none
[ $rc = 0 ] && echo GLUE_GAP_PASS; exit $rc
