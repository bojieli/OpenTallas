#!/bin/bash
# KV-HGRR2: every proof suite on the merged text.  usage: run_all.sh OUTDIR     (from a checkout; yosys 0.68, verilator 5.050)
set -u
R=$(cd "$(dirname "$0")/../../../.." && pwd); H=$R/physical/die_plan/qwen_kvsys/hgrr2_1203; O=$(realpath -m ${1:?outdir}); mkdir -p $O; cd $R
export PYTHONDONTWRITEBYTECODE=1
step() { local n=$1; shift; ( "$@" > $O/$n.log 2>&1; echo $? > $O/$n.rc ) & }
python3 -B $H/build_leaves.py --check > $O/build_check.log 2>&1; echo $? > $O/build_check.rc
step lint    bash $H/merged/lint.sh $O/lint
step A1      python3 -B $H/A1/proof.py $O/A1 -j 5
step A2      python3 -B $H/A2/proof.py $O/A2
step A3      python3 -B $H/A3/run_proof.py $O/A3
step prehit  python3 -B $R/physical/die_plan/qwen_kvsys/hgrr_1203/eq/prehit.py $O/prehit
step G       python3 -B $H/G/g_proof.py $O/G
step merged  python3 -B $H/merged/run_merged.py $O/merged -j 6
wait
fail=0; for n in build_check lint A1 A2 A3 prehit G merged; do rc=$(cat $O/$n.rc); echo "== $n rc=$rc"; tail -n 45 $O/$n.log; [ $rc = 0 ] || fail=1; done
[ $fail = 0 ] && echo "HGRR2 ALL PROOFS PASS" || echo "HGRR2 ALL PROOFS FAIL"; exit $fail
