# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 01:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 92, 'NO-DATA': 15, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 67.7 | last meaningful line 27.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 15.4 | drt_violations best 1198 last 1198 rows 16 | before-window best 1589, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 30.7 | drt_violations best 2349 last 4038 rows 20 | before-window best 2821, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 45.9 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 3.0 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 3.6 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 1.4 | overflow best 0.5083 last 0.9924 rows 175 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | ot-rb-619825-0-check | ot-rb-619825-0-check | check | 1.5 | last meaningful line 0.0 h ago (240526/240526 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1687065-7230 | 1687065 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1837954-2720 | 1837954 | deck | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 3.6 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 3.6 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 175.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2530030-0-check | ot-rb-2530030-0-check | check | 0.0 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2405095-8209 | 2405095 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 1.8 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | pensive_lalande | pensive_lalande | chk_plant | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | reverent_feynman | reverent_feynman | chk_in | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (11/11 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (11/11 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 4.3 | last meaningful line 0.8 h ago (2358/3371 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 174.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3977790-0-check | ot-rb-3977790-0-check | check | 0.2 | last meaningful line 0.0 h ago (11667/11667 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1309359-23103 | 1309359 | short_new | 4.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1802795-3982 | 1802795 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1806062-145 | 1806062 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1806733-28299 | 1806733 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1830867-29553 | 1830867 | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | p_new | 1.5 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3306855-27265 | 3306855 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 4.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.4967 last 0.4967 rows 31 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3834492 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (110/110 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | exciting_nightingale | exciting_nightingale | ir_in | 0.7 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 4.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-249746-26093 | 249746 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 4.3 | last meaningful line 0.1 h ago (310/310 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-3611896-6359 | 3611896 | m1v1 | 1.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 3.4 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 3.4 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-672137-2914 | 672137 | rr | 0.1 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-684798-3382 | 684798 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-698560-14606 | 698560 | rr | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-713426-28996 | 713426 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-807277-3140 | 807277 | chk_in | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_822460_ff_90116 | so_822460_ff_90116 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_822460_tt_90116 | so_822460_tt_90116 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | stupefied_tharp | stupefied_tharp | chk_in | 1.9 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 10.4 | last meaningful line 0.0 h ago (2221/2221 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | festive_benz | festive_benz | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | ot-rb-1835000-3-check | ot-rb-1835000-3-check | check | 0.2 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-2602574-0-check | ot-rb-2602574-0-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1777769-10276 | 1777769 | deck | 1.0 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2326489-17892 | 2326489 | m8w | 0.4 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2387674-16560 | 2387674 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-2538132-4673 | 2538132 | rr | 0.2 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2649238-23053 | 2649238 | rr | 0.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | reverent_keldysh | reverent_keldysh | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | so_2295532_ff_24924 | so_2295532_ff_24924 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2458954_ff_67552 | so_2458954_ff_67552 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2571015_tt_32925 | so_2571015_tt_32925 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.7843 last 0.7843 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 0.9 | last meaningful line 0.3 h ago (2503/2504 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 77.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-836560-0-check | ot-rb-836560-0-check | check | 0.1 | last meaningful line 0.0 h ago (9033/9033 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | p_new | 1.0 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-202155-27196 | 202155 | obs | 0.9 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 2.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | p_new | 1.2 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-493001-8836 | 493001 | short | 0.6 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-667497-10548 | 667497 | short | 0.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 17.5 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 17.5 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | merged_gds_drc | 21.6 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 2.2 | last meaningful line 0.7 h ago (2547/2548 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 175.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2012638-9864 | 2012638 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2012910-22630 | 2012910 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2013413-15728 | 2013413 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2013703-12647 | 2013703 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2014208-32117 | 2014208 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2025491-18294 | 2025491 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 6.5 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 26.1 | drt_violations best 457 last 1002 rows 36 | before-window best 492, window best 457 | PROGRESS: drt_violations improved 7.1 % in window |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 15.9 | last meaningful line 6.2 h ago (958/958 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 4.6 | repair_TNS best 8.03848e+06 last 8.03848e+06 rows 1940 | before-window best 9.37013e+06, window best 8.03848e+06 | PROGRESS: repair_TNS improved 14.2 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 10.6 | last meaningful line 2.6 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 9.2 | last meaningful line 0.7 h ago (103/104 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 13.1 | drt_violations best 36 last 36 rows 10 | before-window best 95926, window best 36 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 14.6 | repair_TNS best 0 last 0 rows 473 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 14.5 | repair_TNS best 0 last 0 rows 432 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 18.1 | drt_violations best 31317 last 31317 rows 2 | before-window best 462674, window best 31317 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 7.1 | last meaningful line 7.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 10.8 | last meaningful line 10.8 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.76 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 10.8 | last meaningful line 10.8 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.76 h < 12 h: silence is not a stall while the CPU  |  |
