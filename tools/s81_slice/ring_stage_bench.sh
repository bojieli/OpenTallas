#!/bin/bash
# ring_stage_bench.sh <outdir>  (cwd = repo root): register stage (relay rows, D 1) between the ring stop and the control plane of a slice,
# on ci_dir + ci_b and on dl_ev dl_e dl_wv dl_w dl_vv dl_vb (row set: tools/die_plan/ring_stage_rows.py).  Four real neighbour slices,
# random and directed beats, entry dates from a slot booking, all outputs compared every cycle (tb_s81sl_ring_stage, ring_stage_gen.py).
#   must PASS   no stage; stage in all slices; stage in some, neighbours without; local RD copy and delivered RD one cycle apart
#   must FAIL   dl data without its stage, ci_dir without, ci_b without; with a STICKY FAULT also: entry dates not shifted, both RD in one cycle
# Exit 0 = every expected verdict.  STOPS, SEEDS, HBS narrow the run.
set -u; O=$(realpath -m ${1:?outdir}); mkdir -p $O; SL=rtl/dsrom_sys/s81_dv/slice; T=tb_s81sl_ring_stage; bad=0; G=$PWD/tools/s81_slice/ring_stage_gen.py
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
build(){ # name stop plan hb defines
  $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-PINMISSING $5 +define+STOP=$2 "-GPLAN=4'b$3" -GHB=$4 --top-module $T -Mdir $O/obj_$1 -o Vtb \
    rtl/lib/ot_rst_relay.sv $SL/$2.sv $SL/ot_s81sl_xrt.sv $SL/test/$T.sv --build-jobs ${J:-4} -MAKEFLAGS 'OPT_FAST=-O1 OPT_SLOW=-O0' > $O/build_$1.log 2>&1 \
    || { echo "BUILD_FAILED $1"; grep -m4 %Error $O/build_$1.log; bad=1; return 1; }; }
rev4(){ echo $1 | rev; }                                   # gen: slice 0 first; PLAN parameter: slice 3 first
run(){ # name bin plan sched case seed want(PASS|FAIL|FAULT)
  local d=$O/$1; mkdir -p $d; python3 $G $d --plan $3 --sched $4 --case $5 --seed $6 > $d/gen.log || { echo "GEN_FAILED $1"; bad=1; return; }
  (cd $d && timeout 600 $O/obj_$2/Vtb > run.log 2>&1); rm -f $d/stim.mem $d/exp.mem
  local v=$(grep -m1 -oE "^(PASS|FAIL)$" $d/run.log) s=$(grep -m1 "^RING_STAGE" $d/run.log | cut -d' ' -f5-) ok=0
  case $7 in PASS) [ "$v" = PASS ] && ok=1;; FAIL) [ "$v" = FAIL ] && ok=1;; FAULT) [ "$v" = FAIL ] && echo "$s" | grep -q "first fault [0-9]" && ok=1;; esac
  [ $ok = 1 ] || bad=1; echo "$1 $v expected=$7 ok=$ok | $s"; }
for st in ${STOPS:-ot_s81sl_rstopt_xo ot_s81sl_rstopt ot_s81sl_rstop}; do for hb in ${HBS:-0 1}; do n=${st#ot_s81sl_}_hb$hb
  for p in 0000 1111 0101 0010; do build $n.$p $st $(rev4 $p) $hb "" || continue
    for s in ${SEEDS:-1 2 3}; do run $n.$p.mix$s $n.$p $p $p mix $s PASS; done; done
  p=1111
  for s in ${SEEDS:-1 2 3}; do run $n.unshifted$s $n.$p $p 0000 mix $s FAULT; done
  run $n.rdok $n.$p $p $p rdok 1 PASS; run $n.rdhit $n.$p $p $p rdhit 1 FAULT; run $n.rdok0 $n.0000 0000 0000 rdok 1 PASS
  for m in DLD CID CIB; do build $n.mut$m $st $p $hb +define+MUT_$m && run $n.mut$m $n.mut$m $p $p mix 1 FAIL; done
done; done
sha256sum $SL/ot_s81sl_rstopt_xo.sv $SL/ot_s81sl_rstopt.sv $SL/ot_s81sl_rstop.sv $SL/ot_s81sl_xrt.sv $SL/test/$T.sv $G > $O/shas
[ $bad = 0 ] && echo "RING_STAGE_GATE PASS" || echo "RING_STAGE_GATE FAIL"; exit $bad
