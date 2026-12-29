# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'DRT-BOX-STALL': 1, 'YOUNG': 16, 'NO-DATA': 6, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 80.2 | last meaningful line 28.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 28.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 27.9 | drt_violations best 851 last 928 rows 29 | before-window best 867, window best 851 | NO-PROGRESS: drt_violations best 851 vs 867 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 58.4 | drt_violations best 3912 last 5764 rows 22 | before-window best 3912, window best 5764 | R5 iteration 20 report: 3324 of | DRT-BOX-STALL: iteration 20 report: 3324 of 6443 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 12.9 | last meaningful line 12.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (DECK-CENSUS decides; ne |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 12.9 | last meaningful line 12.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (DECK-CENSUS decides; ne |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | chk_in | 9.9 | last meaningful line 0.1 h ago (257/257 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | pg_new | 1.7 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 187.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 187.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3270406-26073 | 3270406 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | sta_new | 14.0 | last meaningful line 5.3 h ago (102/102 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | beautiful_mirzakhani | beautiful_mirzakhani | m8w | 7.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | priceless_kare | priceless_kare | m8w | 4.1 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | reverent_banach | reverent_banach | chk_new | 6.7 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | m8w | 11.0 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1782612-16465 | 1782612 | deck | 0.5 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | abstract_exact | 30.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 89.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | short_new | 13.5 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 187.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1147951-6266 | 1147951 | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | otc-1435201-31575 | 1435201 | m8w | 3.8 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-1648387-21676 | 1648387 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-2219086-26445 | 2219086 | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | otc-2297257-25321 | 2297257 | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 17.1 | repair_TNS best 1.17444e+06 last 1.17444e+06 rows 11307 | before-window best 1.95255e+06, window best 1.17444e+06 | PROGRESS: repair_TNS improved 39.9 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 11.9 | drt_violations best 492474 last 492474 rows 1 | before-window best 492474, window best 492474 | PROGRESS: drt_violations: active iteration at 269220 < best completed total 492474 (in-ite |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 21.7 | last meaningful line 1.5 h ago (135/136 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 14.7 | drt_violations best 38151 last 38151 rows 2 | before-window best 260378, window best 38151 | PROGRESS: drt_violations improved 85.3 % in window |  |
| intel3 | otc-2696382-3699 | 2696382 | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2704837-15350 | 2704837 | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
