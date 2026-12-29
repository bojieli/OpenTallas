# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 05:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'DRT-BOX-STALL': 2, 'YOUNG': 48, 'NO-DATA': 7, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 70.9 | last meaningful line 27.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 18.6 | drt_violations best 967 last 967 rows 19 | before-window best 1342, window best 967 | R5 iteration 15 report: 1198 of 11 | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 33.9 | drt_violations best 2349 last 3588 rows 23 | before-window best 2349, window best 3588 | NO-PROGRESS: drt_violations best 3588 vs 2349 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-REBUILD-A decides; n |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 14.0 | last meaningful line 14.0 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 14.0 | last meaningful line 14.0 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 49.2 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | elegant_franklin | elegant_franklin | chk_in | 2.7 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | pg_in | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 178.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-1282049-ins | s2eco-dp_dsdv_slice_c1x_C__t4-1282049-ins | s2close.queue | 0.6 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 177.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1309359-23103 | 1309359 | sta_new | 7.3 | last meaningful line 1.8 h ago (151/151 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2327150-8156 | 2327150 | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2512354-22168 | 2512354 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2712304-6057 | 2712304 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | beol_new | 4.7 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3306855-27265 | 3306855 | m8w | 4.7 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 2.7 | last meaningful line 0.7 h ago (1797/1798 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_new | 7.3 | last meaningful line 0.5 h ago (897/897 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | exciting_nightingale | exciting_nightingale | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | ir_in | 1.7 | last meaningful line 0.7 h ago (885/885 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | chk_plant | 5.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 5.5 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 5.5 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3252652 | coll_core | 5_2_route | 2.7 | drt_violations best 265 last 265 rows 4 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | festive_benz | festive_benz | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 5.5 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | ot-rb-11709-1-check_digest | ot-rb-11709-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1313130-4581 | 1313130 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-419294-27397 | 419294 | deck | 1.4 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-724869-17150 | 724869 | chk_new | 1.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 5.6 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | so_1132849_short_5a5ab17baa | so_1132849_short_5a5ab17baa | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 5.6 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 4.2 | drt_violations best 277151 last 277151 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 6_report | 21.3 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 80.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | chk_new | 4.3 | last meaningful line 0.2 h ago (332/332 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-1974426-7425 | 1974426 | deck | 2.0 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-2008819-20300 | 2008819 | short | 2.0 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-2577427-23274 | 2577427 | deck | 1.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3036578-30684 | 3036578 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | chk_plant | 4.4 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-667497-10548 | 667497 | short | 3.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 20.7 |  | NO-DATA: empty log |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 5.4 | last meaningful line 1.0 h ago (2557/2558 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 178.4 |  | NO-DATA: no log found |  |
| intel3 | otc-2012638-9864 | 2012638 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2012910-22630 | 2012910 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2013413-15728 | 2013413 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2013703-12647 | 2013703 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2014208-32117 | 2014208 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-2025491-18294 | 2025491 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 29.4 | drt_violations best 457 last 981 rows 38 | before-window best 489, window best 457 | PROGRESS: drt_violations improved 6.5 % in window |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-1806733-28299 | 1806733 | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 6.5 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 7.9 | repair_TNS best 5.80105e+06 last 5.80105e+06 rows 3832 | before-window best 7.23935e+06, window best 5.80105e+06 | PROGRESS: repair_TNS improved 19.9 % in window |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 6.8 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 6.6 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 6.6 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 6.4 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 12.5 | last meaningful line 1.0 h ago (113/114 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 17.9 | repair_TNS best 37259.9 last 37259.9 rows 616 | before-window best 164084, window best 37259.9 | PROGRESS: repair_TNS improved 77.3 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 17.7 | repair_TNS best 34560.7 last 34560.7 rows 618 | before-window best 155833, window best 34560.7 | PROGRESS: repair_TNS improved 77.8 % in window |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 10.3 | last meaningful line 10.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 20.7 | last meaningful line 7.1 h ago (694/694 lines) | PROGRESS: computing (1 cores), quiet 7.13 h < 12 h: silence is not a stall while the CPU w |  |
