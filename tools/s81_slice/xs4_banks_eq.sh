#!/bin/bash
# xs4_banks_eq.sh OUTDIR [cases...] (cwd = repo root): sequential equivalence of ot_s81sl_xs4 with -DOT_S81SL_XS4_BANKS against the
# same file and form without it (lane RD-C1X-STREAMER 12-27).  The flops move into three bank modules, so names do not match:
# yosys builds a miter over all top outputs AND all memory-macro input pins (macros cut: their outputs are shared free inputs),
# and ABC reduces it by sequential cleanup and signal correspondence.  PROVEN = constant-0 output, 0 latches, 0 AND gates.
# Assumptions: every flop starts at 0; asynchronous resets modelled as synchronous; one clock.
# Cases: def, rdq (PROVEN required); ctl_wcopy (planted mutant in a bank write leaf, visible at a macro pin: must be refuted by BMC);
# kit (XBPIPE6 RDHOP5, large, on request).  The read-side mutants (BLATE, BDROP) need a primed calendar before they differ, too
# deep for BMC from reset: the lockstep bench (xs4_lockstep.sh, form banks) is their negative control.
set -u
O=$(realpath -m $1); shift; mkdir -p $O; CASES=${*:-def rdq ctl_wcopy}
Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}; ABC=$(dirname $Y)/yosys-abc
M=physical/asap7_memory_macros_v2
BB="$M/ot_rom_4096x72_m8/ot_rom_4096x72_m8_bb.v $M/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2_bb.v $M/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1_bb.v"
gen() {  # case common gate-only
  local n=$1 common=$2 gate=$3 side defs f=$O/$1.ys
  : > $f
  for side in gold gate; do
    defs="$common"; [ $side = gate ] && defs="$common -DOT_S81SL_XS4_BANKS $gate"
    { echo "design -reset"
      for b in $BB; do echo "read_verilog -lib $b"; done
      echo "read_verilog -sv -DSYNTHESIS $defs rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv"
      echo "hierarchy -check -top ot_s81sl_xs4"
      echo "proc; setattr -mod -unset keep_hierarchy; setattr -unset keep; setattr -mod -unset keep; flatten; memory; memory_map; opt -fast; opt_clean; async2sync; opt_clean"
      if [ $side = gate ]; then
        echo "cd ot_s81sl_xs4"
        for s in 0 1 2; do
          for m in 0 1 2 3 4 5 6 7; do echo "rename g_bank[$s].u_b.g_mac[$m].u_mem g_bank[$s].g_mac[$m].u_mem"; done
          for c in 0 1; do echo "rename g_bank[$s].u_b.g_ex[$c].u_em g_bank[$s].g_ex[$c].u_em"; done
        done
        echo "cd .."
      fi
      echo "expose -evert t:ot_rom_4096x72_m8 t:ot_sram_1r1w_128x256_m1_r2c2 t:ot_sram_1r1w2c_128x64_m1"
      echo "rename ot_s81sl_xs4 $side"
      echo "design -stash d_$side"; } >> $f
  done
  cat >> $f <<YS
design -reset
design -copy-from d_gold -as gold gold
design -copy-from d_gate -as gate gate
miter -equiv -flatten gold gate mit
hierarchy -top mit
flatten; async2sync; dffunmap; techmap; opt_clean; setundef -undriven -zero; setundef -init -zero; aigmap; opt_clean
write_aiger -zinit $O/$n.aig
YS
}
gen def "" ""
gen rdq "-DOT_S81SL_XS4_RDQ" ""
gen kit "-DOT_S81SL_XS_XBPIPE6 -DOT_S81SL_XS_RDHOP5" ""
gen ctl_wcopy "" "-DOT_S81SL_XS4_MUT_WCOPY"
for n in $CASES; do
  ( $Y -q -l $O/$n.ylog $O/$n.ys > $O/$n.yout 2>&1 || exit 0
    case $n in
      ctl_*) $ABC -c "read_aiger $O/$n.aig; strash; print_stats; bmc3 -F 60 -T 3000 -v" > $O/$n.abc 2>&1 ;;
      *) $ABC -c "read_aiger $O/$n.aig; strash; print_stats; scleanup; print_stats; lcorr; print_stats; scorr; print_stats; dprove -v; print_stats; write_aiger $O/$n.final.aig" > $O/$n.abc 2>&1 ;;
    esac ) &
done
wait
bad=0
for n in $CASES; do
  log=$O/$n.abc; fin=$O/$n.final.aig; refuted=0; proven=0
  grep -aqE "was asserted in frame|Networks are not equivalent" $log 2>/dev/null && refuted=1
  if [ $refuted = 0 ] && [ -f $fin ] && head -n1 $fin | grep -aqE '^aig [0-9]+ [0-9]+ 0 1 0$' && [ "$(sed -n 2p $fin)" = 0 ]; then proven=1; fi
  if [[ $n == ctl_* ]]; then
    if [ $refuted = 1 ]; then echo "$n: REFUTED as required (mutant caught)"; else echo "$n: BAD (mutant not caught or run failed)"; bad=1; fi
  else
    if [ $proven = 1 ]; then echo "$n: PROVEN"; else echo "$n: NOT PROVEN (see $log)"; bad=1; fi
  fi
done
[ $bad = 0 ] && echo XS4_BANKS_EQ PASS || echo XS4_BANKS_EQ FAIL
exit $bad
