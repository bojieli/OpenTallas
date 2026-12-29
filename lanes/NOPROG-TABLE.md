# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 87, 'NO-DATA': 14, 'KEEP': 1, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 66.7 | last meaningful line 26.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 14.4 | drt_violations best 1198 last 1198 rows 16 | before-window best 1719, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 29.7 | drt_violations best 2349 last 4038 rows 20 | before-window best 3386, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 44.9 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 0.5 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 2.0 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5548 last 0.5548 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | ot-rb-619825-0-check | ot-rb-619825-0-check | check | 0.5 | last meaningful line 0.1 h ago (240422/240422 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-186897-10247 | 186897 | deck | 0.9 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-926288-15255 | 926288 | gds | 0.3 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 5.5 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | crazy_swirles | crazy_swirles | chk_in | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.9 | overflow best 0.1777 last 0.9935 rows 664 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (60821/60821 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | hardcore_bohr | hardcore_bohr | chk_new | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 174.2 |  | NO-DATA: no log found |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1418865-6527 | 1418865 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 14.9 | last meaningful line 5.2 h ago (958/958 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 0.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (11/11 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (11/11 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | vigorous_herschel | vigorous_herschel | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2970037 | kv3_pv_v1n | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (457/457 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 173.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1309359-23103 | 1309359 | short_new | 3.0 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1802795-3982 | 1802795 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1806062-145 | 1806062 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1806733-28299 | 1806733 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1830867-29553 | 1830867 | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-3273298-25088 | 3273298 | p_in | 0.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3306855-27265 | 3306855 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3545755-8113 | 3545755 | deck | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.6 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 3.0 | last meaningful line 0.2 h ago (897/897 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | - | 5.3 |  | NO-DATA: no log found |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 3.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3139992-5404 | 3139992 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco4_orig_TT | 3.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3297190-20855 | 3297190 | r1.cdrc | 0.3 | last meaningful line 0.3 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3611896-6359 | 3611896 | m1v1 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3632518-3024 | 3632518 | check | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3715643-7087 | 3715643 | rr | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 2.4 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 2.4 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 3.3 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | clever_kepler | clever_kepler | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | abstract_exact | 5.6 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | tt_setup_measure_grt | 9.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-1044507-2-final.drc | ot-rb-1044507-2-final.drc | final.drc | 0.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1104641-25972 | 1104641 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-1181854-21415 | 1181854 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1328174-27665 | 1328174 | rr | 0.4 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1445218-7648 | 1445218 | rr | 0.3 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1526456-10192 | 1526456 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1699091-13807 | 1699091 | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1699570-4478 | 1699570 | rr | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1746202-1568 | 1746202 | ir_in | 0.0 | last meaningful line -0.0 h ago (884/884 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1747086-23058 | 1747086 | core | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | s81slice-capkit-TT-1732438 | s81slice-capkit-TT | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | silly_jang | silly_jang | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.1 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 76.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3072480-0-check | ot-rb-3072480-0-check | check | 1.4 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | ot-rb-3663436-2-check_digest | ot-rb-3663436-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | patch | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 2.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 1.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3219972-22887 | 3219972 | short | 1.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 6.1 | last meaningful line 6.0 h ago (5/5 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | otc-3680063-13713 | 3680063 | short | 0.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | p_in | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 16.5 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | merged_gds_drc | 20.6 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 1.2 | last meaningful line 0.3 h ago (2544/2544 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 174.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1429266 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 2.8 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 25.1 | drt_violations best 457 last 1122 rows 35 | before-window best 496, window best 457 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc14 | dpkit-kv3_pv_v1n-2768213 | kv3_pv_v1n | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 3.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 3.6 | repair_TNS best 8.66881e+06 last 8.66881e+06 rows 1489 | before-window best 9.95477e+06, window best 8.66881e+06 | PROGRESS: repair_TNS improved 12.9 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 9.6 | last meaningful line 1.6 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 8.2 | last meaningful line 0.7 h ago (99/100 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 12.1 | drt_violations best 40 last 40 rows 9 | before-window best 95926, window best 40 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 13.6 | repair_TNS best 0 last 0 rows 181 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 13.5 | repair_TNS best 0 last 0 rows 150 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 17.1 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 16.5 | last meaningful line 3.8 h ago (694/694 lines) | PROGRESS: log still growing |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 9.8 | last meaningful line 9.8 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 9.8 | last meaningful line 9.8 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
