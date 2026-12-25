#!/bin/bash
# ring_xs_bench.sh <outdir> (cwd = repo root): the compiled 16-slice x all-gather on the real ring with the x streamers (ring_xs_gen.py,
# tb_s81sl_ring_xs.sv).  Digit a slice, slice 0 first: 0 no register stage, 1 ci 1 dl 1, 2 ci 2 dl 1.
#   must PASS   the planned arrangement (none at s_0S s_0N s_3S s_3N, ci 2 dl 1 elsewhere), no stage, D 1, all D 2; local copy beside a delivered RD
#   must FAIL   dates for another arrangement: D 0 booked for one stop (commands' root, or a stop on the way), ci 1 booked for ci 2;
#               only dl, or only ci, of one stop booked 0 (ci: only the commands' roots, slices 8 and 9, send over ci here; at the
#               other stops ci changes nothing in this programme, test_ring_schedule.py)
#   with a FAULT  every slice offset, or one, one edge too small; local copy and delivered RD in one cycle
set -u; O=$(realpath -m ${1:?outdir}); mkdir -p $O; SL=rtl/dsrom_sys/s81_dv/slice; T=tb_s81sl_ring_xs; M=physical/asap7_memory_macros_v2; rm -f $O/BAD
ST=${STAGE_DIR:-results/rtl/dsrom_recovery_20261004/immutable_fullcatalog/stage0}
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
SRC="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv
 rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv $M/ot_rom_4096x72_m8/ot_rom_4096x72_m8.v $M/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v $M/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1.v
 $SL/ot_s81sl_xs_ctl.sv $SL/ot_s81sl_xs.sv $SL/ot_s81sl_xs4.sv $SL/ot_s81sl_rstopt_xo.sv $SL/ot_s81sl_rstopt.sv $SL/ot_s81sl_xrt.sv $SL/test/$T.sv"
[ -x $O/obj/Vtb ] || $V --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-PINMISSING -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 +define+OT_S81SL_XS4_RHOP=0 +define+OT_S81SL_XS4_PHOP=0 --top-module $T -Mdir $O/obj -o Vtb $SRC --build-jobs ${J:-8} -MAKEFLAGS 'OPT_FAST=-O1 OPT_SLOW=-O0' > $O/build.log 2>&1 \
  || { echo BUILD_FAILED; grep -m6 %Error $O/build.log; tail -n3 $O/build.log; echo "RING_XS_GATE FAIL"; exit 3; }
bits(){ echo $1 | rev | tr $2 $3; }
run(){ # name real sched case want(PASS|FAIL|FAULT)
  local d=$O/$1 v s ok=0; mkdir -p $d; python3 tools/s81_slice/ring_xs_gen.py $d --stage-dir $ST --real $2 --sched $3 --case $4 > $d/gen.log 2>&1 || { echo "GEN_FAILED $1: $(tail -n1 $d/gen.log)"; touch $O/BAD; return; }
  local n=$(python3 -c "import json;print(json.load(open('$d/info.json'))['cycles'])")
  (cd $d && timeout 1800 $O/obj/Vtb +OT_ROM_DIR=$d +plan=$(bits $2 2 1) +ci2=$(bits $2 12 01) +cycles=$n > run.log 2>&1); rm -f $d/stim.mem $d/exp.mem
  v=$(grep -m1 -oE "^(PASS|FAIL)$" $d/run.log); s=$(grep -m1 "^RING_XS" $d/run.log | cut -d' ' -f2-)
  case $5 in PASS) [ "$v" = PASS ] && ok=1;; FAIL) [ "$v" = FAIL ] && [ -n "$s" ] && ok=1;; FAULT) [ "$v" = FAIL ] && echo "$s" | grep -q "first fault [0-9]" && ok=1;; esac
  [ $ok = 1 ] || touch $O/BAD; echo "$1 $v expected=$5 ok=$ok | $s"; }
R=0022220022222222
set -- ok:$R:$R:ok:PASS none:0000000000000000:0000000000000000:ok:PASS d1:0011110011111111:0011110011111111:ok:PASS all2:2222222222222222:2222222222222222:ok:PASS \
  rdok:$R:$R:rdok:PASS offm1:$R:$R:offm1:FAULT offm1_s7:$R:$R:offm1@7:FAULT offm1_s14:$R:$R:offm1@14:FAULT rdhit:$R:$R:rdhit:FAULT \
  root8_0:$R:0022220002222222:ok:FAIL root8_1:$R:0022220012222222:ok:FAIL stop12_0:$R:0022220022220222:ok:FAIL stop3_0:$R:0020220022222222:ok:FAIL s3_2:$R:0022222022222222:ok:FAIL \
  root8_dl0:$R:0022220032222222:ok:FAIL root8_ci0:$R:0022220042222222:ok:FAIL root9_dl0:$R:0022220023222222:ok:FAIL root9_ci0:$R:0022220024222222:ok:FAIL \
  stop12_dl0:$R:0022220022223222:ok:FAIL stop5_dl0:$R:0022230022222222:ok:FAIL
for c in ${CASES:-"$@"}; do while [ $(jobs -rp | wc -l) -ge ${P:-3} ]; do wait -n; done; run ${c//:/ } & done; wait
sha256sum $SRC tools/s81_slice/ring_xs_gen.py tools/s81_slice/ring_schedule.py > $O/shas
if [ -e $O/BAD ]; then echo "RING_XS_GATE FAIL"; exit 1; fi; echo "RING_XS_GATE PASS"
