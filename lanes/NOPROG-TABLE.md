# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 87, 'NO-DATA': 9, 'PROGRESS': 12}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 67.4 | last meaningful line 27.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 27.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 15.1 | drt_violations best 1198 last 1198 rows 16 | before-window best 1589, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 30.4 | drt_violations best 2349 last 4038 rows 20 | before-window best 2821, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 45.7 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.2 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 2.8 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 1.2 | overflow best 0.6049 last 0.9924 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | ot-rb-619825-0-check | ot-rb-619825-0-check | check | 1.3 | last meaningful line 0.1 h ago (240436/240436 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1687065-7230 | 1687065 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1837954-2720 | 1837954 | deck | 0.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | beautiful_hopper | beautiful_hopper | chk_plant | 0.3 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 6.2 | last meaningful line 6.0 h ago (9/9 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | interesting_chebyshev | interesting_chebyshev | m8w | 0.3 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 174.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2207766-0-check | ot-rb-2207766-0-check | check | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2313592-15742 | 2313592 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | short_in | 15.7 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 1.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (11/11 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (11/11 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_4_place_resized | 4.4 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6387 last 0.6387 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3834492 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.6 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 3.8 | last meaningful line 1.0 h ago (897/897 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | exciting_nightingale | exciting_nightingale | pg_in | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-209965-1-check_digest | ot-rb-209965-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-327053-1-check | ot-rb-327053-1-check | check | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-106842-22900 | 106842 | rr | 0.3 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-249746-26093 | 249746 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-285461-12052 | 285461 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 4.0 | last meaningful line 0.2 h ago (306/306 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | otc-3611896-6359 | 3611896 | m1v1 | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-406387-28802 | 406387 | rr | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-475736-9135 | 475736 | chk_plant | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | ir_new | 1.6 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 10.1 | last meaningful line 0.2 h ago (402/1424 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | festive_benz | festive_benz | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | ot-rb-1835000-2-check | ot-rb-1835000-2-check | check | 0.1 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-2140501-2-check_digest | ot-rb-2140501-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1777769-10276 | 1777769 | deck | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2121344-11344 | 2121344 | rr | 0.4 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2261757-25165 | 2261757 | rr | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2326489-17892 | 2326489 | chk_in | 0.2 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2387674-16560 | 2387674 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | reverent_keldysh | reverent_keldysh | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | so_2295532_ff_24924 | so_2295532_ff_24924 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_2295532_tt_24924 | so_2295532_tt_24924 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2458954_tt_67552 | so_2458954_tt_67552 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.9967 last 0.9967 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (2502/2502 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 76.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3072480-2-check_gaps | ot-rb-3072480-2-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | p_in | 0.8 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-202155-27196 | 202155 | obs | 0.7 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 2.8 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 2.4 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | p_new | 0.9 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-493001-8836 | 493001 | short | 0.3 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-667497-10548 | 667497 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 17.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | merged_gds_drc | 21.4 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 1.9 | last meaningful line 1.0 h ago (2545/2546 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 174.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2012638-9864 | 2012638 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2012910-22630 | 2012910 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2013305-28364 | 2013305 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2013354-16938 | 2013354 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2013413-15728 | 2013413 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2013703-12647 | 2013703 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2014208-32117 | 2014208 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2014503-1924 | 2014503 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2014651-17072 | 2014651 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2025491-18294 | 2025491 | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 25.9 | drt_violations best 457 last 1122 rows 35 | before-window best 496, window best 457 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 4.4 | repair_TNS best 8.18101e+06 last 8.18101e+06 rows 1837 | before-window best 9.49316e+06, window best 8.18101e+06 | PROGRESS: repair_TNS improved 13.8 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 10.4 | last meaningful line 2.4 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 9.0 | last meaningful line 1.0 h ago (101/102 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 12.8 | drt_violations best 40 last 40 rows 9 | before-window best 95926, window best 40 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 14.4 | repair_TNS best 0 last 0 rows 398 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 14.2 | repair_TNS best 0 last 0 rows 365 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 17.8 | drt_violations best 31317 last 31317 rows 2 | before-window best 462674, window best 31317 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 6.8 | last meaningful line 6.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 17.2 | last meaningful line 4.6 h ago (694/694 lines) | PROGRESS: log still growing |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 10.5 | last meaningful line 10.5 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.51 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 10.5 | last meaningful line 10.5 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.51 h < 12 h: silence is not a stall while the CPU  |  |
