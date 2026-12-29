# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 86, 'NO-DATA': 8, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 68.2 | last meaningful line 27.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 15.9 | drt_violations best 1198 last 1198 rows 16 | before-window best 1589, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 31.2 | drt_violations best 2349 last 3808 rows 21 | before-window best 2821, window best 2349 | R5 iteration 20 report: 3653 of | DRT-BOX-STALL: iteration 20 report: 3653 of 3808 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 46.4 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 3.5 | last meaningful line 3.5 h ago (4/4 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 4.1 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 3.9 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.5823 last 0.5823 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | otc-1687065-7230 | 1687065 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-1837954-2720 | 1837954 | deck | 1.0 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 4.1 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 175.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2666370-0-check | ot-rb-2666370-0-check | check | 0.4 | last meaningful line 0.0 h ago (6177/6177 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | ot-rb-3007246-0-check | ot-rb-3007246-0-check | check | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-3082540-0-check | ot-rb-3082540-0-check | check | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | reverent_feynman | reverent_feynman | m8w | 0.7 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (11/11 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (11/11 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | vigorous_elion | vigorous_elion | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 4.8 | last meaningful line 1.3 h ago (2358/3377 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 175.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3977790-0-check | ot-rb-3977790-0-check | check | 0.7 | last meaningful line 0.0 h ago (11806/11806 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1309359-23103 | 1309359 | short_new | 4.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-1806062-145 | 1806062 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-1806733-28299 | 1806733 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 3.8 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | chk_new | 2.0 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3306855-27265 | 3306855 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-4065676-21476 | 4065676 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-70524-13666 | 70524 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3834492 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (195/195 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 4.5 | last meaningful line 1.7 h ago (897/897 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | exciting_nightingale | exciting_nightingale | ir_in | 1.2 | last meaningful line 0.2 h ago (87/87 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 4.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-1041335-30636 | 1041335 | lb_997_997 | 0.4 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1307246-24675 | 1307246 | rr | 0.2 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1376084-15179 | 1376084 | rr | 0.1 | last meaningful line 0.0 h ago (9525/9525 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 4.8 | last meaningful line 0.2 h ago (314/314 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-3611896-6359 | 3611896 | merged | 1.6 | last meaningful line 0.0 h ago (1709/1709 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 3.9 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 3.9 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 3.6 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | chk_in | 2.4 | last meaningful line 0.1 h ago (257/257 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | hat_gate_after_FF | 10.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | festive_benz | festive_benz | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | ot-rb-2883504-2-final.drc | ot-rb-2883504-2-final.drc | final.drc | 0.1 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-2999719-1-seed.drc | ot-rb-2999719-1-seed.drc | seed.drc | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1777769-10276 | 1777769 | deck | 1.5 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2979567-13467 | 2979567 | run | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3057112-5410 | 3057112 | rr | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3068471-12467 | 3068471 | deck | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3110786-22623 | 3110786 | gds | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3179062-24523 | 3179062 | gds | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | reverent_keldysh | reverent_keldysh | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.6 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 1.4 | last meaningful line 0.3 h ago (2507/2508 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 77.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-836560-0-check | ot-rb-836560-0-check | check | 0.6 | last meaningful line 0.1 h ago (9166/9166 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1238045-181 | 1238045 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | p_new | 1.5 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 3.1 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | p_new | 1.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-493001-8836 | 493001 | short | 1.0 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-667497-10548 | 667497 | short | 0.8 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 18.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 18.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | merged_gds_drc | 22.1 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 2.7 | last meaningful line 0.5 h ago (2549/2550 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 175.7 |  | NO-DATA: no log found |  |
| intel3 | otc-2012638-9864 | 2012638 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2012910-22630 | 2012910 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2013413-15728 | 2013413 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2013703-12647 | 2013703 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2014208-32117 | 2014208 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2025491-18294 | 2025491 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 7.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 26.6 | drt_violations best 457 last 1002 rows 36 | before-window best 492, window best 457 | PROGRESS: drt_violations improved 7.1 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 5.1 | repair_TNS best 7.7388e+06 last 7.7388e+06 rows 2176 | before-window best 9.04798e+06, window best 7.7388e+06 | PROGRESS: repair_TNS improved 14.5 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 5.1 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 9.7 | last meaningful line 0.5 h ago (105/106 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 13.6 | drt_violations best 36 last 36 rows 10 | before-window best 95926, window best 36 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 15.1 | repair_TNS best 0 last 0 rows 620 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 15.0 | repair_TNS best 0 last 0 rows 571 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 18.6 | drt_violations best 31317 last 31317 rows 2 | before-window best 462674, window best 31317 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 7.6 | last meaningful line 7.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 11.3 | last meaningful line 11.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 11.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 11.3 | last meaningful line 11.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 11.26 h < 12 h: silence is not a stall while the CPU  |  |
