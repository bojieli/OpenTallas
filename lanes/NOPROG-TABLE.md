# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 140, 'NO-DATA': 19, 'KEEP': 6, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 93.7 | last meaningful line 30.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 41.4 | drt_violations best 813 last 2558 rows 35 | before-window best 813, window best 2558 | NO-PROGRESS: drt_violations best 2558 vs 813 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 12.2 | last meaningful line 12.0 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (DECK-CENSUS decides; ne |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.0 | overflow best 0.2408 last 0.5992 rows 226 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 3.0 | overflow best 0.9754 last 0.9754 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.5 | overflow best 0.2898 last 0.6526 rows 216 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.6 | overflow best 0.1922 last 0.4756 rows 233 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-773464 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 4.4 | overflow best 0.1662 last 0.1981 rows 299 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3181396 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3606803 | dsdv_slice_lepe_nh_mus_C__t1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 4.8 | overflow best 0.1903 last 0.1992 rows 251 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-624005 | ot_s81sl_leaf__t42 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (351/352 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1954/1954 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-2151217 | ot_s81sl_leaf__t9 | pregrt_ff_hold | 3.6 | repair_TNS best 980987 last 980987 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3580928 | svc_lo_dsdv_svc_rs__t1 | synth_odb_v | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | chk | 3.0 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 2.9 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-3511681-28475 | 3511681 | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3770452-2052 | 3770452 | rr | 0.2 | last meaningful line 0.0 h ago (1378/1378 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | beol_in | 5.2 | last meaningful line 0.0 h ago (614/614 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_plant | 5.2 | last meaningful line 0.2 h ago (261/261 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-4008758-32246 | 4008758 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4070840-28307 | 4070840 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_new | 4.4 | last meaningful line 0.5 h ago (897/897 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | chk_in | 3.5 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 201.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2536311-0-check | ot-rb-2536311-0-check | check | 0.8 | last meaningful line 0.1 h ago (21426/21426 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | ot-rb-2796491-0-check | ot-rb-2796491-0-check | check | 0.5 | last meaningful line 0.1 h ago (118742/118742 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | chk_new | 4.4 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 4.2 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-2905060-25471 | 2905060 | chk1 | 0.3 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2967237-3524 | 2967237 | p_in | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3035030-16946 | 3035030 | deck | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3098316-22148 | 3098316 | add | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3103715-1337 | 3103715 | add | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 4.8 | overflow best 0.1917 last 0.7736 rows 213 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-hd_spn_eshim_rx-2510079 | hd_spn_eshim_rx | 5_2_route | 0.3 | drt_violations best 244 last 244 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-hd_turn_b-2480715 | hd_turn_b | 6_report | 0.3 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-773611 | kv3_hg_v1p4 | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (511/1518 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_Wo-1642600 | kv3_hub_Wo | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | pregrt_ff_hold | 7.0 | repair_TNS best 3040.44 last 3040.44 rows 3350 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | pregrt_ff_hold | 6.7 | repair_TNS best 647837 last 647837 rows 493 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-serdes__t14-2493407 | serdes__t14 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t15__cla3d02796-2720958 | serdes__t15 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t16-2657031 | serdes__t16 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t1__clb45db5be-2641493 | serdes__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (351/351 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t3-2534968 | serdes__t3 | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (354/354 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 4.6 | last meaningful line 2.5 h ago (1547/1547 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 4.2 | last meaningful line 2.0 h ago (2431/2432 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | elastic_bardeen | elastic_bardeen | chk_in | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | geomcore-ftsta | geomcore-ftsta | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 200.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2754075-0-check | ot-rb-2754075-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1324070-15288 | 1324070 | flat | 1.6 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2471239-21794 | 2471239 | flat | 0.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2509749-29595 | 2509749 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2717143-15419 | 2717143 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2803316-30003 | 2803316 | route_binding.1a6db38e3b36a3ea.router | 0.0 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2804548-5407 | 2804548 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2814753-8948 | 2814753 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3624453-8533 | 3624453 | beol_in | 7.4 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 7.3 | last meaningful line 0.4 h ago (283/283 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | vigilant_lichterman | vigilant_lichterman | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 4.2 | last meaningful line 2.5 h ago (885/885 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | m8w | 10.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 3.3 | overflow best 0.1935 last 0.2357 rows 260 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1257167 | dsdv_slice_c1x_C__t6 | pregrt_ff_hold | 0.7 | repair_TNS best 1.47732e+07 last 1.47732e+07 rows 244 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 3.4 | overflow best 0.3185 last 0.8914 rows 161 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-472957 | dsdv_slice_c1x_C__t7 | pregrt_ff_hold | 1.2 | repair_TNS best 1.2486e+07 last 1.2486e+07 rows 443 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.5 | overflow best 0.3398 last 0.6892 rows 300 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1883263 | dsdv_slice_c1x_C__t8 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3939351 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 1.6 | overflow best 0.5622 last 0.8593 rows 160 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v3-870883 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2613204 | kv3_pv_v3e | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-947822 | kv3_pv_v6 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8017 last 0.8017 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3598231 | kv3_pv_v8e | 3_3_place_gp | 1.7 | overflow best 0.3605 last 0.3605 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 25.4 | last meaningful line 2.1 h ago (97/97 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_new | 4.0 | last meaningful line 0.5 h ago (885/885 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | chk_plant | 4.0 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3325887-20661 | 3325887 | deck | 1.9 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | m8w | 5.4 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | relaxed_hoover | relaxed_hoover | chk_plant | 4.0 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 10.4 |  | NO-DATA: no log found |  |
| epyc8 | compassionate_bose | compassionate_bose | chk_in | 4.3 | last meaningful line 0.2 h ago (263/263 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_new | 4.0 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 7.3 | drt_violations best 47910 last 47910 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-3067538 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.5031 last 0.5031 rows 27 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-21149 | drcfix-qcm9-1379502 | chk | 2.5 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-2255250-22297 | drcfix-qcm9-2255250 | fix2 | 2.3 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | - | 4.3 |  | NO-DATA: no log found |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | chk_new | 4.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | ir_in | 4.3 | last meaningful line 1.2 h ago (897/897 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | - | 4.2 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-755920-1-check_digest | ot-rb-755920-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-213861-16249 | 213861 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-2356815-17562 | 2356815 | chk | 2.2 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3638787-24362 | 3638787 | 86c.drc | 1.2 | last meaningful line 0.0 h ago (1999/1999 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 3.8 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 3.7 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-636362-26483 | 636362 | rr | 3.6 | last meaningful line 0.0 h ago (1096/1096 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-777795-30801 | 777795 | rr | 0.1 | last meaningful line 0.0 h ago (4925/4925 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | chk_in | 4.2 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t6-3825432-472935 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.3 | last meaningful line 0.8 h ago (101/101 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 3.9 | last meaningful line 1.3 h ago (1544/1544 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 103.0 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy_fix2deck | kvfix_kv3_phy_fix2deck | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | ot-rb-3974232-0-check | ot-rb-3974232-0-check | check | 0.7 | last meaningful line 0.1 h ago (3528/3528 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-222438-15920 | 222438 | rr | 0.4 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-240432-9267 | 240432 | rr | 0.4 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3006615-22410 | 3006615 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-307540-14898 | 307540 | rr | 0.3 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-32304-10154 | 32304 | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-326851-728 | 326851 | rr | 0.3 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3389528-23953 | 3389528 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3419036-29308 | 3419036 | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-3610416-8619 | 3610416 | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3838359-8019 | 3838359 | parent | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-4034060-762 | 4034060 | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4156522-111 | 4156522 | deck | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-571140-24390 | 571140 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872 | s2eco-dp_svc_lo_dsdv_svc_rs__t5 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_700882_tt_639 | so_700882_tt_639 | sta | 0.0 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3902913 | kv3_hg_v1__r889141819 | 3_3_place_gp | 1.5 | overflow best 0.0997 last 0.0997 rows 51 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-4038416 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 1.4 | overflow best 0.0994 last 0.0994 rows 46 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-4132969 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 1.4 | overflow best 0.202 last 0.2324 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2078352 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 2.4 | last meaningful line 0.7 h ago (507/1522 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-3744307 | kv3_hg_v1p3__r838481cd7 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2288343 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (511/1520 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-2546900 | kv3_hg_v1p5 | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (510/514 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-2804918 | kv3_hg_v1p6 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (512/514 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-1779062 | kv3_hub_Eo | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (18195/18195 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-1394660 | kv3_hub_Wi | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (12386/12386 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3650759 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.6 | last meaningful line 0.8 h ago (111/111 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | leafreset_lec2_1036736 | leafreset_lec2_1036736 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 2.9 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-1598915-5258 | 1598915 | deck | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2469518-9074 | 2469518 | m8w | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-4016611-25543 | 4016611 | deck | 1.4 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 14.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-2921496 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.5431 last 0.9031 rows 144 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-3053447 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.4 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-2993270 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.4 | overflow best 0.6702 last 0.9892 rows 24 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | dpkit-kv3_hg_v1p2-3384277 | kv3_hg_v1p2 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_4_place_resized | 3.6 | repair_Remaining best 385551 last 385551 rows 403 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 6.5 | last meaningful line 0.2 h ago (16760/16760 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-134048 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvfix_v6 | kvfix_v6 | chk | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 201.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-167683-0-check | ot-rb-167683-0-check | check | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-12728-31319 | 12728 | deck | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2473064-19199 | 2473064 | deck | 1.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-2943882-20947 | 2943882 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-2973156-15459 | 2973156 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-3109452-175 | 3109452 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-3678172-75 | 3678172 | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 3.9 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-2164369-6692 | 2164369 | check | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-77561 | s2eco-dp_col_h10_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv0713a75a-3225327-1 | s81col-c3-pv0713a75a-3225327 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 6.0 | last meaningful line 0.1 h ago (2878/2878 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 5.6 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 1.20943e+07 last 1.20943e+07 rows 2338 | before-window best 1.36241e+07, window best 1.20943e+07 | PROGRESS: repair_TNS improved 11.2 % in window |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3432489 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 6.6 | last meaningful line 0.1 h ago (2333/2333 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 3.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 11.7 | last meaningful line 11.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.52 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 11.7 | last meaningful line 11.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.52 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 10.7 | last meaningful line 10.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.52 h < 12 h: silence is not a stall while the CPU  |  |
