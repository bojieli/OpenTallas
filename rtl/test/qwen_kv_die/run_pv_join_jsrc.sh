#!/bin/bash
# KV-JSRC lock-step bench: JSRC 0/1/2 must PASS (strict and held inputs); the late-select mutant must FAIL.
set -e; W=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); T=${OUT:-$(mktemp -d)}; mkdir -p $T
SRC="$W/rtl/test/qwen_kv_die/tb_pv_join_jsrc.sv $W/rtl/hdc/nearhbm/ot_qwen_tp8_pv_join_jsrc.sv $W/rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_pair.sv $W/rtl/hdc/ot_hdc_fp32_add_lat.sv $W/rtl/hdc/ot_hdc_fastfp.sv $W/rtl/hdc/ot_hdc_prefix.sv"
rc=0
run(){ # name expect JSRC STRICT MUT_LATE (runs in parallel; checked below)
 ( iverilog -g2012 -s tb_pv_join_jsrc -Ptb_pv_join_jsrc.JSRC=$3 -Ptb_pv_join_jsrc.STRICT=$4 -Ptb_pv_join_jsrc.MUT_LATE=$5 -o $T/$1 $SRC && vvp -n $T/$1 > $T/$1.log ) &
 NAMES+=("$1:$2")
}
NAMES=()
run j0 PASS 0 0 0
run j1s PASS 1 1 0
run j1h PASS 1 0 0
run j2s PASS 2 1 0
run j2h PASS 2 0 0
run j1m FAIL 1 1 1
run j2m FAIL 2 1 1
wait
for n in "${NAMES[@]}"; do
 f=$T/${n%:*}.log; grep -E "PV_JOIN_JSRC (PASS|FAIL)" $f
 grep -q "PV_JOIN_JSRC ${n#*:}" $f || { echo "GATE UNEXPECTED ${n%:*} (want ${n#*:})"; rc=1; }
 # a mutant must be caught by the data compare, not only by a flag
 if [ ${n#*:} = FAIL ]; then grep -qE "PV_JOIN_JSRC FAIL .* y_errors=[1-9]" $f || { echo "GATE UNEXPECTED ${n%:*} no y mismatch"; rc=1; }; fi
done
[ $rc = 0 ] && echo "GATE PASS" || echo "GATE FAIL"
exit $rc
