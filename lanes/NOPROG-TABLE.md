# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 06:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 130, 'NO-DATA': 41, 'KEEP': 4, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 96.4 | last meaningful line 30.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 10.1 | drt_violations best 14521 last 14521 rows 8 | before-window best 180856, window best 14521 | R5 iteration 5 report: 1509 | DRT-BOX-STALL: iteration 5 report: 15098 of 15207 markers inside one 100 um box at x400 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-122347 | dsdv_slice_c1x_C__t10 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 5.8 | overflow best 0.1883 last 0.1998 rows 299 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 5.3 | overflow best 0.6114 last 0.9628 rows 54 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 6.4 | overflow best 0.1922 last 0.1958 rows 266 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-663940 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.3 | overflow best 0.6926 last 0.9892 rows 9 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3181396 | dsdv_slice_lepe_nh_mus_C__t1 | hold_gate | 3.2 | last meaningful line 0.1 h ago (24/24 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-4002534 | dsdv_slice_lepe_nh_mus_C__t1 | 2_1_floorplan | 0.2 | repair_Viol best 284 last 284 rows 241 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-4007363 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-624005 | ot_s81sl_leaf__t42 | 5_2_route | 4.8 | drt_violations best 22313 last 22313 rows 5 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 5_2_route | 8.3 | last meaningful line 0.3 h ago (378/379 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | flamboyant_elgamal | flamboyant_elgamal | run | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1454612-14851 | 1454612 | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-2998838-10666 | 2998838 | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc10 | otc-3511681-28475 | 3511681 | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-363972-3761 | 363972 | chk | 2.5 | last meaningful line 0.2 h ago (273/273 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | short_new | 7.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | short_new | 7.9 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3987428-20834 | 3987428 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4001307-16401 | 4001307 | dk | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-670927-25709 | 670927 | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-99479-238 | 99479 | gds | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | sleepy_yonath | sleepy_yonath | run | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | chk_new | 7.2 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | chk_new | 6.2 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 203.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1277859-0-check | ot-rb-1277859-0-check | check | 0.0 | last meaningful line 0.0 h ago (21281/21281 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-159511-31 | 159511 | rr | 1.3 | last meaningful line 0.0 h ago (11234/11234 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-159745-20332 | 159745 | rr | 1.3 | last meaningful line 0.0 h ago (11226/11226 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | short_in | 7.1 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2967237-3524 | 2967237 | chk_plant | 3.0 | last meaningful line 0.1 h ago (260/260 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 5.8 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | otc-4078012-21374 | 4078012 | deck | 1.6 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-964775-3631 | 964775 | deck | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-3635183 | kv3_hg_v3 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1399723 | kv3_pc_v1 | 1_synth | 0.1 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1501216 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-726527 | kv3_pv_v6 | 3_3_place_gp | 0.7 | overflow best 0.3135 last 0.4386 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v8e-515106 | kv3_pv_v8e | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (16578/16578 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 5_1_grt | 9.5 | last meaningful line 0.5 h ago (385/1396 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1260240 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.3 | overflow best 0.6405 last 0.6405 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | heuristic_jang | heuristic_jang | m8w | 2.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 203.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1466100-0-check | ot-rb-1466100-0-check | check | 0.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-1493967-1-seed.drc | ot-rb-1493967-1-seed.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1589208-0-check | ot-rb-1589208-0-check | check | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1109998-31927 | 1109998 | deck | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1262846-27841 | 1262846 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1283413-11204 | 1283413 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1294639-27501 | 1294639 | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-1312424-9392 | 1312424 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1352531-32605 | 1352531 | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-1392822-22611 | 1392822 | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-1463131-28032 | 1463131 | un | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1486939-25827 | 1486939 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1496483-13862 | 1496483 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-152809-4913 | 152809 | plant | 1.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-153124-8305 | 153124 | plant | 1.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-1538123-15312 | 1538123 | flat | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1588298-19365 | 1588298 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3624453-8533 | 3624453 | short_new | 10.1 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | beol_in | 10.1 | last meaningful line 0.0 h ago (1007/1007 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-502099-6835 | 502099 | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-718021-7404 | 718021 | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc14 | otc-918527-5600 | 918527 | job | 0.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-963607-26782 | 963607 | flat | 0.5 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1292985_short_1835e54c14 | so_1292985_short_1835e54c14 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | - | 7.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2077626 | dsdv_slice_c1x_C__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2079298 | dsdv_slice_c1x_C__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2078747 | dsdv_slice_c1x_C__t6 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | stage1 | 28.2 | last meaningful line 2.4 h ago (4/4 lines) | YOUNG: evidence 7.5 h < 7.5 h |  |
| epyc7 | funny_volhard | funny_volhard | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | intelligent_jang | intelligent_jang | chk_new | 6.8 | last meaningful line 0.1 h ago (239/239 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1682446-25659 | 1682446 | deck | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2148689-5454 | 2148689 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2222211-26259 | 2222211 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3767943-22613 | 3767943 | deck | 1.8 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | vibrant_lederberg | vibrant_lederberg | pg_in | 0.9 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | m8w | 13.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | angry_hopper | angry_hopper | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | compassionate_bose | compassionate_bose | chk_new | 7.0 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | cranky_davinci | cranky_davinci | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | distracted_spence | distracted_spence | ir_new | 6.8 | last meaningful line 0.8 h ago (896/896 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1496085 | ot_s81sl_leaf__t40 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-3067538 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.3 | last meaningful line 0.1 h ago (1530/1530 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1785088-29189 | drcfix-qcm9-1785088 | rr | 2.0 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-deck-1379502 | drcfix-qcm9-deck | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | chk_new | 7.0 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | chk_plant | 7.0 | last meaningful line 0.1 h ago (266/266 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_new | 7.0 | last meaningful line 0.3 h ago (896/896 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | m8w | 7.0 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | objective_shannon | objective_shannon | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | otc-1129351-14635 | 1129351 | deck | 2.6 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | otc-1276726-26424 | 1276726 | chk | 2.4 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-2293460-28862 | 2293460 | chk | 1.7 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-2346958-1837 | 2346958 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2456290-28814 | 2456290 | deck | 1.5 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3343506-17708 | 3343506 | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-3726327-25856 | 3726327 | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | otc-4183226-14797 | 4183226 | m8w | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-424695-11593 | 424695 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | suspicious_ride | suspicious_ride | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | wonderful_austin | wonderful_austin | chk_new | 6.9 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3420623 | kv3_pc | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (60465/60465 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 105.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-3006615-22410 | 3006615 | m8w | 4.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-3131572-28884 | 3131572 | deck | 0.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-32304-10154 | 32304 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-3389528-23953 | 3389528 | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-3419036-29308 | 3419036 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-3610416-8619 | 3610416 | m8w | 3.9 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-3838359-8019 | 3838359 | wdef | 3.6 | last meaningful line 3.5 h ago (4/4 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | otc-4034060-762 | 4034060 | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-571140-24390 | 571140 | deck | 2.9 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3310415 | s2eco-dp_svc_lo_dsdv_svc_rs__t5 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | acl-1840736 | acl | s2close.queue | 1.1 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-1394660 | kv3_hub_Wi | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (1489/1530 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-2480972 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | kvfix_ot6_deck2 | kvfix_ot6_deck2 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | kvfix_ot8_deck2 | kvfix_ot8_deck2 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | ot-rb-3085703-0-check | ot-rb-3085703-0-check | check | 0.4 | last meaningful line 0.0 h ago (21395/21395 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1598915-5258 | 1598915 | deck | 3.3 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | otc-197746-583 | 197746 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2435554-24511 | 2435554 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2445407-32397 | 2445407 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2523833-17201 | 2523833 | d6205785a12c | 0.8 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3775107-3684 | 3775107 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-857562-27495 | 857562 | deck | 1.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-863198-6597 | 863198 | deck | 1.7 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-2921496 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 4.2 | overflow best 0.3364 last 0.5402 rows 184 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-3053447 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 4.1 | last meaningful line 0.8 h ago (90/90 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-1269195 | dsdv_slice_c1x_C__t7 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-2993270 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.2 | last meaningful line 0.0 h ago (989/989 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-1209727 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 1.9 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 6.2 | last meaningful line 1.0 h ago (408/1421 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-3384277 | kv3_hg_v1p2 | 5_1_grt | 3.8 | last meaningful line 2.2 h ago (510/1527 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_5_place_dp | 6.4 | last meaningful line 0.8 h ago (167/167 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-134048 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 2.9 | last meaningful line 1.8 h ago (1460/1461 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | kvfix_w6 | kvfix_w6 | chk | 1.8 | last meaningful line 0.1 h ago (239/239 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 203.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2578257-0-check | ot-rb-2578257-0-check | check | 0.6 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-3233284-0-check | ot-rb-3233284-0-check | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-12728-31319 | 12728 | deck | 3.0 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | otc-1468756-19423 | 1468756 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-1773485-22168 | 1773485 | plant | 1.4 |  | NO-DATA: empty log |  |
| intel3 | otc-1774093-29662 | 1774093 | plant | 1.4 |  | NO-DATA: empty log |  |
| intel3 | otc-1780671-14492 | 1780671 | plant | 1.4 |  | NO-DATA: empty log |  |
| intel3 | otc-1781113-13140 | 1781113 | plant | 1.4 |  | NO-DATA: empty log |  |
| intel3 | otc-1956015-22504 | 1956015 | plant | 1.2 |  | NO-DATA: empty log |  |
| intel3 | otc-1960961-13096 | 1960961 | plant | 1.2 |  | NO-DATA: empty log |  |
| intel3 | otc-1961573-1347 | 1961573 | plant | 1.2 |  | NO-DATA: empty log |  |
| intel3 | otc-1962633-20387 | 1962633 | plant | 1.2 |  | NO-DATA: empty log |  |
| intel3 | otc-2473064-19199 | 2473064 | deck | 4.7 | last meaningful line 1.8 h ago (75/75 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | otc-2492250-12751 | 2492250 | plant | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-2492654-9926 | 2492654 | plant | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-2492954-6522 | 2492954 | plant | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-2763614-24494 | 2763614 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2909564-6861 | 2909564 | chk_new | 0.3 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2921821-29738 | 2921821 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2935999-1489 | 2935999 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2983344-3082 | 2983344 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3033414-20062 | 3033414 | chk_plant | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3109443-30324 | 3109443 | chk_plant | 0.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3149500-30713 | 3149500 | chk_plant | 0.1 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3192077-6606 | 3192077 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-364201-26660 | 364201 | deck | 2.7 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | so_3188778_pg_17470 | so_3188778_pg_17470 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3216744_short_1c607c60ff | so_3216744_short_1c607c60ff | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | s81col-c3-pv69c7e9a6-1029224-1 | s81col-c3-pv69c7e9a6-1029224 | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv74ebbc00-1219055-1 | s81col-c3-pv74ebbc00-1219055 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2072847-20518 | 2072847 | check | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2844918-13895 | 2844918 | lb_1995_1995 | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 7.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 7.3 | last meaningful line 0.7 h ago (1668/2679 lines) | PROGRESS: log still growing |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 12.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3432489 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 4.0 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-291863 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 9.2 | last meaningful line 0.2 h ago (16932/16932 lines) | PROGRESS: log still growing |  |
