#!/bin/bash
# build + the four runs + verdicts, one job:  ot-run --mem 64 --threads 24 --dir OUTROOT -- bash all.sh OUT
#   from the sparse checkout: mkdir -p OUT; ot-run --mem 64 --threads 24 --dir OUTROOT -- bash $PWD/tools/qwen_cluster/cb16_phase/all.sh OUT
#   inputs: the bind (BIND), its _postbind_ source snapshot, and the kit RTL copies prep.py --kit names (prov.txt there)
#
# BENCH ONLY: not wired into any gate, check script or CI list.  LIMITS of the result:
#   * only the E0 column is carved: 6 of the 192 nodes the stage-depth model had flagged are simulated; the other 186 rest on
#     the corrected static model;
#   * the bound-only RTL lacks the kit stations; they are transplanted from kit RTL copies (prep.py --kit), not from built
#     layouts;
#   * zero-delay RTL (region clock phases from the plan; no gate or wire delay).
# OT_VL_JCAP=0 below: measured peak 1.1 GB per cc1plus on this build, far under the 30 GB the default job cap assumes.
set -e
O=$1; H=$(cd "$(dirname "$0")" && pwd)
export OT_VL_JCAP=0   # measured peak 1.1 GB per cc1plus on this build, far under the 30 GB assumed by the default cap
J=24 bash $H/run.sh $O build
bash $H/runs.sh $O
