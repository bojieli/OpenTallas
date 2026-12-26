#!/bin/bash
# WORK=<scratch folder> run.sh : lockstep of dsdv_idx_rg3 with register stages against the same source with every stage parameter at 0
# (tb_irg_stages.sv: same q / s chains, own memory model each; qo, so and fault equal on EVERY edge, no fault).  Score engine columns and
# tail are stand-ins with the same ports and latency (irg_standins.sv): this proves order, slots and calendar, not the arithmetic.
#   run.sh          stages off, stages on (seeds, paces, latencies, reset lengths)          run.sh mutants   red controls
# Start time T0 that the stages below need, 6 seeds each, steps of 40 (reference -> with stages): scan jobs P 3: memory latency 60 200 -> 240, 100 240 -> 280,
# 200 360 -> 400; list jobs P 4: 280 -> 440, 560 -> 640, 1400 -> 1440 (list words are read one at a time, so the run-ahead builds up more slowly).
# Netlist with the stages off = netlist of the source before the stages: eq0.sh OLD.sv NEW.sv "" NAME; red control eq0.sh OLD.sv NEW.sv "-set SQS 2" NAME.
set -u; H=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd $H/../../.. && pwd); W=${WORK:?set WORK to a scratch folder}; cd $ROOT; V=${VERILATOR:-verilator}
SRC=physical/die_plan/s81/bind/source_modules/portfix178/dsdv_idx_rg3.sv
ON="-GKT=13 -GKB=32'h0d0b0805 -GSRS=9 -GSQS=2 -GLWS=3 -GLMS=11 -GLAS=3 -GLQS=3 -GPAS=5 -GHRS=1 -GGSS=1 -GHXS=2 -GEOS=5 -GQCS=9 -GQLS=1 -GLRS=2 -GLRQ=3"
export H ROOT W V SRC ON
build(){ d=$W/$1; mkdir -p $d; F='s/dsdv_idx_rg2_chunk #/fk_chunk #/;s/dsdv_idx_rg2_tail u_t/fk_tail u_t/'     # NAME "<-G>" SOURCE
  sed -e 's/^module dsdv_idx_rg3 #/module dsdv_idx_rg3_ref #/' -e "$F" $SRC > $d/ref.sv; sed -e "$F" $3 > $d/st.sv
  sed -n '/^module dsdv_idx_rg2_m1k/,/^endmodule/p' rtl/dsrom_sys/s81_dv/idx/dsdv_idx_rg2.sv > $d/m1k.sv
  $V --binary --timing -j 3 -O3 -Wno-fatal -Wno-lint -Wno-MULTIDRIVEN --top-module tb --Mdir $d/o -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0" $2 rtl/lib/ot_rst_relay.sv \
    rtl/hdc/ot_hdc_prefix.sv physical/asap7_memory_macros/ot_sram_1r1w_1024x256_m2_r2c2/ot_sram_1r1w_1024x256_m2_r2c2.v $d/m1k.sv $H/irg_standins.sv $d/ref.sv $d/st.sv $H/tb_irg_stages.sv > $d/build.log 2>&1 \
    || { echo "BUILD FAILED $1, see $d/build.log"; return 1; }; }
sim(){ timeout 100 $W/$1/o/Vtb "${@:2}" | grep -E '^(PASS|FAIL)' || echo "FAIL no result"; }
S1="${ON/-GLWS=3/-GLWS=16}"; S1="${S1/-GPAS=5/-GPAS=0}"; export S1       # stage counts at which count_before_write matters
mutant(){ g=$ON; [ $1 = count_before_write ] && g=$S1; python3 -I $H/mutants.py $SRC $1 $W/m_$1.sv && build m_$1 "$g" $W/m_$1.sv || { echo "$1: NOT RUN"; return; }
  n=0; for s in 1 2 3; do sim m_$1 +SEED=$s | grep -q ^FAIL && n=$((n+1)); done; echo "$1: red on $n of 3 seeds"; }
export -f build sim mutant
if [ "${1:-}" = mutants ]; then build s1 "$S1" $SRC && for s in 1 2 3; do echo "LWS 16, PAS 0, no fault +SEED=$s : $(sim s1 +SEED=$s)"; done
  python3 -I $H/mutants.py $SRC | tr ' ' '\n' | xargs -P ${PAR:-3} -I{} bash -c 'mutant {}'; exit; fi
build off "" $SRC && build on "$ON" $SRC || exit 1; bad=0
one(){ r=$(sim "$@"); echo "$* : $r"; case $r in PASS*) ;; *) bad=1;; esac; }
for s in 1 2 3; do one off +SEED=$s; done
for s in 1 2 3 4 5 6; do one on +SEED=$s; done
for s in 7 8 9; do one on +SEED=$s +J=24 +MODE=1 +PMIN=4 +T0=480; one on +SEED=$s +J=24 +LAT=200 +T0=1440 +PMIN=5; one on +SEED=$s +J=24 +GAP=9 +LAT=20 +T0=900
  one on +SEED=$s +J=24 +MODE=0 +PMIN=3 +PMAX=3 +GAP=1 +T0=400; for w in 64 9 3; do one on +SEED=$((s+4)) +J=16 +RST=$w; done; done
# stage counts of the places computed from the rows of svc_lo rs t2, t3, t5, t4 and t7 (irgplace.py, 25 Dec; channel 3 is next to the merge point)
R="-GSQS=2 -GLWS=3 -GLAS=3 -GLQS=3 -GPAS=3 -GHRS=1 -GGSS=1 -GHXS=2 -GEOS=11 -GQCS=10 -GLRS=3 -GLRQ=3 -GLMS=4 -GSRS=10"
build t2 "-GKT=13 -GKB=32'h04060a0d $R" $SRC && build t3 "-GKT=13 -GKB=32'h04070a0d $R" $SRC && build t5 "-GKT=14 -GKB=32'h04070b0e $R" $SRC || exit 1
Q="-GSQS=2 -GLWS=3 -GLAS=3 -GLQS=3 -GHRS=1 -GGSS=1 -GHXS=2 -GEOS=11 -GQCS=10 -GLRS=2 -GLRQ=3 -GLMS=3"
build t4 "-GKT=11 -GKB=32'h0406090b -GSRS=9 -GPAS=3 $Q" $SRC && build t7 "-GKT=10 -GKB=32'h0305080a -GSRS=8 -GPAS=2 $Q" $SRC || exit 1
for t in t2 t3 t5 t4 t7; do for s in 1 2 3 4; do one $t +SEED=$s +J=24 +MODE=0 +PMIN=3 +T0=400; one $t +SEED=$s +J=24 +MODE=1 +PMIN=4 +T0=480; done; done
[ $bad = 0 ] && echo "IRG STAGES PASS" || { echo "IRG STAGES FAIL"; exit 1; }
