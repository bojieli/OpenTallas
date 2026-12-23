#!/bin/bash
# DIE-HEAD 12-22 (COORD): the post-kit STA_CA step of the die chain.  Runs next to global route and never gates it (stage 1 does not wait for timing);
# the chain's final summary line names its verdict.  Same verdict file as die_chain_ca.sh (sta_ca.verdict.json): PASS / FAIL / NOT_PROVEN.
# usage: chain_sta_ca.sh RUN PLAN [PROOF_DIR]   (PROOF_DIR default RUN/proof = the START/count-align proof of this kit's clock tree)
# env: CA_OUT (default RUN/ca_post)  CC (clock cell, default inv)  CA_PLAN_ARGS / CA_BIND_ARGS as die_chain_ca.sh.  Writes RUN/STA_CA.verdict.json (a copy).
# exit: 0 PASS, 3 NOT_PROVEN (also: no proof dir / no plan), else the STA_CA rc.  The caller decides what a non-zero exit stops; the chain does not stop on it.
RUN=$1; PLAN=$2; PROOF=${3:-$RUN/proof}; HERE=$(cd "$(dirname "$0")" && pwd); OUT=${CA_OUT:-$RUN/ca_post}
mkdir -p "$OUT"; rm -f "$OUT/sta_ca.verdict.json" "$RUN/STA_CA.verdict.json"
if [ ! -d "$PROOF" ] || [ ! -s "$PLAN" ]; then
  python3 -I - "$OUT" "$PLAN" "$PROOF" <<'PY'
import hashlib, json, os, sys
out, plan, proof = sys.argv[1:4]
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.isfile(p) else None
why = f"STA_CA did not run: no proof dir {proof}" if not os.path.isdir(proof) else f"STA_CA did not run: plan {plan} missing or empty"
json.dump(dict(schema="ot_sta_ca_verdict/1", verdict="NOT_PROVEN", reason=why, allow_not_proven=False, step_rc={},
               sha256=dict(plan=sha(plan), tree=None, tree_path=None, bind=None, count_align_plan=None)), open(out + "/sta_ca.verdict.json", "w"), indent=1)
PY
  echo "STA_CA_VERDICT NOT_PROVEN (no proof or plan)" >> "$OUT/CHAIN.log"; rc=3
else
  env -u CA_ALLOW_NOT_PROVEN bash "$HERE/die_chain_ca.sh" "$PROOF" "$PLAN" "$OUT" "${CC:-inv}" > "$OUT/ca.log" 2>&1; rc=$?
fi
cp -f "$OUT/sta_ca.verdict.json" "$RUN/STA_CA.verdict.json" 2>/dev/null
exit $rc
