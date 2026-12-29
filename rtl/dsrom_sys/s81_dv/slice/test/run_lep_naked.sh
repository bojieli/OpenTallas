#!/bin/bash
# run_lep_naked.sh OUTDIR (cwd = repo root): OT_S81SL_LEP_NAKED on: fault wherever beats leave untagged in a run with windows;
# option off / fault term cut: the same losses are silent (only a command into an open window faults).  Both window limits are walked.
set -u; O=${1:?outdir}; mkdir -p "$O"; export PATH=$HOME/.local/opentallas-tools/verilator-5.050/bin:$PATH
T=rtl/dsrom_sys/s81_dv/slice; I="-y rtl/lib -y rtl/common -y rtl/link -y rtl/dsrom_sys/s81_ph -y rtl/dsrom_sys/s81_ph/coll -y rtl/hdc -y rtl/dsrom_sys/s81_link +incdir+rtl/dsrom_sys/s81_link"
b(){ verilator --binary --timing -j 4 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN --top-module tb $I $2 -Mdir "$O/b_$1" -o tb rtl/link/ot_link_crc32.sv $T/ot_s81sl_slice_lep.sv $T/test/tb_s81sl_lep_naked.sv > "$O/b_$1.log" 2>&1 || { echo BUILD FAIL $1; grep -m6 "%Error" "$O/b_$1.log"; exit 2; }; }
b on +define+OT_S81SL_LEP_NAKED; b off ""; b mut "+define+OT_S81SL_LEP_NAKED+OT_S81SL_LEP_MUT_NAKED"
bad=0
t(){ e=$1; shift; r=$("$O/b_$V/tb" "$@" +EXP=$e | grep RESULT); echo "$V $r"; case "$r" in *" PASS") ;; *) bad=1;; esac; }
for K in 1 2; do for V in on off mut; do F=1; [ $V != on ] && F=0
  for g in 0 40; do t 0 +KIND=$K +GAP=$g +LATE=0; t 0 +KIND=$K +GAP=$g +LATE=-1; t 1 +KIND=$K +GAP=0 +LATE=-2; for l in 1 2 3 40; do t $F +KIND=$K +GAP=$g +LATE=$l; done; done
  t 0 +KIND=$K +WIN=0
  t 1 +KIND=$K +GAP=0 +LATE=-4                # early: the RTL sees the second command while a window is open
done; done
[ $bad = 0 ] && echo NAKED PASS || echo NAKED FAIL
[ $bad = 0 ]
