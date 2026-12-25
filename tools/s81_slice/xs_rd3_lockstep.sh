#!/bin/bash
# xs_rd3_lockstep.sh OUT [XS_SV] [TB_DIR] (cwd = repo root): ot_s81sl_xs with OT_S81SL_XS_RD3 (+ GFLOCAL) against the same file without
#   defines, on the production schedules of xs_program.py: same xw_v / xw_d exactly 3 edges later, every edge; fault never missing.
#   PASS needs a clean ref (no fault), words with data, 0 mismatches.  Must FAIL: MUT_RD3ORD (read port ahead of write), MUT_RD3GRP (wrong BF
#   group), MUT_RD3Q (wrong q group).
set -u; O=$(realpath -m $1); mkdir -p $O; X=${2:-rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs.sv}; D=${3:-rtl/dsrom_sys/s81_dv/slice/test}
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
VROOT=$($V -V | sed -n 's/^ *VERILATOR_ROOT *= *//p' | head -1); CAT=results/rtl/dsrom_recovery_20261004/immutable_fullcatalog
S="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_rom.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8.v physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs_ctl.sv"
mk() { local p=$O/pair_$1.sv m=$O/obj_$1
  { sed -e 's/^module ot_s81sl_xs #/module ot_s81sl_xs_ref #/' $X; echo '`define OT_S81SL_XS_GFLOCAL'; echo '`define OT_S81SL_XS_RD3'; [ -n "$2" ] && echo "\`define $2"
    sed -e 's/^module ot_s81sl_xs #/module ot_s81sl_xs_new #/' $X; cat $D/tb_s81sl_xs_rd3_pair.sv; } > $p
  [ $(grep -c '^module ot_s81sl_xs_\(ref\|new\)' $p) = 2 ] || { echo RENAME_FAILED; exit 3; }
  $V --cc --exe --build -j 8 -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD --x-assign 0 --x-initial 0 -CFLAGS "-std=c++20 -O1" --prefix Vxs --top-module ot_s81sl_xs --Mdir $m +define+DSFD_PQ_STATIC_X2 $S $p $(realpath $D/tb_s81sl_xs_rd3.cpp) -o tb > $m.log 2>&1 || { echo "BUILD_FAILED $1"; grep -m5 -i error $m.log; exit 3; }; }
mk good ""; mk ord OT_S81SL_XS_MUT_RD3ORD; mk grp OT_S81SL_XS_MUT_RD3GRP; mk q OT_S81SL_XS_MUT_RD3Q; ALL=1
run() { local n=$1 v=$2 e=$3; shift 3; local w=$O/case_$n
  python3 tools/s81_slice/xs_program.py --out $w "$@" > $w.prog.log 2>&1 || { echo "RD3_CASE $n SETUP_FAILED"; tail -3 $w.prog.log; ALL=0; return; }
  (cd $w && $O/obj_$v/tb $w +OT_ROM_DIR=$w > run.log 2>&1); local r=$(sed -n 's/^RD3_VERDICT //p' $w/run.log) ok=0; [ "$r" = $e ] && ok=1 || ALL=0
  echo "RD3_CASE $n ${r:-CRASH} expected=$e ok=$ok :: $(grep -h '^RD3 \|FIRST_MISM\|REF_FAULT' $w/run.log | tr '\n' ' ' | cut -c1-260)"; }
run L0_near_s5  good PASS --stage-dir $CAT/stage0 --order near --slice 5
run L0_far_s0   good PASS --stage-dir $CAT/stage0 --order far --slice 0 --off 52
run L0_rand_s15 good PASS --stage-dir $CAT/stage0 --order rand --slice 15 --seed 7 --off 29
run L2_near_s9  good PASS --stage-dir $CAT/stage3 --order near --slice 9
run L2_rand_s3  good PASS --stage-dir $CAT/stage3 --order rand --slice 3 --seed 11 --off 44
run L2_far_s12  good PASS --stage-dir $CAT/stage3 --order far --slice 12 --off 61
run MUT_ord     ord FAIL --stage-dir $CAT/stage0 --order near --slice 5
run MUT_grp     grp FAIL --stage-dir $CAT/stage0 --order near --slice 5
run MUT_q       q   FAIL --stage-dir $CAT/stage0 --order near --slice 5
echo "XS_RD3_LOCKSTEP $([ $ALL = 1 ] && echo PASS || echo FAIL)"; [ $ALL = 1 ]
