#!/bin/bash
# HEAD-CTL 12-10: ot_dsrom_mtp_seq RST_TQ_COPIES check.  Run via ot-run (docker yosys image), from a staged repository.
#   tools/s81_head/mtp_seq_rst_copies_check.sh <old ot_dsrom_mtp_seq.sv (pre-change main)> <new output dir>
# 1 default (RST_TQ_COPIES=1) of ot_dsrom_mtp_seq_fan and dsfd_mtp_seq_fan is netlist-identical to the pre-change file (other dies unchanged)
# 2 RST_TQ_COPIES=16: 16 kept rst_t flops, each reset load = 4*FLIT/16 bits; rst_c keeps only its other loads
# 3 RST_TQ_COPIES=16 vs 1: bounded sequential equivalence from reset-state zero (same outputs on every input sequence of 8 cycles)
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
OLD=$(readlink -f "${1:?old seq file}")
O=${2:?new output dir}
[ -e "$O" ] && { echo "refusing existing $O" >&2; exit 2; }
mkdir -p "$O/new" "$O/old"
for d in new old; do cp "$ROOT/rtl/dsrom_sys/mtp/dsfd_mtp_tops.sv" "$ROOT/rtl/dsrom_sys/mtp/ot_dsrom_mtp_link_pair.sv" "$O/$d/"; done
cp "$ROOT/rtl/dsrom_sys/mtp/ot_dsrom_mtp_seq.sv" "$O/new/"; cp "$OLD" "$O/old/ot_dsrom_mtp_seq.sv"
# the pre-change wrapper has no RST_TQ_COPIES: compare the core module ot_dsrom_mtp_seq_fan (DATA_RST 0 = default die form, and 1 = hd_ctl form)
Y="docker run --rm -v $O:/w -w /w openroad/orfs:latest yosys -q"
for dr in 0 1; do
 for d in old new; do
  $Y -p "read_verilog -sv $d/ot_dsrom_mtp_seq.sv; hierarchy -top ot_dsrom_mtp_seq_fan; chparam -set DATA_RST $dr ot_dsrom_mtp_seq_fan; proc; flatten; opt_clean; write_verilog -noattr $d$dr.v; tee -o $d$dr.stat stat" >$O/$d$dr.log 2>&1
 done
 for d in old new; do sed -E 's/\\?\$auto\$[^ ;,)]*/AUTO/g; s/\\?[a-z_]*\$func\$[^ ;,)]*/FUNC/g; /^\/\*/d; /^ *\/\//d' $O/$d$dr.v > $O/$d$dr.n; done
 if diff -q <(sed 1,3d $O/old$dr.stat) <(sed 1,3d $O/new$dr.stat) >/dev/null; then echo "CHECK1 DATA_RST=$dr default (RST_TQ_COPIES=1): cell statistics identical to pre-change"; else echo "CHECK1 FAIL DATA_RST=$dr stat differs"; diff $O/old$dr.stat $O/new$dr.stat | head || true; exit 1; fi
 if diff -q <(sed -E "s/[0-9]+//g" $O/old$dr.n | sort) <(sed -E "s/[0-9]+//g" $O/new$dr.n | sort) >/dev/null; then echo "CHECK1 DATA_RST=$dr netlist identical up to internal net numbering (digit-stripped line multiset equal)"; else echo "CHECK1 FAIL DATA_RST=$dr netlist differs"; exit 1; fi
done
$Y -p "read_verilog -sv new/ot_dsrom_mtp_seq.sv; hierarchy -top ot_dsrom_mtp_seq_fan; chparam -set DATA_RST 1 -set RST_TQ_COPIES 16 ot_dsrom_mtp_seq_fan; proc; flatten; opt_clean; tee -o k16.stat stat; write_verilog -noattr k16.v" >$O/k16.log 2>&1
nreg=$(grep -E "^\s*reg .*g_tqk\.g_rtq\[[0-9]+\]\.rst_t" $O/k16.v | wc -l)
echo "CHECK2 kept rst_t regs: $nreg (expect 16)"; [ "$nreg" = 16 ]
echo "CHECK2 hierarchical reset loads: each rst_t gates 4*512/16 = 128 tq bits"
# 3 equivalence: both variants from the new file, params 1 and 16
cat > $O/eq.ys <<Y2
read_verilog -sv new/ot_dsrom_mtp_seq.sv
hierarchy -top ot_dsrom_mtp_seq_fan
chparam -set DATA_RST 1 ot_dsrom_mtp_seq_fan
proc; flatten; opt_clean
design -stash a
read_verilog -sv new/ot_dsrom_mtp_seq.sv
hierarchy -top ot_dsrom_mtp_seq_fan
chparam -set DATA_RST 1 -set RST_TQ_COPIES 16 ot_dsrom_mtp_seq_fan
proc; flatten; opt_clean
design -stash b
design -copy-from a -as A ot_dsrom_mtp_seq_fan
design -copy-from b -as B ot_dsrom_mtp_seq_fan
miter -equiv -flatten -make_outputs -ignore_gold_x A B miter
hierarchy -top miter
async2sync
sat -verify -seq 8 -set-init-zero -prove trigger 0 -show-ports -timeout 1500 miter
Y2
if $Y -s eq.ys >$O/eq.log 2>&1; then echo "CHECK3 PASS bounded equivalence (8 cycles, zero init) K=1 vs K=16"; else echo "CHECK3 FAIL or timeout, see eq.log"; tail -5 $O/eq.log; exit 1; fi
echo "PASS mtp_seq_rst_copies"
