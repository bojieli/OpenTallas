# CENSUS-NEVER (lane CENSUS-NEVER, 2026-12-04) - 30 S81 UNCENSUSED never-built / never-routed types
Source: lanes/CLASS-OWNERS.tsv (17:45 PST) filtered S81 class UNCENSUSED/{NEVER-LAUNCHED 13, NOT-LAUNCHED 12, ROUTE-NOT-LAUNCHED 3, QUEUED 2}.

| reason | count | evidence | action |
|---|---|---|---|
| Variant-volume family hold (col_h9_r0_p6 family, never launched; no run dir, no wave record) | 11 | col_h9_r0_p6__t1__pv082a7609,pv6398a5b7,pv7808008f,pv8241ebb8,pv87853a7e,pv8d617470,pv9da72aa7,pvb38a9d6c,pvbdbd69f2,pvde240d6d,pvea45abf3 (11 listed incl. pvea) ; waits rep col_h9_r2 pvdc7d4221 (one-build) | HOLD until rep signs. Rep: equivalence FAILED (u_t6/7/8 e13 shift +2 vs +3), KNOWN-DEFECT C-CALVIEW2-INTERNAL-HOLD, C-COL3-PG-OMISSION; not signed |
| Family hold + earlier cancel SUPERSEDED (old event 485bc8164f, die now 33aebeb712) / INFRA-DEAD epyc7 (gen_lint) | 12 | col_h9_r1 pv461b5256 (gen_lint, INFRA-DEAD), pvac06e607; col_h9_r2 pv09b9967e,pv22267ca0,pvc6132d1e,pvcd1d9f5f; col_h9_r0_p1 pvb49c16c8,pvf9acce4c; col_h9_r0_p2 pv11b73b67; col_h9_r0_p3 pv5b02e93b,pv625eef47; col_h10_r2 pv418d3dc0 | HOLD (variant of unsigned column rep). Wave row would relaunch on 33aebeb712 only after rep signs |
| Family hold, never launched h10 (NEVER-LAUNCHED) | 2 | col_h10_r0_p4 pvd8c0565f; col_h10_r1 pv74ebbc00 | HOLD |
| ROUTE-NOT-LAUNCHED: place-goal run, old plan | 3 | col_h10_r1 pv799da6f8 (c085ccb76d, not current), col_h9_r2 pv4754d912 (485bc8164f, not current), svc_hi_dsdv_svc_rs__t3 (floorplan, 485bc8164f, waits rep svc t4) | HOLD; t3 waits svc t4 rep (place TT wns -342 ps, independent render review owed). Cols need re-run on current plan after rep signs |
| QUEUED on current plan 33aebeb712, wave row ENQUEUED at geom, no live job | 2 | col_h9_r1 pvadb6c679 (cts/geom), pvafa6f454 (place) | HOLD: col_h9_r1 rep pv0bab1162 P1 clock probe FAILED arm C (hold TNS -1.16M); arm D H-tree needs owner die-clock contract change |

Totals: 29 col_* variants (all under S81-COL-ONEBUILD-PREP family hold) + 1 svc variant (REDESIGN-SVC hold).
Launch decision: 0 of 30 legitimately ready. All are variants of unsigned representatives; owner rule keeps variant-volume holds until a rep signs. No admission/bind blocker is the cause for any (bind rc 0 on ONEBUILD-v2 plan kit 0ccd3594511d). Nothing launched.
Next trigger: rep col_h9_r2 pvdc7d4221 signs (needs SEATFIX equivalence + defects C-CALVIEW2-INTERNAL-HOLD, C-COL3-PG-OMISSION closed) and col_h9_r1 clock arm D owner decision; svc t4 closes place setup.
