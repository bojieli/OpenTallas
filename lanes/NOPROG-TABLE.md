# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 79, 'NO-DATA': 11, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 68.7 | last meaningful line 27.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 16.4 | drt_violations best 1124 last 1124 rows 18 | before-window best 1585, window best 1124 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 31.7 | drt_violations best 2349 last 3808 rows 21 | before-window best 2349, window best 3808 | NO-PROGRESS: drt_violations best 3808 vs 2349 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-REBUILD-A decides; n |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 46.9 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 4.0 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 4.6 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 4.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 2.4 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | otc-1687065-7230 | 1687065 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3424378-12720 | 3424378 | deck | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 4.6 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | elegant_franklin | elegant_franklin | pg_in | 0.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 176.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3564177-0-check | ot-rb-3564177-0-check | check | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3672391-6912 | 3672391 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (11/11 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (11/11 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | vigorous_elion | vigorous_elion | chk_in | 0.9 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (3411/3470 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 175.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1309359-23103 | 1309359 | short_in | 5.0 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-1806062-145 | 1806062 | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-1806733-28299 | 1806733 | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | chk_plant | 2.5 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3306855-27265 | 3306855 | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-4065676-21476 | 4065676 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-634025-15650 | 634025 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-70524-13666 | 70524 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-1531324-1856670 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | dump | 0.2 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (1335/1335 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.0 | last meaningful line 0.3 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3834492 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (51436/51436 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | pg_new | 5.0 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | exciting_nightingale | exciting_nightingale | pg_new | 1.7 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 5.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-1820382-32403 | 1820382 | rr | 0.3 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2075783-4303 | 2075783 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 4.4 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 4.4 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | chk_in | 2.9 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3252652 | coll_core | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (369/443 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | festive_benz | festive_benz | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | ot-rb-3664779-0-check | ot-rb-3664779-0-check | check | 0.1 | last meaningful line 0.0 h ago (11178/11178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2979567-13467 | 2979567 | run | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3461991-11935 | 3461991 | rr | 0.3 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3567600-4899 | 3567600 | gds | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3723957-29005 | 3723957 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | reverent_keldysh | reverent_keldysh | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 3.6 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 3.1 | overflow best 0.4605 last 0.6485 rows 216 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 1.9 | last meaningful line 0.5 h ago (2509/2510 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 78.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1468825-0-check | ot-rb-1468825-0-check | check | 0.4 | last meaningful line 0.0 h ago (118740/118740 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1238045-181 | 1238045 | deck | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | chk_new | 2.0 | last meaningful line 0.2 h ago (166/166 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1646086-11380 | 1646086 | plant | 0.2 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | chk_in | 2.2 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-493001-8836 | 493001 | short | 1.5 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-667497-10548 | 667497 | short | 1.3 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 18.5 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 18.5 |  | NO-DATA: empty log |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 3.2 | last meaningful line 1.0 h ago (2549/2550 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 176.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2012638-9864 | 2012638 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2012910-22630 | 2012910 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2013413-15728 | 2013413 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2013703-12647 | 2013703 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2014208-32117 | 2014208 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2025491-18294 | 2025491 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_3058957_ff_15179 | so_3058957_ff_15179 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel3 | so_3058957_tt_15179 | so_3058957_tt_15179 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 27.1 | drt_violations best 457 last 1002 rows 36 | before-window best 492, window best 457 | PROGRESS: drt_violations improved 7.1 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 5.6 | repair_TNS best 7.3847e+06 last 7.3847e+06 rows 2456 | before-window best 8.66744e+06, window best 7.3847e+06 | PROGRESS: repair_TNS improved 14.8 % in window |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 10.2 | last meaningful line 0.5 h ago (107/108 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 14.1 | drt_violations best 0 last 0 rows 33 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 15.6 | repair_TNS best 0 last 0 rows 762 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 15.4 | repair_TNS best 0 last 0 rows 710 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 19.1 | drt_violations best 10048 last 10048 rows 3 | before-window best 462674, window best 10048 | PROGRESS: drt_violations improved 97.8 % in window |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 8.1 | last meaningful line 8.0 h ago (5/5 lines) | PROGRESS: computing (1.02 cores), quiet 8.01 h < 12 h: silence is not a stall while the CP |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 11.8 | last meaningful line 11.8 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 11.8 | last meaningful line 11.8 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
