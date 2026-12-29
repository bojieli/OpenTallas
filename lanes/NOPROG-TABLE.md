# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 09:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 24, 'NO-DATA': 10, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 74.9 | last meaningful line 27.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 37.9 | drt_violations best 2349 last 3519 rows 25 | before-window best 2349, window best 3519 | NO-PROGRESS: drt_violations best 3519 vs 2349 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-REBUILD-A decides; n |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 18.0 | last meaningful line 18.0 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 18.0 | last meaningful line 18.0 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 53.2 | drt_violations best 3912 last 6443 rows 21 | before-window best 3912, window best 6443 | R5 iteration 20 report: 3324 of | DRT-BOX-STALL: iteration 20 report: 3324 of 6443 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-304094 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:9004 -> 10:6484 | GRT-LABEL: DESIGN-FAIL: overflow 6484 at round 10 > 1000 |  |
| epyc13 | elegant_franklin | elegant_franklin | chk_plant | 6.7 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 182.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-1282049 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 181.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1403739-22148 | 1403739 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2327150-8156 | 2327150 | m8w | 4.6 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | otc-2512354-22168 | 2512354 | m8w | 4.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | otc-3119175-2483 | 3119175 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | sta_new | 8.7 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-763015-14195 | 763015 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-820796-13686 | 820796 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-912599-6903 | 912599 | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | beautiful_mirzakhani | beautiful_mirzakhani | pg_new | 2.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | m8w | 11.3 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | reverent_banach | reverent_banach | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | ir_new | 5.7 | last meaningful line 0.1 h ago (896/896 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-601995-24184 | 601995 | deck | 0.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | stage1 | 25.3 | last meaningful line 0.9 h ago (4/4 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 84.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | short_new | 8.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-2642250-25874 | 2642250 | obs | 0.4 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | short_in | 8.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-934485-14004 | 934485 | deck | 2.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | so_2017886_short_c9f2b1a008 | so_2017886_short_c9f2b1a008 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 24.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 24.7 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 182.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1434365-26817 | 1434365 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | otc-1591496-8200 | 1591496 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-2233959-1018 | 2233959 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-2526991-19786 | 2526991 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-2696382-3699 | 2696382 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-2704837-15350 | 2704837 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 10.7 | last meaningful line 10.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.51 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 11.9 | repair_TNS best 3.52789e+06 last 3.52789e+06 rows 6466 | before-window best 4.63714e+06, window best 3.52789e+06 | PROGRESS: repair_TNS improved 23.9 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 6.7 | last meaningful line 0.5 h ago (1809/1810 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 16.5 | last meaningful line 0.7 h ago (125/126 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 22.6 | drt_violations best 867 last 867 rows 23 | before-window best 1124, window best 867 | PROGRESS: drt_violations improved 22.9 % in window |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 8.2 | drt_violations best 33914 last 33914 rows 3 | before-window best 277151, window best 33914 | PROGRESS: drt_violations improved 87.8 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 9.4 | drt_violations best 260378 last 260378 rows 1 | before-window best 260378, window best 260378 | PROGRESS: drt_violations: active iteration at 194836 < best completed total 260378 (in-ite |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
