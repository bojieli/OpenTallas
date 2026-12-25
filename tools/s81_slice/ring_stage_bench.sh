#!/bin/bash
# ring_stage_bench.sh <outdir>  (cwd = repo root): register stage (relay rows, D 1) between the ring stop and the control plane of a slice,
# on ci_dir + ci_b (D 1 or D 2) and on dl_ev dl_e dl_wv dl_w dl_vv dl_vb (D 1; row set: tools/die_plan/ring_stage_rows.py).  Real ring stops and
# control planes, random and dense beats with entry dates from a slot booking, all outputs compared every cycle (tb_s81sl_ring_stage, ring_stage_gen.py).
# SETS: 4x1 / 4x3 = four neighbours on ot_s81sl_xrt1 / xrt3; 16 = the whole ring, s_3S and s_4S on xrt3, in the bound slices' pin flop form.  A digit per slice: 0 no stage, 1 D 1, 2 ci D 2.
#   must PASS   no stage, all, some, D 1 / D 2 / none mixed; the ring with s_0S s_0N s_3S s_3N without a stage; directed neighbours in time (*ok, sois)
#   must FAIL   dates for another ci depth; dl data, ci_dir or ci_b without its stage, ci_dir or ci_b with one register where the other has two;
#   with a STICKY FAULT: dates without the stage; two sources in one cycle: local copy and delivered RD, ci beat and passing beat, ci beat and own x beat
# Exit 0 = every expected verdict.  STOPS, SETS, SEEDS narrow the run; P cases run at once.
set -u; O=$(realpath -m ${1:?outdir}); mkdir -p $O; SL=rtl/dsrom_sys/s81_dv/slice; T=tb_s81sl_ring_stage; bad=0; G=$PWD/tools/s81_slice/ring_stage_gen.py
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
build(){ # name stop slices xrt3-bits
  $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-PINMISSING +define+STOP=$2 -GNS=$3 -GN=$N -GLAND=$L "-GHB=$3'b$4" --top-module $T -Mdir $O/obj_$1 -o Vtb \
    rtl/lib/ot_rst_relay.sv $SL/$2.sv $SL/ot_s81sl_xrt.sv $SL/test/$T.sv --build-jobs ${J:-4} -MAKEFLAGS 'OPT_FAST=-O2 OPT_SLOW=-O1' > $O/build_$1.log 2>&1 \
    || { echo "BUILD_FAILED $1"; grep -m4 %Error $O/build_$1.log; bad=1; return 1; }; }
rev(){ echo $1 | command rev; }                             # digits here: slice 0 first; plusargs: last slice first
bits(){ rev $(echo $1 | tr $2 $3); }
one(){ # name bin arrangement(0 no stage, 1 D 1, 2 ci D 2) dates(same digits) case seed want(PASS|FAIL|FAULT) [mutant]
  local d=$O/$1; mkdir -p $d; python3 $G $d --ring ${#3} $EG --hb $X3 --plan $(echo $3 | tr 2 1) --sched $(echo $4 | tr 2 1) --ci $4 --case $5 --seed $6 --cycles $N > $d/gen.log 2>&1 || { echo "GEN_FAILED $1"; touch $O/BAD; return; }
  (cd $d && timeout 900 $O/obj_$2/Vtb +plan=$(bits $3 2 1) +ci2=$(bits $3 12 01) ${8:++mut=$8} > run.log 2>&1); rm -f $d/stim.mem $d/exp.mem
  local v=$(grep -m1 -oE "^(PASS|FAIL)$" $d/run.log) s=$(grep -m1 "^RING_STAGE" $d/run.log | cut -d' ' -f4-) ok=0
  case $7 in PASS) [ "$v" = PASS ] && ok=1;; FAIL) [ "$v" = FAIL ] && ok=1;; FAULT) [ "$v" = FAIL ] && echo "$s" | grep -q "first fault [0-9]" && ok=1;; esac
  [ $ok = 1 ] || touch $O/BAD; echo "$1 $v expected=$7 ok=$ok | $s"; }
run(){ while [ $(jobs -rp | wc -l) -ge ${P:-4} ]; do wait -n; done; one "$@" & }
rm -f $O/BAD
for st in ${STOPS:-ot_s81sl_rstopt_xo ot_s81sl_rstopt ot_s81sl_rstop}; do for g in ${SETS:-4x1 4x3 16}; do n=${st#ot_s81sl_}.$g
  case $g in 4x1) X3=0000; o=0000; A="1111 0101 0010 2222 0202 0020 1212 2101";; 4x3) X3=1111; o=0000; A="1111 0101 0010 2222 0202 0020 1212 2101";;
    16) X3=0000001010000000; o=0000000000000000; A="0022220022222222 2222222222222222 0012210021221122 0011110011111111";; esac
  EG=""; [ $st = ot_s81sl_rstopt_xo ] && EG=--egress; N=3000; L=0; [ $g = 16 ] && { N=1500; L=1; }
  build $n $st ${#X3} $(rev $X3) || continue
  for a in $o $A; do for s in ${SEEDS:-1 2 3}; do for c in mix full xmix xfull; do run $n.$a.$c$s $n $a $a $c $s PASS; done; done; done
  for a in $A; do one=$(echo $a | tr 2 1); swap=$(echo $a | tr 12 21)
    for s in ${SEEDS:-1 2 3}; do run $n.$a.unshifted$s $n $a $o xfull $s FAULT                        # dates without any stage
      [ $one = $a ] || run $n.$a.ci1dates$s $n $a $one xfull $s FAIL                                  # dates for one ci register
      [ $one = $a ] || [ $swap = $one ] || run $n.$a.swapped$s $n $a $swap xfull $s FAIL; done; done
  for a in ${A%% *} $(echo $A | cut -d' ' -f4); do one=$(echo $a | tr 2 1); SO=""; [ $X3 = 0000 ] || SO="sook:PASS sois:PASS sohit:FAULT"
    for k in rdok:PASS ciok:PASS xfok:PASS rdhit:FAULT cihit:FAULT xfhit:FAULT $SO; do run $n.$a.${k%:*} $n $a $a ${k%:*} 1 ${k#*:}; done
    [ -z "$SO" ] || [ $one = $a ] || run $n.$a.sois_ci1dates $n $a $one sois 1 FAIL                   # issuer command not moved with the SO gather
    M="DLD CID CIB"; [ $one = $a ] || M="$M CID1 CIB1"; for m in $M; do run $n.$a.mut$m $n $a $a xfull 1 FAIL $m; done; done
done; done
wait; [ -e $O/BAD ] && bad=1
sha256sum $SL/ot_s81sl_rstopt_xo.sv $SL/ot_s81sl_rstopt.sv $SL/ot_s81sl_rstop.sv $SL/ot_s81sl_xrt.sv $SL/test/$T.sv $G > $O/shas
[ $bad = 0 ] && echo "RING_STAGE_GATE PASS" || echo "RING_STAGE_GATE FAIL"; exit $bad
