# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 10:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 25, 'NO-DATA': 8, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 75.9 | last meaningful line 28.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 28.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 19.0 | last meaningful line 19.0 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 19.0 | last meaningful line 19.0 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 54.2 | drt_violations best 3912 last 6443 rows 21 | before-window best 3912, window best 6443 | R5 iteration 20 report: 3324 of | DRT-BOX-STALL: iteration 20 report: 3324 of 6443 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-304094 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:9004 -> 10:6484 | GRT-LABEL: DESIGN-FAIL: overflow 6484 at round 10 > 1000 |  |
| epyc13 | elegant_franklin | elegant_franklin | sta_in | 7.7 | last meaningful line 0.0 h ago (918/918 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | pg_new | 5.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 183.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-1282049 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 182.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-2327150-8156 | 2327150 | m8w | 5.6 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-2512354-22168 | 2512354 | m8w | 5.4 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | otc-2732284-6484 | 2732284 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2990798-16176 | 2990798 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3120713-30134 | 3120713 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | sta_new | 9.7 | last meaningful line 1.0 h ago (102/102 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-820796-13686 | 820796 | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-912599-6903 | 912599 | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | beautiful_mirzakhani | beautiful_mirzakhani | ir_new | 3.5 | last meaningful line 0.2 h ago (896/896 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | m8w | 12.3 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | reverent_banach | reverent_banach | ir_in | 2.4 | last meaningful line 0.7 h ago (88/88 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | - | 6.7 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1884387-0-check | ot-rb-1884387-0-check | check | 0.6 | last meaningful line 0.0 h ago (11384/11384 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 6_report | 9.2 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | stage1 | 26.3 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 85.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | short_new | 9.3 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-2642250-25874 | 2642250 | obs | 1.4 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | short_new | 9.4 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 25.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 25.7 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 183.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1434365-26817 | 1434365 | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | otc-1591496-8200 | 1591496 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | otc-2233959-1018 | 2233959 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-2526991-19786 | 2526991 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-2696382-3699 | 2696382 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-2704837-15350 | 2704837 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 12.9 | repair_TNS best 3.0029e+06 last 3.0029e+06 rows 7227 | before-window best 4.07228e+06, window best 3.0029e+06 | PROGRESS: repair_TNS improved 26.3 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 7.7 | last meaningful line 1.0 h ago (1811/1812 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 17.5 | last meaningful line 1.0 h ago (127/128 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 23.6 | drt_violations best 867 last 867 rows 23 | before-window best 1124, window best 867 | PROGRESS: drt_violations improved 22.9 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 10.4 | drt_violations best 260378 last 260378 rows 1 | before-window best 260378, window best 260378 | PROGRESS: drt_violations: active iteration at 149207 < best completed total 260378 (in-ite |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 8.7 | last meaningful line 8.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
