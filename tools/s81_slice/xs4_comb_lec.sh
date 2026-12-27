#!/bin/bash
# xs4_comb_lec.sh CLONE GOLD_SV OUTDIR (XS4-POR, cwd = repo root or any): combinational LEC of ot_s81sl_xs4 for a change that keeps every
# register (names 1:1): after flatten every flip-flop and every memory macro instance is cut into ports on both sides (expose -evert-dff /
# -evert), so all register next-state, enable and macro-pin logic and every output is compared as a function of the register and macro
# outputs, without induction.
# Known flow residue, present gold against gold too (XS4-POR 12-27): one bit, u_ctl.p1_gobf (read of an internal memory in unchanged ctl
# text) stays unproven, so the last line then reads FAIL; compare the unproven list with a gold-against-gold run.  DEFS / GATE_DEFS (env) as in xs4_lec.sh.  Last line XS4_COMB_LEC EQUIVALENT | FAIL.
set -euo pipefail
C=$1; G=$2; O=$3; mkdir -p $O
Y=~/.local/opentallas-tools/yosys-0.68/bin/yosys; [ -x $Y ] || Y=yosys
M=$C/physical/asap7_memory_macros_v2
SUP="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv"
BB="$M/ot_rom_4096x72_m8/ot_rom_4096x72_m8_bb.v $M/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2_bb.v $M/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1_bb.v"
side() {  # name file
  echo "design -reset"
  for b in $BB; do echo "read_verilog -lib $b"; done
  for f in $SUP; do echo "read_verilog -sv -DSYNTHESIS -DDSFD_PQ_STATIC_X2 $C/$f"; done
  local g=""; [ $1 = gate ] && g="${GATE_DEFS:-}"
  echo "read_verilog -sv -DSYNTHESIS -DDSFD_PQ_STATIC_X2 ${DEFS:-} $g $2"
  echo "hierarchy -check -top ot_s81sl_xs4"
  echo "proc; memory; setattr -mod -unset keep_hierarchy *; setattr -unset keep; flatten; rename -hide w:g_bp* w:g_qp* w:bp* w:qp* w:*func* w:g_bk*.x w:g_qk*.x; async2sync; setundef -zero; opt_clean"
  echo "expose -evert t:ot_rom_4096x72_m8 t:ot_sram_1r1w_128x256_m1_r2c2 t:ot_sram_1r1w2c_128x64_m1"
  echo "expose -evert-dff; opt_clean"
  echo "tee -o $O/cells_$1.txt stat"
  echo "rename ot_s81sl_xs4 $1"
  echo "design -stash $1"
}
{ side gold $G; side gate $C/rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv
  echo "design -reset"
  echo "design -copy-from gold -as gold gold"
  echo "design -copy-from gate -as gate gate"
  echo "equiv_make gold gate eq"
  echo "hierarchy -top eq"
  echo "equiv_simple"
  echo "tee -o $O/equiv_status.txt equiv_status"
  echo "equiv_status -assert"
} > $O/lec.ys
$Y -q -l $O/lec.log -s $O/lec.ys && echo XS4_COMB_LEC EQUIVALENT || { tail -20 $O/lec.log; echo XS4_COMB_LEC FAIL; exit 1; }
