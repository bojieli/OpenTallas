# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-30 04:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 133, 'NO-DATA': 20, 'KEEP': 6, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 93.9 | last meaningful line 30.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 30.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 41.6 | drt_violations best 813 last 2558 rows 35 | before-window best 813, window best 2558 | NO-PROGRESS: drt_violations best 2558 vs 813 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LINK decides; never |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3256913 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.2 | overflow best 0.1971 last 0.249 rows 278 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3156741 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.7921 last 0.7921 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3934118 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.8 | overflow best 0.1794 last 0.4343 rows 268 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2160609 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 3.9 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3181396 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 0.7 | repair_Violations best 922 last 1018 rows 14 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3606803 | dsdv_slice_lepe_nh_mus_C__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (1101/1101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 5.1 | repair_Remaining best 168735 last 168735 rows 521 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-624005 | ot_s81sl_leaf__t42 | 5_2_route | 2.3 | last meaningful line 0.1 h ago (357/358 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (2025/2031 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3580928 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-239353-24034 | 239353 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2755721-14649 | 2755721 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-285012-9215 | 285012 | bar | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3322149-4587 | 3322149 | chk | 3.2 | last meaningful line 0.2 h ago (273/273 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | otc-3447381-13700 | 3447381 | chk | 3.1 | last meaningful line 0.1 h ago (237/237 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-3511681-28475 | 3511681 | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3770452-2052 | 3770452 | rr | 0.4 | last meaningful line 0.0 h ago (3122/3122 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | beol_in | 5.4 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | chk_plant | 5.4 | last meaningful line 0.2 h ago (263/263 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | condescending_bohr | condescending_bohr | ir_new | 4.7 | last meaningful line 0.7 h ago (897/897 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | gracious_lalande | gracious_lalande | chk_in | 3.7 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 201.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2536311-2-check_digest | ot-rb-2536311-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-2796491-0-check | ot-rb-2796491-0-check | check | 0.7 | last meaningful line 0.1 h ago (118748/118748 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1769723-21548 | 1769723 | chk_new | 4.6 | last meaningful line 0.2 h ago (277/277 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1991314-19411 | 1991314 | m8w | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2967237-3524 | 2967237 | p_in | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3035030-16946 | 3035030 | deck | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3265387-31001 | 3265387 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3269754-25156 | 3269754 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3332234-28275 | 3332234 | chk2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3777191-27592 | 3777191 | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | ap-render-geomcore-ftsta-2829191 | ap-render-geomcore-ftsta | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 5.0 | overflow best 0.1917 last 0.3519 rows 280 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-773611 | kv3_hg_v1p4 | 5_1_grt | 2.5 | last meaningful line 0.5 h ago (511/1524 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_Wo-1642600 | kv3_hub_Wo | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | pregrt_ff_hold | 7.0 | repair_TNS best 485379 last 485379 rows 833 | YOUNG: stage 1.0 h < 1 h |  |
| epyc14 | dpkit-serdes__t12-3034944 | serdes__t12 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t14-2493407 | serdes__t14 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t15__cla2127225-2884623 | serdes__t15 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t15__cla3d02796-2720958 | serdes__t15 | 1_synth | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t16-2657031 | serdes__t16 | 2_1_floorplan | 0.4 | repair_Viol best 142 last 142 rows 81 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-serdes__t1__clb45db5be-2641493 | serdes__t1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t3-2534968 | serdes__t3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-2912969 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 4.8 | last meaningful line 2.8 h ago (1547/1547 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-3288831 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 4.4 | last meaningful line 2.3 h ago (2431/2432 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | elastic_bardeen | elastic_bardeen | chk_in | 0.4 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 200.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2860496-2-final.drc | ot-rb-2860496-2-final.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2891456-2-final.drc | ot-rb-2891456-2-final.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1324070-15288 | 1324070 | chk | 1.8 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2717143-15419 | 2717143 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2919771-23174 | 2919771 | mkviews | 0.1 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3046516-10146 | 3046516 | chk | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3087471-2684 | 3087471 | chk | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | beol_in | 7.6 | last meaningful line 0.0 h ago (836/836 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_plant | 7.6 | last meaningful line 0.2 h ago (285/285 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | rr_2973876_tt_32208 | rr_2973876_tt_32208 | sta | 0.0 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | admiring_blackwell | admiring_blackwell | ir_in | 4.5 | last meaningful line 2.8 h ago (885/885 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | - | 10.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2740398 | dsdv_slice_c1x_C__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-977545 | dsdv_slice_c1x_C__t1 | 3_4_place_resized | 3.5 | last meaningful line 0.1 h ago (710/710 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1257167 | dsdv_slice_c1x_C__t6 | pregrt_ff_hold | 1.0 | repair_TNS best 1.4628e+07 last 1.4628e+07 rows 369 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2741105 | dsdv_slice_c1x_C__t6 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-811105 | dsdv_slice_c1x_C__t6 | 3_4_place_resized | 3.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-472957 | dsdv_slice_c1x_C__t7 | pregrt_ff_hold | 1.4 | repair_TNS best 1.23452e+07 last 1.23452e+07 rows 567 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-667600 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.7 | overflow best 0.1701 last 0.198 rows 429 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1883263 | dsdv_slice_c1x_C__t8 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (287/287 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-3939351 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 1.8 | overflow best 0.194 last 0.194 rows 210 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-870883 | kv3_hg_v3 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2613204 | kv3_pv_v3e | 3_4_place_resized | 2.5 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-947822 | kv3_pv_v6 | 3_3_place_gp | 1.2 | overflow best 0.5266 last 0.5266 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3598231 | kv3_pv_v8e | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | generate_abstract | 25.7 | last meaningful line 2.4 h ago (97/97 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | intelligent_jang | intelligent_jang | ir_new | 4.3 | last meaningful line 0.0 h ago (896/896 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | loving_mclaren | loving_mclaren | - | 4.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3325887-20661 | 3325887 | deck | 2.1 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 5.6 |  | NO-DATA: no log found |  |
| epyc7 | relaxed_hoover | relaxed_hoover | m8w | 4.3 |  | NO-DATA: empty log |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_new | 10.6 | last meaningful line 1.5 h ago (897/897 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | compassionate_bose | compassionate_bose | chk_in | 4.5 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | distracted_spence | distracted_spence | pg_new | 4.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_2_route | 7.6 | drt_violations best 36881 last 36881 rows 3 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-3067538 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.4643 last 0.4643 rows 32 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-21149 | drcfix-qcm9-1379502 | chk | 2.7 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-2255250-22297 | drcfix-qcm9-2255250 | fix2 | 2.6 | last meaningful line 0.1 h ago (404/404 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | fervent_lovelace | fervent_lovelace | chk_in | 4.5 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | interesting_mirzakhani | interesting_mirzakhani | chk_new | 4.5 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | kind_shannon | kind_shannon | pg_new | 4.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | nice_nightingale | nice_nightingale | chk_new | 4.5 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-755920-1-check_digest | ot-rb-755920-1-check_digest | check_digest | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1129351-14635 | 1129351 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1145614-15151 | 1145614 | m8w | 3.5 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-1412205-28786 | 1412205 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-213861-16249 | 213861 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-2356815-17562 | 2356815 | chk | 2.5 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-3638787-24362 | 3638787 | fixed.drc | 1.5 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-463523-7170 | 463523 | m8w | 4.0 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | otc-569462-17431 | 569462 | rr | 3.9 | last meaningful line 0.0 h ago (400/400 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | otc-777795-30801 | 777795 | rr | 0.4 | last meaningful line 0.0 h ago (4992/4992 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-993536-20702 | 993536 | patch | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | wonderful_austin | wonderful_austin | chk_in | 4.4 | last meaningful line 0.2 h ago (266/266 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t6-3825432-472935 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3825432 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 4.2 | last meaningful line 1.5 h ago (1544/1544 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 103.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy_fix2deck | kvfix_kv3_phy_fix2deck | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | ot-rb-3974232-0-check | ot-rb-3974232-0-check | check | 1.0 | last meaningful line 0.1 h ago (3532/3532 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-222438-15920 | 222438 | rr | 0.7 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-240432-9267 | 240432 | rr | 0.6 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3006615-22410 | 3006615 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-307540-14898 | 307540 | rr | 0.6 | last meaningful line 0.0 h ago (330/330 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-32304-10154 | 32304 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3389528-23953 | 3389528 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3419036-29308 | 3419036 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3610416-8619 | 3610416 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3838359-8019 | 3838359 | wdef | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-4034060-762 | 4034060 | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-4156522-111 | 4156522 | deck | 0.8 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-571140-24390 | 571140 | deck | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_svc_lo_dsdv_svc_rs__t5-3387872 | s2eco-dp_svc_lo_dsdv_svc_rs__t5 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3902913 | kv3_hg_v1__r889141819 | 3_4_place_resized | 1.7 | last meaningful line 0.1 h ago (459/459 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-4038416 | kv3_hg_v1__r88f4bfb40 | 3_4_place_resized | 1.7 | last meaningful line 0.1 h ago (474/474 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-4132969 | kv3_hg_v1__r8dffc461a | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-3744307 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2288343 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (511/1524 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-2546900 | kv3_hg_v1p5 | 5_1_grt | 2.4 | last meaningful line 0.5 h ago (510/1519 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-1779062 | kv3_hub_Eo | 4_1_cts | 0.7 | last meaningful line 0.3 h ago (18195/18195 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-1394660 | kv3_hub_Wi | 4_1_cts | 0.9 | last meaningful line 0.4 h ago (12386/12386 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3650759 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-1324688-6743 | 1324688 | deck | 3.2 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | otc-1598915-5258 | 1598915 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3275333-7693 | 3275333 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3292614-1840 | 3292614 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-4016611-25543 | 4016611 | deck | 1.7 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 14.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t1-2921496 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 1.7 | overflow best 0.1993 last 0.1993 rows 202 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t6-3053447 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.6 | overflow best 0.2252 last 0.9892 rows 147 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-2993270 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.7 | overflow best 0.2268 last 0.6955 rows 300 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-291863 | dsdv_slice_lepw_mu_C__t1 | selrange | 0.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-kv3_hg_v1p2-3384277 | kv3_hg_v1p2 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-761059 | kv3_pv_v1n | 3_4_place_resized | 3.9 | last meaningful line 0.1 h ago (856/856 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (16760/16760 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-134048 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (1256/1256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvfix_v6 | kvfix_v6 | chk | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 201.4 |  | NO-DATA: no log found |  |
| intel3 | otc-12728-31319 | 12728 | deck | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2473064-19199 | 2473064 | deck | 2.2 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-3109452-175 | 3109452 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-364201-26660 | 364201 | deck | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3678172-75 | 3678172 | m8w | 1.0 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-464558-31923 | 464558 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-568457-18394 | 568457 | m8w | 4.1 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-2694820-27128 | 2694820 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv69c7e9a6-1063092 | s2eco-dp_col_h10_r1__t1 | route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv74ebbc00-1250966 | s2eco-dp_col_h10_r1__t1 | route | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-77561 | s2eco-dp_col_h10_r2__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pv0713a75a-3225327-1 | s81col-c3-pv0713a75a-3225327 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 6.3 | last meaningful line 0.1 h ago (2880/2880 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 5.9 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | pregrt_ff_hold | 7.2 | last meaningful line 0.0 h ago (4480/4480 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-3673584 | dsdv_slice_c1x_C__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 1.18294e+07 last 1.18294e+07 rows 2508 | before-window best 1.34419e+07, window best 1.18294e+07 | PROGRESS: repair_TNS improved 12.0 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-3686604 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.3 | repair_Violations best 0 last 0 rows 26 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3432489 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 6.9 | last meaningful line 0.0 h ago (2401/2401 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2078352 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 2.7 | grt_overflow best 0 last 919 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-907939 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 3.7 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 12.0 | last meaningful line 11.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.77 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 12.0 | last meaningful line 11.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.77 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 11.0 | last meaningful line 10.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 10.77 h < 12 h: silence is not a stall while the CPU  |  |
