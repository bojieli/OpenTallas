#!/bin/bash
# KV-DIEPLAN-E 12-05: run_bound_m2.sh on the pair record compiled on the gate m3 netlist inputs (new = results/rtl/kv_pair_apply_m3_1205).
#   run_bound_m3.sh OUT matched|old-kv|old-compute|wrong-period      FLEET only (ot-run); exit 0 = the case met its expectation
# new = results/rtl/kv_pair_apply_m3_1205 (link phy 6, CAL_OFS -10: tools/diecomp/pair_link_latency.py on both binds);
# old = results/rtl/kv_pair_cobind_d2_1205 (same seams at the unbound link assumption phy 5, CAL_OFS -8).
# The bench applies the QC FDI station each way and the 5 + 3 (DECLARED package) + 5 epoch path (run_pair.py --bound-onet).
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
export BOUND_NEW=results/rtl/kv_pair_apply_m3_1205 BOUND_OLD=results/rtl/kv_pair_cobind_d2_1205
export BOUND_EVENTS=$BOUND_NEW/kvin/bench_events.txt.gz BOUND_OLD_EVENTS=$BOUND_OLD/kvin/bench_events.txt.gz
export BOUND_OLD_VIA=$BOUND_OLD/kv_profile/kv_dcal_r0_c0.viamap.hex
# Run length of the matched case: the default 2 H + 7000 = 2941390 cuts this image inside a KV TX burst (23 KV frames in the
# last 32 edges), one frame is then received by the compute slot link but not yet at its consumer strobe and the checker
# reads 'compute RX frames not all checked' (kept in results/rtl/kv_pair_m2_fdi_1205/evidence/).  The cut
# is moved 96 edges later; nothing else changes.  BOUND_MATCHED_NCYC overrides.
export BOUND_MATCHED_NCYC=${BOUND_MATCHED_NCYC:-2941486}
exec bash "$H/run_bound_onet.sh" "$@"
