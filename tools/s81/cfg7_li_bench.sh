#!/bin/bash
# cfg7_li_bench.sh <src root> <out dir> [NLAT=8] [NTRIAL=10]: gate of the latency-insensitive cfg ROM read (LI-ROMREAD 12-06):
# ot_s81_cfg7_seq_li (PQ 0 / PQ 1), ot_s81_cfg7_seq_li_bf, ot_s81_cfg7_seq_li_bfp behind +define+OT_S81_CFG7_LI with random stage
# depths 0..NLAT per ROM and per direction; q / valid skew up to 3 stages must PASS; every negative control must FAIL.
# Also: the file is empty without the define (compiles to no module).
set -u
SRC=$1; OUT=$2; NLAT=${3:-8}; NTR=${4:-10}; mkdir -p $OUT; rm -f $OUT/bad_*
F="$SRC/rtl/v41die/ot_s81_cfg7_seq_li.sv $SRC/rtl/dsrom_sys/s81_die_bind/ot_s81_bf_prog_seq.sv $SRC/rtl/lib/ot_rst_relay.sv $SRC/rtl/v41die/test/tb_ot_s81_cfg7_seq_li.sv"
v=PASS
run() { l=$1; want=$2; shift 2
  iverilog -g2012 -s tb_ot_s81_cfg7_seq_li -DOT_S81_CFG7_LI -Ptb_ot_s81_cfg7_seq_li.NLAT=$NLAT -Ptb_ot_s81_cfg7_seq_li.NTRIAL=$NTR "$@" -o $OUT/$l.vvp $F > $OUT/build_$l.log 2>&1 || { echo "$l BUILD_FAIL: $(head -3 $OUT/build_$l.log | cut -c1-300)"; touch $OUT/bad_$l; return; }
  vvp -n $OUT/$l.vvp > $OUT/run_$l.log 2>&1
  if grep -q "^PASS" $OUT/run_$l.log; then got=PASS; else got=FAIL; fi
  echo "$l $got (want $want): $(grep -E '^PASS|LI FAIL|FATAL|rror' $OUT/run_$l.log | head -1 | cut -c1-260)"
  [ $got = $want ] || touch $OUT/bad_$l
}
P=-Ptb_ot_s81_cfg7_seq_li
run pq0 PASS $P.PQ=0 &
run pq1 PASS $P.PQ=1 &
run bf PASS $P.PQ=0 -DTB_LI_BF &
run bfp PASS $P.PQ=0 -DTB_LI_BFP &
run pq0_s2 PASS $P.PQ=0 $P.SEED=2 &
run pq1_s3 PASS $P.PQ=1 $P.SEED=3 &
run pq1_skew3 PASS $P.PQ=1 -DTB_LI_SKEW=3 &
run bfp_skew3 PASS $P.PQ=0 -DTB_LI_BFP -DTB_LI_SKEW=3 $P.SEED=4 &
run pq0_rvd0 PASS $P.PQ=0 -DOT_S81_CFG7_LI_RVD=0 &
wait
run m_dlate FAIL $P.PQ=0 -DTB_LI_MUT_DLATE &
run m_dearly FAIL $P.PQ=0 -DTB_LI_MUT_DEARLY &
run m_drop FAIL $P.PQ=1 -DTB_LI_MUT_DROP &
run m_askew FAIL $P.PQ=0 -DTB_LI_MUT_ASKEW &
run m_skew4 FAIL $P.PQ=0 -DTB_LI_SKEW=4 &
run m_nowait FAIL $P.PQ=0 -DOT_S81_CFG7_LI_MUT_NOWAIT &
run m_order FAIL $P.PQ=1 -DOT_S81_CFG7_LI_MUT_ORDER &
run m_noout FAIL $P.PQ=0 -DOT_S81_CFG7_LI_MUT_NOOUT &
run m_nofault FAIL $P.PQ=0 -DOT_S81_CFG7_LI_MUT_NOFAULT &
run m_nobootq FAIL $P.PQ=0 -DOT_S81_CFG7_LI_MUT_NOBOOTQ &
run m_noguard FAIL $P.PQ=1 -DOT_S81_CFG7_LI_MUT_NOGUARD &
run m_row FAIL $P.PQ=0 -DTB_LI_BFP -DOT_S81_CFG7_LI_MUT_ROW &
wait
# define off: the file holds no module
if iverilog -g2012 -E -o $OUT/off.pp $SRC/rtl/v41die/ot_s81_cfg7_seq_li.sv 2> $OUT/off.log && ! grep -q "module" $OUT/off.pp; then echo "define_off EMPTY (want EMPTY)"; else echo "define_off NOT_EMPTY"; v=FAIL; fi
ls $OUT/bad_* > /dev/null 2>&1 && v=FAIL
echo "CFG7_LI_BENCH $v"; [ $v = PASS ]
