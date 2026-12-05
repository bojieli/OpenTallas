#!/bin/bash
# PAIR-FDI 12-05: linked pair bench AS BOUND on the KV replan pair (KV-DIEPLAN gate_d2 = m1 = m2 seams) + compose3 QC.
#   run_bound_m2.sh OUT matched|old-kv|old-compute|wrong-period      FLEET only (ot-run); exit 0 = the case met its expectation
# new = results/rtl/kv_pair_m2_fdi_1205 (link phy 6, CAL_OFS -10: tools/diecomp/pair_link_latency.py on both binds);
# old = results/rtl/kv_pair_cobind_d2_1205 (same seams at the unbound link assumption phy 5, CAL_OFS -8).
# The bench applies the QC FDI station each way and the 5 + 3 (DECLARED package) + 5 epoch path (run_pair.py --bound-onet).
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
export BOUND_NEW=results/rtl/kv_pair_m2_fdi_1205 BOUND_OLD=results/rtl/kv_pair_cobind_d2_1205
export BOUND_EVENTS=$BOUND_NEW/kvin/bench_events.txt.gz BOUND_OLD_EVENTS=$BOUND_OLD/kvin/bench_events.txt.gz
export BOUND_OLD_VIA=$BOUND_OLD/kv_profile/kv_dcal_r0_c0.viamap.hex
exec bash "$H/run_bound_onet.sh" "$@"
