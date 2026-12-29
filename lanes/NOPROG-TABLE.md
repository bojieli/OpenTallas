# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 26, 'NO-DATA': 7, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 76.2 | last meaningful line 28.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 28.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 19.3 | last meaningful line 19.3 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 19.3 | last meaningful line 19.3 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 54.4 | drt_violations best 3912 last 6443 rows 21 | before-window best 3912, window best 6443 | R5 iteration 20 report: 3324 of | DRT-BOX-STALL: iteration 20 report: 3324 of 6443 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-304094 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:9004 -> 10:6484 | GRT-LABEL: DESIGN-FAIL: overflow 6484 at round 10 > 1000 |  |
| epyc13 | elegant_franklin | elegant_franklin | m8w | 7.9 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | ir_new | 5.9 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 183.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-1282049 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 183.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2327150-8156 | 2327150 | m8w | 5.8 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | otc-2732284-6484 | 2732284 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2990798-16176 | 2990798 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3120713-30134 | 3120713 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3270406-26073 | 3270406 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | sta_new | 10.0 | last meaningful line 1.3 h ago (102/102 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-820796-13686 | 820796 | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-912599-6903 | 912599 | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | beautiful_mirzakhani | beautiful_mirzakhani | ir_new | 3.8 | last meaningful line 0.3 h ago (897/897 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | priceless_kare | priceless_kare | pg_in | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | reverent_banach | reverent_banach | ir_in | 2.7 | last meaningful line 1.0 h ago (88/88 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | ir_new | 7.0 | last meaningful line 1.3 h ago (897/897 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2489114-30079 | 2489114 | plant | 0.2 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | generate_abstract | 9.4 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | stage1 | 26.6 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 85.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | short_new | 9.5 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-2642250-25874 | 2642250 | obs | 1.6 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | short_in | 9.7 | last meaningful line 0.3 h ago (92/92 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 26.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 26.0 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 183.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1147951-6266 | 1147951 | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1434365-26817 | 1434365 | m8w | 4.7 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | otc-2233959-1018 | 2233959 | m8w | 3.8 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-2526991-19786 | 2526991 | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | otc-2696382-3699 | 2696382 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-2704837-15350 | 2704837 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 13.1 | repair_TNS best 2.87664e+06 last 2.87664e+06 rows 7429 | before-window best 3.93632e+06, window best 2.87664e+06 | PROGRESS: repair_TNS improved 26.9 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 7.9 | last meaningful line 1.3 h ago (1811/1812 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 17.7 | last meaningful line 1.3 h ago (127/128 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 23.9 | drt_violations best 866 last 866 rows 24 | before-window best 967, window best 866 | PROGRESS: drt_violations improved 10.4 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 10.7 | drt_violations best 260378 last 260378 rows 1 | before-window best 260378, window best 260378 | PROGRESS: drt_violations: active iteration at 149207 < best completed total 260378 (in-ite |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 8.9 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 8.9 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 8.9 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.77 h < 12 h: silence is not a stall while the CPU w |  |
