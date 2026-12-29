# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'YOUNG': 94, 'NO-DATA': 11, 'KEEP': 1, 'PROGRESS': 10}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 65.2 | last meaningful line 26.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 12.9 | drt_violations best 1342 last 1342 rows 15 | before-window best 2682, window best 1342 | R5 iteration 10 report: 1820 of | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 28.2 | drt_violations best 2349 last 5214 rows 19 | before-window best 4512, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 43.4 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-2740141 | acl | s2close.queue | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3442968 | dsdv_slice_c3x_C__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1429266 | dsdv_slice_lepe_nh_mus_C__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.8878 last 0.8878 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.0 | last meaningful line 0.7 h ago (1596/2609 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1766044-21962 | 1766044 | deck | 1.1 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2144091-12937 | 2144091 | deck | 0.9 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3178539-31327 | 3178539 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3400553-328 | 3400553 | base.cdrc | 0.0 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 2.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 1.1 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.6761 last 0.6933 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 0.6 | last meaningful line 0.3 h ago (106/106 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | festive_bhaskara | festive_bhaskara | m8w | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 172.7 |  | NO-DATA: no log found |  |
| epyc13 | lucid_haibt | lucid_haibt | sta_in | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | ot-rb-2765464-2-check_digest | ot-rb-2765464-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-3597354-1-check_digest | ot-rb-3597354-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2873481-4253 | 2873481 | qcsa_slw_st_a_v2__clf4365a62.chain | 0.8 | last meaningful line 0.8 h ago (14/14 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 13.7 | last meaningful line 5.5 h ago (976/976 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 13.4 | last meaningful line 3.7 h ago (958/958 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-3557543-14142 | 3557543 | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3654970-8247 | 3654970 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3760070-22200 | 3760070 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | vigorous_herschel | vigorous_herschel | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 2.1 | repair_TNS best 9.69213e+06 last 9.69213e+06 rows 764 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.1 | overflow best 0.1945 last 0.1945 rows 338 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3102838 | kv3_pv_v1n | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (458/458 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 1.5 | last meaningful line 0.2 h ago (885/885 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | chk_plant | 3.8 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | keen_taussig | keen_taussig | m8w | 3.4 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3528525-0-check | ot-rb-3528525-0-check | check | 1.5 | last meaningful line 0.2 h ago (118928/118928 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-1007103-8598 | 1007103 | lec | 0.4 | LEC last write 0.4 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| epyc7 | otc-1094840-23644 | 1094840 | rr | 0.3 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1347223-22878 | 1347223 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1516197-3411 | 1516197 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2217394-6668 | 2217394 | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2552807-25853 | 2552807 | planted | 2.1 | last meaningful line 0.0 h ago (797/797 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3021324-5953 | 3021324 | merged_13 | 1.8 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3139992-5404 | 3139992 | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 1.8 | last meaningful line 0.4 h ago (248/248 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-3480848-28215 | 3480848 | macros_only_8 | 1.5 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 0.9 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 0.9 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-488032-1380 | 488032 | rr | 0.8 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-989597-16379 | 989597 | rr | 0.4 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 3.9 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | clever_kepler | clever_kepler | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 4.1 | drt_violations best 6690 last 6690 rows 3 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 10.6 | drt_violations best 56 last 56 rows 8 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 7.9 | last meaningful line 0.0 h ago (2175/2175 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 4.1 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | ot-rb-3776692-2-check_digest | ot-rb-3776692-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3868704-1-check | ot-rb-3868704-1-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-4141284-0-check | ot-rb-4141284-0-check | check | 0.0 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3276013-16979 | 3276013 | short | 0.8 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3306489-15754 | 3306489 | short | 0.8 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3431750-31158 | 3431750 | deck | 0.7 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 3.6 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-4043368-8817 | 4043368 | chk_in | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4132950-18977 | 4132950 | rr | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-4142285-951 | 4142285 | rr | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-4146074-25346 | 4146074 | rr | 0.0 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3049515_short_17485dc620 | so_3049515_short_17485dc620 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-2107382 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (2354/2354 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 74.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1034549-24828 | 1034549 | short | 2.2 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-2305466-29456 | 2305466 | deck | 0.8 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 0.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2704307-23873 | 2704307 | deck | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3003050-10070 | 3003050 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 4.6 | last meaningful line 4.5 h ago (5/5 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-82009-10069 | 82009 | short | 3.4 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 15.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 15.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | abstract_exact_cuts | 19.1 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 172.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-288147-1-seed.drc | ot-rb-288147-1-seed.drc | seed.drc | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | svchi-t6spread-2545628 | svchi-t6spread | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 23.6 | drt_violations best 457 last 1463 rows 34 | before-window best 510, window best 457 | PROGRESS: drt_violations improved 10.4 % in window |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 7.0 | last meaningful line 1.7 h ago (1729/2748 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 8.1 | last meaningful line 0.2 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 6.7 | last meaningful line 0.5 h ago (95/96 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 12.1 | repair_Violations best 0 last 0 rows 41 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 12.0 | repair_Violations best 0 last 0 rows 50 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 15.6 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 125479 < best completed total 462674 (in-ite |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 8.3 | last meaningful line 8.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 8.3 | last meaningful line 8.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
