# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 21, 'NO-DATA': 5, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 79.2 | last meaningful line 28.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 28.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 57.4 | drt_violations best 3912 last 5764 rows 22 | before-window best 3912, window best 5764 | NO-PROGRESS: drt_violations best 5764 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-304094 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.0 | grt rounds 11 overflow 5:259204 -> 6:238106 -> 7:231171 -> 8:237984 -> 9:228377 -> 10:225422 | GRT-LABEL: DESIGN-FAIL: overflow 225422 at round 10 > 1000 |  |
| epyc13 | acl-3551328 | acl | s2close.queue | 2.5 | last meaningful line 2.5 h ago (13/13 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | ir_new | 8.9 | last meaningful line 1.2 h ago (897/897 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | ir_in | 0.7 | last meaningful line 0.1 h ago (885/885 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 186.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 186.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3270406-26073 | 3270406 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | sta_new | 13.0 | last meaningful line 4.3 h ago (102/102 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | beautiful_mirzakhani | beautiful_mirzakhani | m8w | 6.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | priceless_kare | priceless_kare | chk_new | 3.1 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | reverent_banach | reverent_banach | chk_in | 5.7 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | m8w | 10.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-539658-30348 | 539658 | deck | 0.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | abstract_exact | 12.4 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | abstract_exact_cuts | 29.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 88.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | short_new | 12.5 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084-ins | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084-ins | s2close.queue | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 186.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1147951-6266 | 1147951 | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-1435201-31575 | 1435201 | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-1648387-21676 | 1648387 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-2219086-26445 | 2219086 | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2297257-25321 | 2297257 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | otc-2696382-3699 | 2696382 | m8w | 6.2 | last meaningful line 6.0 h ago (9/9 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel3 | otc-2704837-15350 | 2704837 | m8w | 6.2 | last meaningful line 6.0 h ago (9/9 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 16.1 | repair_TNS best 1.55159e+06 last 1.55159e+06 rows 10017 | before-window best 2.39892e+06, window best 1.55159e+06 | PROGRESS: repair_TNS improved 35.3 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 10.9 | drt_violations best 492474 last 492474 rows 1 | before-window best 492474, window best 492474 | PROGRESS: drt_violations: active iteration at 338403 < best completed total 492474 (in-ite |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 20.7 | last meaningful line 1.5 h ago (133/134 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 26.9 | drt_violations best 851 last 991 rows 28 | before-window best 874, window best 851 | PROGRESS: drt_violations improved 2.6 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 13.7 | drt_violations best 260378 last 260378 rows 1 | before-window best 260378, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 11.9 | last meaningful line 11.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 11.9 | last meaningful line 11.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
