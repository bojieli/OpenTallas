# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'DRT-BOX-STALL': 1, 'YOUNG': 46, 'NO-DATA': 6, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 71.4 | last meaningful line 27.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 19.1 | drt_violations best 900 last 900 rows 20 | before-window best 1342, window best 900 | R5 iteration 15 report: 1198 of 11 | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 34.4 | drt_violations best 2349 last 3588 rows 23 | before-window best 2349, window best 3588 | NO-PROGRESS: drt_violations best 3588 vs 2349 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-REBUILD-A decides; n |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 14.5 | last meaningful line 14.5 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 14.5 | last meaningful line 14.5 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (PVSO decides; never aut |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 49.7 | drt_violations best 3912 last 6443 rows 21 | before-window best 3912, window best 6443 | NO-PROGRESS: drt_violations best 6443 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc13 | elegant_franklin | elegant_franklin | chk_in | 3.2 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | pg_in | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 178.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c1x_C__t4-1282049 | s2eco-dp_dsdv_slice_c1x_C__t4 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 178.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1309359-23103 | 1309359 | sta_new | 7.8 | last meaningful line 2.3 h ago (151/151 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2327150-8156 | 2327150 | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2512354-22168 | 2512354 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2712304-6057 | 2712304 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3119175-2483 | 3119175 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | beol_new | 5.2 | last meaningful line 0.1 h ago (836/836 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3306855-27265 | 3306855 | m8w | 5.2 | last meaningful line 5.0 h ago (9/9 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 3.2 | last meaningful line 0.5 h ago (1799/1800 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_new | 7.8 | last meaningful line 1.0 h ago (897/897 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | exciting_nightingale | exciting_nightingale | m8w | 4.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 4.8 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 4.8 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 4.7 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | stupefied_sanderson | stupefied_sanderson | ir_in | 2.2 | last meaningful line 0.2 h ago (896/896 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | chk_plant | 5.6 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3252652 | coll_core | generate_abstract | 3.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | ot-rb-1770395-0-check | ot-rb-1770395-0-check | check | 0.5 | last meaningful line 0.0 h ago (11311/11311 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-724869-17150 | 724869 | chk_plant | 1.5 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 6.1 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | so_2123448_short_739b1cbb70 | so_2123448_short_739b1cbb70 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 6.1 | last meaningful line 6.0 h ago (9/9 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 4.7 | drt_violations best 277151 last 277151 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 6_report | 21.8 | last meaningful line 0.2 h ago (194/194 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 80.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-129900-11933 | 129900 | chk_new | 4.8 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-1974426-7425 | 1974426 | deck | 2.5 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-3036578-30684 | 3036578 | deck | 1.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3770384-4703 | 3770384 | deck | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3944046-23880 | 3944046 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | chk_new | 4.9 | last meaningful line 0.3 h ago (334/334 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-667497-10548 | 667497 | short | 4.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 21.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 5.9 | last meaningful line 0.8 h ago (2559/2560 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 178.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2012638-9864 | 2012638 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2012910-22630 | 2012910 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2013413-15728 | 2013413 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2013703-12647 | 2013703 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2014208-32117 | 2014208 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2025491-18294 | 2025491 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 29.9 | drt_violations best 457 last 981 rows 38 | before-window best 457, window best 981 | PROGRESS: drt_violations: falling inside the active iteration (981 -> 919) |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 7.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 8.4 | repair_TNS best 5.5005e+06 last 5.5005e+06 rows 4137 | before-window best 6.87881e+06, window best 5.5005e+06 | PROGRESS: repair_TNS improved 20.0 % in window |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 7.3 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 7.1 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.78 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 7.1 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.78 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 6.9 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 13.0 | last meaningful line 0.7 h ago (115/116 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 18.4 | repair_TNS best 20411.2 last 20411.2 rows 769 | before-window best 122726, window best 20411.2 | PROGRESS: repair_TNS improved 83.4 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 18.2 | repair_TNS best 18600.1 last 18600.1 rows 770 | before-window best 116917, window best 18600.1 | PROGRESS: repair_TNS improved 84.1 % in window |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 10.8 | last meaningful line 10.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.76 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 21.2 | last meaningful line 7.6 h ago (694/694 lines) | PROGRESS: computing (1 cores), quiet 7.62 h < 12 h: silence is not a stall while the CPU w |  |
