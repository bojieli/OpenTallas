#!/bin/bash
# run_s81_kp4_lp_breg.sh <src root> <out dir> [<kit rtl dir>]: exactness of OT_S81_KP4_CHN_OREG (+1) / OT_S81_KP4_DLY_RQ (0) /
# OT_S81_LPL_LOCALVLD (0) on the landed KP4 decoder; base must PASS, mutants must FAIL.  Fleet only (ot-run); verilator.
# SERDES-DLY-WLOCK 12-06: OT_S81_KP4_DLY_WLOCK (0, negedge lockup on u_dly.w_d) joins the new form; mutant WLOCK_MUT_POS must FAIL.
set -u
SRC=$(cd "$1" && pwd); OUT=$2; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
L=rtl/dsrom_sys/s81_link
if [ -n "${3:-}" ]; then K=$(cd "$3" && pwd); COMMON=$K/ot_s81_kp4_common.sv; BM=$K/ot_s81_kp4_bm.sv; SYN=$K/ot_s81_kp4_dsyn.sv; DLY=$K/ot_s81_kp4_ddly.sv; OUTT=$K/ot_s81_kp4_dout.sv; LAND=$K/ot_pl_land.sv; ENC=$K/ot_s81_kp4_enc.sv; LP=$K/ot_s81_kp4_dec_native_flat_lp.sv
else COMMON=$SRC/$L/ot_s81_kp4_common.sv; BM=$SRC/$L/ot_s81_kp4_bm.sv; SYN=$SRC/$L/ot_s81_kp4_dsyn.sv; DLY=$SRC/$L/ot_s81_kp4_ddly.sv; OUTT=$SRC/$L/ot_s81_kp4_dout.sv; LAND=$SRC/rtl/common/landed_parent/ot_pl_land.sv; ENC=$SRC/$L/ot_s81_kp4_enc.sv; LP=$SRC/$L/lp/ot_s81_kp4_dec_native_flat_lp.sv; fi
sed -e 's/module ot_s81_kp4_dec_native_flat_lp\b/module ot_s81_kp4_dec_native_flat_lp_base/' -e 's/OT_S81_KP4_CHN_OREG/OT_BASEOFF_CHN_OREG/g' -e 's/OT_S81_KP4_DLY_RQ/OT_BASEOFF_DLY_RQ/g' -e 's/OT_S81_LPL_LOCALVLD/OT_BASEOFF_LOCALVLD/g' -e 's/OT_S81_KP4_DLY_WLOCK/OT_BASEOFF_DLY_WLOCK/g' "$LP" > "$OUT/lp_base.sv"
TB=${TB:-$SRC/$L/tb_s81_kp4_lp_breg.sv}
F="$COMMON $ENC $BM $SYN $DLY $SRC/$L/ot_s81_kp4_dchn.sv $OUTT $SRC/physical/asap7_memory_macros/ot_sram_1r1w2c_64x546_m1/ot_sram_1r1w2c_64x546_m1.v $SRC/physical/asap7_memory_macros/ot_sram_1r1w_32x546_m1/ot_sram_1r1w_32x546_m1.v $LAND $LP $OUT/lp_base.sv $TB"
KITD="-DOT_KP4_DEC_HARD -DOT_S81_KP4_AM_FACE3 -DOT_S81_RCK_RELAY4 -DOT_S81_LPL_CHUNK -DOT_S81_KP4_AMOK_PIPE -DOT_S81_KP4_ENC_PW16 -DOT_S81_LPL_MIDVLD -DOT_S81_DCHN_KLOCK -DOT_S81_KP4_SYN_NG12 -DOT_S81_KP4_SYN_SCOPY -DOT_S81_KP4_ENC_LA"
NEWD="-DOT_S81_KP4_CHN_OREG -DOT_S81_KP4_DLY_RQ -DOT_S81_LPL_LOCALVLD -DOT_S81_KP4_DLY_WLOCK"
IMG=${VERILATOR_IMAGE:-verilator/verilator:v5.032}
D="docker run --rm -u $(id -u):$(id -g) -e CCACHE_DISABLE=1 -v $SRC:$SRC -v $OUT:$OUT ${K:+-v $K:$K} -v $(dirname $TB):$(dirname $TB) -w $OUT"
run() { l=$1; shift
  $D $IMG --binary --timing -j 8 -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-UNOPTFLAT +incdir+$SRC/$L --top-module tb_s81_kp4_lp_breg $KITD $NEWD "$@" --Mdir $OUT/$l -o tb $F > $OUT/build_$l.log 2>&1 || { echo "$l BUILD_FAIL"; return 2; }
  $D --entrypoint $OUT/$l/tb $IMG +verilator+seed+11 > $OUT/run_$l.log 2>&1
  grep BREG_LOCKSTEP $OUT/run_$l.log | tail -1
}
a=$(run base); echo "base: $a"
m1=$(run noddx -DCHNOREG_MUT_NODDX); echo "mut-noddx: $m1"
m2=$(run dqreg -DRCKRF_MUT_DQREG); echo "mut-dqreg: $m2"
m3=$(run vldk -GMUT=2); echo "mut-localvld-K: $m3"
m4=$(run wlockpos -DWLOCK_MUT_POS); echo "mut-wlock-pos: $m4"
v=PASS
case "$a" in "BREG_LOCKSTEP PASS"*) ;; *) v=FAIL;; esac
for m in "$m1" "$m2" "$m3" "$m4"; do case "$m" in "BREG_LOCKSTEP FAIL"*) ;; *) v=FAIL;; esac; done
echo "BREG_GATE $v"
[ $v = PASS ]
