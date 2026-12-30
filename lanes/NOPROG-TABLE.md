# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 124, 'NO-DATA': 45, 'KEEP': 4, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 96.7 | last meaningful line 31.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 31.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 10.3 | drt_violations best 14521 last 14521 rows 8 | before-window best 180856, window best 14521 | R5 iteration 5 report: 1509 | DRT-BOX-STALL: iteration 5 report: 15098 of 15207 markers inside one 100 um box at x400 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_4_place_resized | 6.0 | repair_Remaining best 244089 last 244089 rows 470 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 5.5 | overflow best 0.5443 last 0.9151 rows 180 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_4_place_resized | 6.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-663940 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.5 | overflow best 0.5935 last 0.9356 rows 144 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-4002534 | dsdv_slice_lepe_nh_mus_C__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (1092/1092 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-4007363 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-624005 | ot_s81sl_leaf__t42 | 5_2_route | 5.0 | drt_violations best 22313 last 22313 rows 5 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 5_2_route | 8.5 | drt_violations best 187565 last 187565 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-147256 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1454612-14851 | 1454612 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-2998838-10666 | 2998838 | plant | 1.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-3511681-28475 | 3511681 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | otc-363972-3761 | 363972 | chk | 2.7 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | short_new | 8.2 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | short_new | 8.2 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4001307-16401 | 4001307 | dk | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-585446-17693 | 585446 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-607978-23614 | 607978 | cd | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-670927-25709 | 670927 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | priceless_napier | priceless_napier | run | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | sleepy_wilbur | sleepy_wilbur | run | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | chk_new | 7.4 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | chk_new | 6.5 | last meaningful line 0.2 h ago (277/277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 204.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1277859-0-check | ot-rb-1277859-0-check | check | 0.3 | last meaningful line 0.0 h ago (21414/21414 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-159511-31 | 159511 | rr | 1.6 | last meaningful line 0.0 h ago (11578/11578 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-159745-20332 | 159745 | rr | 1.6 | last meaningful line 0.0 h ago (11400/11400 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | short_new | 7.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2967237-3524 | 2967237 | chk_plant | 3.2 | last meaningful line 0.1 h ago (264/264 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-4078012-21374 | 4078012 | deck | 1.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-964775-3631 | 964775 | deck | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-hd_ctl_e-1705090 | hd_ctl_e | abstract_exact_cuts | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-3635183 | kv3_hg_v3 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1652669 | kv3_pc_v1 | 2_1_floorplan | 0.2 | repair_Viol best 4375 last 4375 rows 882 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1752961 | kv3_pc_v1 | 2_1_floorplan | 0.1 | repair_Viol best 4373 last 4373 rows 451 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-1686609 | kv3_pc_v1 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-726527 | kv3_pv_v6 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.7501 last 0.7501 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v8e-515106 | kv3_pv_v8e | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (16792/16792 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 5_1_grt | 9.7 | last meaningful line 0.8 h ago (385/1400 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1260240 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.5 | overflow best 0.5172 last 0.5172 rows 12 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | frosty_varahamihira | frosty_varahamihira | gcov | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 203.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1892088-0-check | ot-rb-1892088-0-check | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1262846-27841 | 1262846 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1283413-11204 | 1283413 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1312424-9392 | 1312424 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1352531-32605 | 1352531 | plant | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1392822-22611 | 1392822 | plant | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-1486939-25827 | 1486939 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-152809-4913 | 152809 | plant | 1.5 |  | NO-DATA: empty log |  |
| epyc14 | otc-153124-8305 | 153124 | plant | 1.5 |  | NO-DATA: empty log |  |
| epyc14 | otc-1670566-8203 | 1670566 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1729988-12764 | 1729988 | plant | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-1811025-28703 | 1811025 | run | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1873985-8046 | 1873985 | chk | 0.0 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1884446-11436 | 1884446 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-1886513-19354 | 1886513 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1898987-7570 | 1898987 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-1902391-32322 | 1902391 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1903790-12160 | 1903790 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1904560-15604 | 1904560 | cd | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1909437-1708 | 1909437 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3624453-8533 | 3624453 | short_new | 10.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | beol_new | 10.3 | last meaningful line 0.0 h ago (1376/1376 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-502099-6835 | 502099 | plant | 1.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-718021-7404 | 718021 | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-918527-5600 | 918527 | job | 0.8 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_1619610_short_00c6f465f5 | so_1619610_short_00c6f465f5 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1890763_ff_59229 | so_1890763_ff_59229 | sta | 0.0 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1890763_tt_59229 | so_1890763_tt_59229 | sta | 0.0 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | pg_new | 7.2 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2077626 | dsdv_slice_c1x_C__t1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2079298 | dsdv_slice_c1x_C__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2078747 | dsdv_slice_c1x_C__t6 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2291952 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | funny_volhard | funny_volhard | ir_new | 1.2 | last meaningful line 0.1 h ago (885/885 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | chk_new | 7.0 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | objective_bardeen | objective_bardeen | pg_in | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2363004-0-check | ot-rb-2363004-0-check | check | 0.2 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3767943-22613 | 3767943 | deck | 2.1 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | vibrant_lederberg | vibrant_lederberg | ir_in | 1.1 | last meaningful line 0.0 h ago (884/884 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 13.4 |  | NO-DATA: no log found |  |
| epyc8 | angry_hopper | angry_hopper | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | boring_benz | boring_benz | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | compassionate_bose | compassionate_bose | chk_new | 7.3 | last meaningful line 0.2 h ago (273/273 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | ir_new | 7.0 | last meaningful line 1.0 h ago (897/897 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1496085 | ot_s81sl_leaf__t40 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (328/330 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-3067538 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.6 | overflow best 0.5612 last 0.5612 rows 2 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1785088-29189 | drcfix-qcm9-1785088 | rr | 2.3 | last meaningful line 0.0 h ago (470/470 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-deck-1379502 | drcfix-qcm9-deck | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | - | 7.3 |  | NO-DATA: no log found |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | chk_plant | 7.3 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_new | 7.3 | last meaningful line 0.5 h ago (896/896 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 7.2 |  | NO-DATA: no log found |  |
| epyc8 | objective_shannon | objective_shannon | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-1129351-14635 | 1129351 | deck | 2.8 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-1276726-26424 | 1276726 | chk | 2.7 | last meaningful line 0.1 h ago (261/261 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 5.9 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | otc-2293460-28862 | 2293460 | chk | 1.9 | last meaningful line 1.7 h ago (6/6 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2346958-1837 | 2346958 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-2456290-28814 | 2456290 | deck | 1.8 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-3343506-17708 | 3343506 | plant | 1.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3726327-25856 | 3726327 | plant | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-4183226-14797 | 4183226 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | suspicious_ride | suspicious_ride | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc8 | wonderful_austin | wonderful_austin | - | 7.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3420623 | kv3_pc | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9591 last 0.9591 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (64213/64214 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 106.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3006615-22410 | 3006615 | m8w | 4.6 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-3131572-28884 | 3131572 | deck | 0.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-32304-10154 | 32304 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-3389528-23953 | 3389528 | m8w | 4.3 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-3419036-29308 | 3419036 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-3610416-8619 | 3610416 | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-3809845-27450 | 3809845 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-3838359-8019 | 3838359 | wdef | 3.9 | last meaningful line 3.8 h ago (4/4 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-4034060-762 | 4034060 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-571140-24390 | 571140 | deck | 3.1 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3310415 | s2eco-dp_svc_lo_dsdv_svc_rs__t5 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | acl-1840736 | acl | s2close.queue | 1.4 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-1394660 | kv3_hub_Wi | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (1553/1559 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-2480972 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (114/114 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | kvfix_ot6_deck2 | kvfix_ot6_deck2 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | kvfix_ot8_deck2 | kvfix_ot8_deck2 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | ot-rb-3085703-0-check | ot-rb-3085703-0-check | check | 0.7 | last meaningful line 0.1 h ago (21399/21399 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1598915-5258 | 1598915 | deck | 3.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-197746-583 | 197746 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2435554-24511 | 2435554 | deck | 1.1 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-2445407-32397 | 2445407 | deck | 1.1 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-2523833-17201 | 2523833 | d6205785a12c | 1.0 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-4134417-1328 | 4134417 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-857562-27495 | 857562 | deck | 1.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-863198-6597 | 863198 | deck | 1.9 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-2921496 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 4.5 | overflow best 0.1832 last 0.2862 rows 251 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-3053447 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 4.4 | overflow best 0.5649 last 0.9892 rows 70 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-1269195 | dsdv_slice_c1x_C__t7 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-2993270 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.4 | overflow best 0.3201 last 0.9892 rows 204 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-1209727 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 2.1 | last meaningful line 0.2 h ago (91/91 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 6.5 | last meaningful line 1.3 h ago (408/1423 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p2-3384277 | kv3_hg_v1p2 | 5_1_grt | 4.0 | last meaningful line 2.5 h ago (510/1529 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-134048 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 3.1 | last meaningful line 1.5 h ago (1462/1463 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | kvfix_w6_deck2 | kvfix_w6_deck2 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 204.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2578257-0-check | ot-rb-2578257-0-check | check | 0.9 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | ot-rb-3233284-0-check | ot-rb-3233284-0-check | check | 0.3 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-12728-31319 | 12728 | deck | 3.3 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | otc-1773485-22168 | 1773485 | plant | 1.6 |  | NO-DATA: empty log |  |
| intel3 | otc-1774093-29662 | 1774093 | plant | 1.6 |  | NO-DATA: empty log |  |
| intel3 | otc-1780671-14492 | 1780671 | plant | 1.6 |  | NO-DATA: empty log |  |
| intel3 | otc-1781113-13140 | 1781113 | plant | 1.6 |  | NO-DATA: empty log |  |
| intel3 | otc-1956015-22504 | 1956015 | plant | 1.5 |  | NO-DATA: empty log |  |
| intel3 | otc-1960961-13096 | 1960961 | plant | 1.5 |  | NO-DATA: empty log |  |
| intel3 | otc-1961573-1347 | 1961573 | plant | 1.5 |  | NO-DATA: empty log |  |
| intel3 | otc-1962633-20387 | 1962633 | plant | 1.5 |  | NO-DATA: empty log |  |
| intel3 | otc-2492250-12751 | 2492250 | plant | 1.0 |  | NO-DATA: empty log |  |
| intel3 | otc-2492654-9926 | 2492654 | plant | 1.0 |  | NO-DATA: empty log |  |
| intel3 | otc-2492954-6522 | 2492954 | plant | 1.0 |  | NO-DATA: empty log |  |
| intel3 | otc-2763614-24494 | 2763614 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2921821-29738 | 2921821 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2935999-1489 | 2935999 | m8w | 0.5 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2983344-3082 | 2983344 | deck | 0.5 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3109443-30324 | 3109443 | chk_plant | 0.4 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3149500-30713 | 3149500 | chk_plant | 0.3 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3192077-6606 | 3192077 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3263460-26534 | 3263460 | chk_plant | 0.2 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3342633-25740 | 3342633 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3381908-27704 | 3381908 | plan1 | 0.1 |  | NO-DATA: empty log |  |
| intel3 | otc-3494201-23531 | 3494201 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | s81col-c3-pv69c7e9a6-1029224-1 | s81col-c3-pv69c7e9a6-1029224 | route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv74ebbc00-1219055-1 | s81col-c3-pv74ebbc00-1219055 | route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2844918-13895 | 2844918 | lb_1995_1995 | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3397489-18533 | 3397489 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 7.6 | last meaningful line 1.0 h ago (1668/2681 lines) | PROGRESS: log still growing |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 13.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.78 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | stage1 | 28.4 | last meaningful line 2.7 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 6.2 | last meaningful line 6.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3432489 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 4.3 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-291863 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 9.5 | last meaningful line 0.3 h ago (16932/16932 lines) | PROGRESS: log still growing |  |
