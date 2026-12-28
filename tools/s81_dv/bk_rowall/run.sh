#!/usr/bin/env bash
# run.sh OUT: OT_BKSEL_ROWALL of dsdv_bk_selids in the chain selection -> service slice -> HBM (tb_rowall.sv); VERILATOR, JOBS from the environment.
# Exit 0 only if every case ends as written beside it (P pass, F fail: the controls), the text without the define is that of BASE (a copy of the
# source before the change, optional), and the existing bench run_selchain.sh passes with the define on and the job switch at 0.
set -u; H=$(cd "$(dirname "$0")" && pwd); T=$(cd "$H/../../.." && pwd); O=$1; mkdir -p "$O"; V=${VERILATOR:-verilator}; S=$T/physical/die_plan/s81/bind/source_modules/portfix178/dsdv_idx_l20s.sv; rc=0
ex(){ awk "/^module $2[ #(]/{p=1} p{print} p&&/^endmodule/{exit}" $1; }
ex $T/rtl/dsrom_sys/s81_dv/unit/dsdv_seq_host.sv dsdv_sh_selr > $O/sel.sv; ex $T/rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs.sv dsdv_svc_selq >> $O/sel.sv
awk '/^module ot_hdc_v41x_attn_s\y/{p=1} p{print} p&&/^ *\);/{print "endmodule"; exit}' $T/rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv > $O/eng.sv
D="-DOT_BKQ_ECO3 -DOT_BKSEL_A3P -DOT_BKSEL_L4 -DOT_BKSEL_IDSP -DOT_BKSEL_RB1 -DOT_BKSEL_HCNT"; grep -q OT_BKSEL_FLTSTOP $S && D="$D -DOT_BKSEL_FLTSTOP"
# off = the same text as before
if [ -n "${BASE:-}" ]; then for d in "" "$D"; do for f in $BASE $S; do $V -E -P $d $f | tr -d ' \n\t' > $O/$(echo $f | md5sum | cut -c1-8).i; done
 cmp $O/$(echo $BASE | md5sum | cut -c1-8).i $O/$(echo $S | md5sum | cut -c1-8).i && echo "OFF identical" || { echo "OFF DIFFERENT"; rc=1; }; done; fi
b(){ n=$1; shift; $V --binary --timing -j ${JOBS:-8} -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -DOT_SVC_ALLQ "$@" --top-module tb_rowall -Mdir $O/$n $O/eng.sv $O/sel.sv $T/rtl/dsrom_sys/s81_link/ot_s81_hbm_pcc.sv $T/rtl/hdc/v41x/ot_hdc_v41x_kreg.sv $T/rtl/hdc/ot_hdc_delay.sv \
 $T/physical/asap7_memory_macros/ot_sram_1r1w_256x256_m2_r2c2/ot_sram_1r1w_256x256_m2_r2c2.v $T/rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv $O/enc_$n.sv $H/tb_rowall.sv > $O/b_$n.log 2>&1 || { echo BUILD FAIL $n; grep -m8 "%Error" $O/b_$n.log | cut -c1-220; }; }
for n in die plain; do { ex $T/rtl/dsrom_sys/s81_dv/unit/bk/dsdv_bk_sel.sv dsdv_bk_rrd; echo '`define ROWALL_ARG , lo8, ra'; ex $S dsdv_bk_selids; } > $O/enc_$n.sv; done; { ex $T/rtl/dsrom_sys/s81_dv/unit/bk/dsdv_bk_sel.sv dsdv_bk_rrd; ex $S dsdv_bk_selids; } > $O/enc_base.sv
b die $D -DOT_BKSEL_ROWALL & b plain -DOT_BKSEL_ROWALL -DOT_SVC_DIEPOS & b base $D & wait
c(){ w=$1; n=$2; shift 2; r=$(timeout 900 $O/$n/Vtb_rowall "$@" | grep ROWALL); case "$r" in "ROWALL PASS"*) g=P;; "ROWALL FAIL"*) g=F;; *) g=X;; esac; [ $g = $w ] || rc=1; echo "$([ $g = $w ] && echo ok || echo WRONG) $n $*: $r"; }
for n in die plain; do for a in "P +SEL=0" "P +SEL=0 +SEED=2" "P +SEL=1" "P +SEL=2" "P +SEL=0 +K=7" "P +SEL=1 +NEW=1" "P +SEL=1 +NEW=70" "P +SEL=1 +NEW=512 +GAP=60" \
 "F +SEL=1 +NEW=512" "F +SEL=0 +OV=1" "F +SEL=1 +K=33 +OV=1" "F +SEL=0 +A=0" "F +SEL=1 +NEW=70 +PREV=1"; do set -- $a; w=$1; shift; c $w $n "$@"; done; done
c P die +SEL=0 +POS=1     # without OT_SVC_DIEPOS the slices ignore the position
c F plain +SEL=0 +POS=1   # with it CFG must say position 0 on every die
c F base +SEL=0           # without OT_BKSEL_ROWALL
[ -n "${VERILATOR:-}" ] && export PATH=$(dirname $VERILATOR):$PATH
sed "s#^R=.*; O=#R=$T; O=#; s#\$R/rtl/dsrom_sys/s81_dv/idx/dsdv_idx_l20s.sv#$S $T/rtl/dsrom_sys/s81_dv/unit/bk/dsdv_bk_sel.sv#; s#+define+DSFD_HOST_C_STATIC#+define+DSFD_HOST_C_STATIC $D -DOT_BKSEL_ROWALL#" $T/rtl/dsrom_sys/s81_dv/unit/test/run_selchain.sh > $O/sc.sh
bash $O/sc.sh $O/sc > $O/sc.txt 2>&1; grep -c "verdict=" $O/sc.txt; grep "SELCHAIN_GATE" $O/sc.txt; grep -q "SELCHAIN_GATE PASS" $O/sc.txt || rc=1
echo "ROWALL_RUN rc $rc"; exit $rc
