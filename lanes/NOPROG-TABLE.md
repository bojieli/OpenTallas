# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 23:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 97, 'NO-DATA': 9, 'KEEP': 1, 'PROGRESS': 9}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 64.9 | last meaningful line 26.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 12.6 | drt_violations best 1342 last 1342 rows 15 | before-window best 3739, window best 1342 | R5 iteration 10 report: 1820 of | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 27.9 | drt_violations best 2349 last 5214 rows 19 | before-window best 4898, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 43.2 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-2740141 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-2773386 | dsdv_slice_c3x_C__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1429266 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 1.1 | overflow best 0.3511 last 0.4829 rows 168 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.7 | last meaningful line 0.5 h ago (1596/2605 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1766044-21962 | 1766044 | deck | 0.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2144091-12937 | 2144091 | deck | 0.6 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-2629527-28721 | 2629527 | rr | 0.3 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2955102-6317 | 2955102 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 12.5 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 2.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | svchi-t6spread-2545628 | svchi-t6spread | 3_5_place_dp | 0.4 | repair_Violations best 58 last 58 rows 15 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 3.8 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.9793 last 0.9793 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 6.8 | last meaningful line 1.5 h ago (1729/2746 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 172.4 |  | NO-DATA: no log found |  |
| epyc13 | nervous_einstein | nervous_einstein | chk_in | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | ot-rb-2765464-0-check | ot-rb-2765464-0-check | check | 0.6 | last meaningful line 0.0 h ago (6181/6181 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | ot-rb-3380324-0-check | ot-rb-3380324-0-check | check | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-3478543-0-check | ot-rb-3478543-0-check | check | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2873481-4253 | 2873481 | deck | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 13.5 | last meaningful line 5.3 h ago (976/976 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | otc-3198251-13267 | 3198251 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | beol_new | 13.2 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3507498-20831 | 3507498 | v1 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | vigorous_herschel | vigorous_herschel | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 4.1 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 1.9 | repair_TNS best 9.82664e+06 last 9.82664e+06 rows 663 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.9 | overflow best 0.1959 last 0.7872 rows 270 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3102838 | kv3_pv_v1n | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (440/440 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 1.3 | last meaningful line 0.2 h ago (884/884 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | chk_plant | 3.6 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | keen_taussig | keen_taussig | m8w | 3.2 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3528525-0-check | ot-rb-3528525-0-check | check | 1.3 | last meaningful line 0.2 h ago (118926/118926 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-1007103-8598 | 1007103 | lec | 0.1 | LEC last write 0.1 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc7 | otc-1094840-23644 | 1094840 | rr | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-206356-10525 | 206356 | check | 0.7 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-2217394-6668 | 2217394 | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-2552807-25853 | 2552807 | planted | 1.9 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3021324-5953 | 3021324 | macros_only_5 | 1.6 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3139992-5404 | 3139992 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 1.5 | last meaningful line 0.2 h ago (248/248 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3480848-28215 | 3480848 | macros_only_20 | 1.3 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-488032-1380 | 488032 | rr | 0.5 | last meaningful line 0.1 h ago (246/246 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-989597-16379 | 989597 | rr | 0.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 3.6 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | clever_kepler | clever_kepler | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 3.8 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 3.9 | drt_violations best 11096 last 11096 rows 2 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 10.3 | drt_violations best 723 last 723 rows 5 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (2159/2159 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 3.6 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 3.8 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 3.8 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | ot-rb-3776692-0-check | ot-rb-3776692-0-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3868704-0-check | ot-rb-3868704-0-check | check | 0.0 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3276013-16979 | 3276013 | short | 0.6 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3306489-15754 | 3306489 | short | 0.6 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3431750-31158 | 3431750 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3591827-26553 | 3591827 | sta_in | 0.3 | last meaningful line -0.0 h ago (913/913 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-3794459-26870 | 3794459 | rr | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3804104-25993 | 3804104 | rr | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3845011-15079 | 3845011 | rr | 0.1 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 3.8 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 3.8 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | so_3049515_short_17485dc620 | so_3049515_short_17485dc620 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 3.8 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 3.8 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-2107382 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (2334/2334 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 74.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1034549-24828 | 1034549 | short | 1.9 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2305466-29456 | 2305466 | deck | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2686481-26427 | 2686481 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-2704307-23873 | 2704307 | deck | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2768781-32277 | 2768781 | plan4 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 4.3 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 11.9 | last meaningful line 5.7 h ago (950/950 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-82009-10069 | 82009 | short | 3.2 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 14.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 14.7 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | abstract_exact_cuts | 18.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 172.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3980547-4-check_gaps | ot-rb-3980547-4-check_gaps | check_gaps | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 23.4 | drt_violations best 489 last 489 rows 32 | before-window best 510, window best 489 | PROGRESS: drt_violations improved 4.1 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 7.9 | last meaningful line 0.0 h ago (73/73 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 6.5 | last meaningful line 1.0 h ago (93/94 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 6.3 | last meaningful line 0.2 h ago (146/146 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 11.9 | repair_Violations best 0 last 0 rows 41 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 11.7 | repair_Violations best 0 last 0 rows 50 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 15.3 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 188681 < best completed total 462674 (in-ite |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 8.0 | last meaningful line 8.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 8.0 | last meaningful line 8.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
