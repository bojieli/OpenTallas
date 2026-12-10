# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 101, 'NO-DATA': 38, 'KEEP': 54, 'PROGRESS': 8, 'PAUSED': 92}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 19.7 | overflow best 0.2497 last 0.3403 rows 6461 | before-window best 0.2497, window best 0.3243 | NO-PROGRESS: overflow best 0.3243 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 19.6 | drt_violations best 4390 last 4390 rows 8 | before-window best 70316, window best 4390 | R5 iteration 5 report: 2731 of  | DRT-BOX-STALL: iteration 5 report: 2731 of 5019 markers inside one 100 um box at x800 y250 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| intel2 | dpkit-serdes__t3-1207435 | serdes__t3 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:5172 -> 10:1100 | GRT-LABEL: DESIGN-FAIL: overflow 1100 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | abstract_exact | 12.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2439242 | ot_s81sl_leaf__t60 | 5_2_route | 5.9 | drt_violations best 38219 last 38219 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 8.0 | drt_violations best 126078 last 126078 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | otc-1548046-12117 | 1548046 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-1317875 | s2eco-dp_cbn_q01 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-3870529 | s2eco-dp_kv3_hgi_v5 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-3674174 | s2eco-dp_serdes__t1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_1650901_short_126c6982ca | so_1650901_short_126c6982ca | abstract_exact | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_44737_ff_24563 | so_44737_ff_24563 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | so_44737_tt_24563 | so_44737_tt_24563 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-554040 | dsdv_slice_iq_C__t1 | 5_1_grt | 3.2 | last meaningful line 1.8 h ago (346/1354 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-2736704 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.4 | overflow best 0.3283 last 0.4907 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2313284 | ot_s81sl_leaf__t57 | 3_3_place_gp | 1.8 | overflow best 0.2997 last 0.4013 rows 334 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t66-3361118 | ot_s81sl_leaf__t66 | 5_2_route | 4.4 | drt_violations best 61310 last 61310 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2629334 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 5.2 | last meaningful line 2.8 h ago (85/85 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 12.8 | last meaningful line 0.3 h ago (1418/1419 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-135668-10468 | 135668 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4026667-16241 | 4026667 | column | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-3637552 | s2eco-dp_hd_lep0N_w | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_hd_st_n3_turn-255919 | s2eco-dp_hd_st_n3_turn | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 0.3 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t13_25 | tiles_qc8r_tiles_t13_25 | drt | 0.3 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t15_3 | tiles_qc8r_tiles_t15_3 | drt | 0.3 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t15_5 | tiles_qc8r_tiles_t15_5 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t17_24 | tiles_qc8r_tiles_t17_24 | drt | 0.3 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t18_24 | tiles_qc8r_tiles_t18_24 | drt | 0.3 | last meaningful line 0.1 h ago (258/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t19_24 | tiles_qc8r_tiles_t19_24 | drt | 0.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t20_19 | tiles_qc8r_tiles_t20_19 | drt | 0.3 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t24_3 | tiles_qc8r_tiles_t24_3 | drt | 0.3 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t29_5 | tiles_qc8r_tiles_t29_5 | drt | 0.3 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t31_3 | tiles_qc8r_tiles_t31_3 | drt | 0.3 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 0.3 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 0.3 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t36_2 | tiles_qc8r_tiles_t36_2 | drt | 0.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t36_30 | tiles_qc8r_tiles_t36_30 | drt | 0.3 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t37_38 | tiles_qc8r_tiles_t37_38 | drt | 0.3 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t41_32 | tiles_qc8r_tiles_t41_32 | drt | 0.3 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t47_32 | tiles_qc8r_tiles_t47_32 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t47_4 | tiles_qc8r_tiles_t47_4 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 0.3 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-987861-19500 | 987861 | drt | 0.3 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | s81-pv4593e8e5-padeco-1210 | s81-pv4593e8e5-padeco | focused.otrun | 4.3 | last meaningful line 0.6 h ago (1470/1470 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | so_296343_ff_10464 | so_296343_ff_10464 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | so_296343_tt_10464 | so_296343_tt_10464 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | so_36837_ff_81714 | so_36837_ff_81714 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.7 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 0.7 | last meaningful line 0.0 h ago (638/638 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 0.7 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t11_31 | tiles_qc8r_tiles_t11_31 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t11_39 | tiles_qc8r_tiles_t11_39 | drt | 0.4 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 0.7 | last meaningful line 0.0 h ago (593/593 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 0.7 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 0.7 | last meaningful line 0.1 h ago (632/632 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_40 | tiles_qc8r_tiles_t14_40 | drt | 0.1 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_39 | tiles_qc8r_tiles_t15_39 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_19 | tiles_qc8r_tiles_t17_19 | drt | 0.7 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_2 | tiles_qc8r_tiles_t17_2 | drt | 0.7 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_39 | tiles_qc8r_tiles_t17_39 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_6 | tiles_qc8r_tiles_t32_6 | drt | 0.3 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 0.7 | last meaningful line 0.0 h ago (692/692 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_24 | tiles_qc8r_tiles_t33_24 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t35_37 | tiles_qc8r_tiles_t35_37 | drt | 0.2 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t36_13 | tiles_qc8r_tiles_t36_13 | drt | 0.3 | last meaningful line 0.0 h ago (337/337 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t38_20 | tiles_qc8r_tiles_t38_20 | drt | 0.2 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_27 | tiles_qc8r_tiles_t47_27 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_9 | tiles_qc8r_tiles_t47_9 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | colcredit_merge | colcredit_merge | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Wi-3534361 | kv3_hub_Wi | 3_4_place_resized | 4.1 | last meaningful line 0.2 h ago (690/690 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_2_route | 7.4 | last meaningful line 0.7 h ago (282/283 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (7689/7689 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 4_1_cts | 7.3 | last meaningful line 0.0 h ago (7698/7698 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-2851761-13646 | 2851761 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-2530595 | s2eco-dp_hd_lep0N_w | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_fe_v2-1852510 | s2eco-dp_sle_fe_v2 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__clc6d66f5b-1375893 | s2eco-dp_sle_su_l1 | route | 3.1 | last meaningful line 0.1 h ago (402/402 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1376551 | s2eco-dp_slw_su_l1 | route | 3.1 | last meaningful line 0.2 h ago (461/461 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-hc_qkd_kvs_ctl__371_52x371_52-2860450 | s2eco-hc_qkd_kvs_ctl__371_52x371_52 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_plan | tiles_chainSb_tiles_plan | plan | 0.7 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_2 | tiles_qc8r_tiles_t10_2 | drt | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_34 | tiles_qc8r_tiles_t10_34 | drt | 0.7 | last meaningful line 0.1 h ago (648/648 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.4 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_6 | tiles_qc8r_tiles_t11_6 | drt | 0.7 | last meaningful line 0.0 h ago (656/656 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t12_31 | tiles_qc8r_tiles_t12_31 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 0.4 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 0.7 | last meaningful line 0.0 h ago (517/517 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 0.7 | last meaningful line 0.0 h ago (841/841 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t17_22 | tiles_qc8r_tiles_t17_22 | drt | 0.7 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-699794 | kv3_hub_Wi | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | 5_2_route | 2.3 | last meaningful line 0.5 h ago (384/385 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | generate_abstract | 10.9 | last meaningful line 0.3 h ago (64/64 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1010102-18964 | 1010102 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1547029-8914 | 1547029 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-404844-15678 | 404844 | s2close.queue | 2.8 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2586062 | s2eco-dp_ot_s81sl_leaf__t1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-3120724 | s2eco-dp_ot_s81sl_leaf__t42 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3487874 | s2eco-dp_ot_s81sl_leaf__t51 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1806980 | s2eco-dp_slw_fe_v1 | - | 9.6 |  | NO-DATA: no log found |  |
| epyc8 | so_1960954_short_16d08a7632 | so_1960954_short_16d08a7632 | stage1 | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_2417480_short_e540ef7a71 | so_2417480_short_e540ef7a71 | generate_abstract | 0.4 | last meaningful line 0.3 h ago (64/64 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_3094527_ff_65768 | so_3094527_ff_65768 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3094527_tt_65768 | so_3094527_tt_65768 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3139797_ff_82523 | so_3139797_ff_82523 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3139797_tt_82523 | so_3139797_tt_82523 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_4124745_ff_516 | so_4124745_ff_516 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_4124745_tt_516 | so_4124745_tt_516 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_983892_ff_8959 | so_983892_ff_8959 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_983892_tt_8959 | so_983892_tt_8959 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-746223 | ot_s81sl_leaf__t10 | abstract_exact | 11.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3108649-28088 | 3108649 | s2close.queue | 1.8 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-453831-16928 | 453831 | abstract_exact | 0.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_host_e-597330 | s2eco-dp_hd_host_e | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-863145 | s2eco-dp_hd_spn_end | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_spn_wshim_rx-86349 | s2eco-dp_hd_spn_wshim_rx | s2close.queue | 0.8 | last meaningful line 0.5 h ago (83/83 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-703135 | s2eco-dp_hd_st_n3_turn | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2414416 | s2eco-dp_ot_s81sl_leaf__t37 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 0.6 | last meaningful line 0.0 h ago (470/470 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_33 | tiles_qc8r_tiles_t11_33 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t13_38 | tiles_qc8r_tiles_t13_38 | drt | 0.7 | last meaningful line 0.1 h ago (776/776 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 0.6 | last meaningful line 0.0 h ago (761/761 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_18 | tiles_qc8r_tiles_t14_18 | drt | 0.6 | last meaningful line 0.1 h ago (586/586 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.6 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_8 | tiles_qc8r_tiles_t15_8 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t6_8 | tiles_qc8r_tiles_t6_8 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3133589 | ot_s81sl_leaf__t8 | 3_3_place_gp | 2.1 | overflow best 0.2986 last 0.3241 rows 304 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3583065 | s2eco-dp_kv3_pc_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-907119 | s2eco-dp_serdes__t16 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_197723_pg_60818 | so_197723_pg_60818 | pg_check | 3.0 | last meaningful line 1.6 h ago (37/37 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | so_2079195_ff_5746 | so_2079195_ff_5746 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_2079195_tt_5746 | so_2079195_tt_5746 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_578336_short_50b084f836 | so_578336_short_50b084f836 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_2_route | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1069121-14654 | 1069121 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1092998-18081 | 1092998 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1599228-15681 | 1599228 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 5_2_route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 5_2_route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3171308-30318 | 3171308 | winroute | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-3150415 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1258708-19727 | 1258708 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-274576-14894 | 274576 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-428791-9139 | 428791 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-958517-19484 | 958517 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1064437-8471 | 1064437 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1950599-31267 | 1950599 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2068319-14534 | 2068319 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2796947-31033 | 2796947 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3113150-3696 | 3113150 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3118537-10856 | 3118537 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3631318_short_a31e6a0076 | so_3631318_short_a31e6a0076 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1025359-10433 | 1025359 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-509185-20820 | 509185 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-659822-20636 | 659822 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-775415-6848 | 775415 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-809461-27826 | 809461 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-851417-7984 | 851417 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 13.6 | drt_violations best 94 last 134 rows 42 | before-window best 114, window best 94 | PROGRESS: drt_violations improved 17.5 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 14.2 | last meaningful line 10.0 h ago (1532/2542 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 14.2 | last meaningful line 4.9 h ago (1533/2541 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_hgi_v7-12919 | kv3_hgi_v7 | generate_abstract | 9.3 | last meaningful line 0.0 h ago (82/82 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 12.7 | last meaningful line 8.5 h ago (1490/2500 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 9.5 | last meaningful line 9.5 h ago (62/62 lines) | PROGRESS: computing (0.98 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_2_route | 12.9 | drt_violations best 57436 last 57436 rows 1 | before-window best 57436, window best 57436 | PROGRESS: drt_violations: active iteration at 17596 < best completed total 57436 (in-itera |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 8.4 | last meaningful line 8.3 h ago (66/66 lines) | PROGRESS: computing (0.96 cores), quiet 8.25 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 5_2_route | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1073999 | kv3_pc | 2_4_floorplan_pdn | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 4_1_cts | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 4_1_cts | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 7.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-317194 | ot_s81sl_leaf__t24 | 5_2_route | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-3538070 | ot_s81sl_leaf__t68 | 5_2_route | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-567489 | ot_s81sl_leaf__t71 | 5_2_route | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-1598829-23668 | 1598829 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-1826518-25233 | 1826518 | s2close.queue | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-4109641-21486 | 4109641 | abstract_exact | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | coord-gunit-t1-native-pg-1210-scoped-pad-drt | coord-gunit-t1-native-pg-1210-scoped-pad-drt | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | coord-pv11b6518d-native-pg-1210-scoped-pad-drt | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-2366748 | cbx_q10 | 5_2_route | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 5_2_route | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-196850-25002 | 196850 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | otc-2858601-13341 | 2858601 | merged.clip | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | otc-2985372-9994 | 2985372 | legalize.otrun | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-355714-32214 | 355714 | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | otc-3768173-4905 | 3768173 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | otc-3835327-9266 | 3835327 | winroute | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3887894-19217 | 3887894 | otrun | 4.0 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | otc-4009157-7047 | 4009157 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | coord-pv910-router-delta-new-1210 | coord-pv910-router-delta-new | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | coord-pv910-router-delta-old-1210 | coord-pv910-router-delta-old | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | coord-pv91095415-one-data-eco-1210 | coord-pv91095415-one-data-eco | eco.otrun | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | coord-pve3ab90e7-pad-eco-1210 | coord-pve3ab90e7-pad-eco | - | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 5_2_route | 7.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-13931-23969 | 13931 | run | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-405148-7808 | 405148 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-753922-25053 | 753922 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-899472-7607 | 899472 | drt | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-902315-11749 | 902315 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-906209-31750 | 906209 | drt | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-906359-2111 | 906359 | drt | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-914164-27144 | 914164 | drt | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-923637-5533 | 923637 | drt | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-925380-19469 | 925380 | drt | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-308602 | col_h9_r2__t1 | 5_2_route | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 52.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 51.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 5.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2099890-8569 | 2099890 | s2close.queue | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2455031-4395 | 2455031 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 9.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-140141-2935637 | ap-render-dpkit-ot_s81sl_leaf__t57-140141 | s2close.queue | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387-830732 | ap-render-dpkit-ot_s81sl_leaf__t57-2801387 | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | coord-pv45d0c698-source-pad-1210 | coord-pv45d0c698-source-pad | reconstruct.otrun | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 3_1_place_gp_skip_io | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_3_place_gp | 13.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 13.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_2_route | 8.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 13.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-400442 | ot_s81sl_leaf__t32 | 3_5_place_dp | 11.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 13.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 13.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 13.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_2_route | 11.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 13.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 13.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 15.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_3_place_gp | 11.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1684968-5332 | 1684968 | s2close.queue | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-173203-30275 | 173203 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2467747-31900 | 2467747 | s2close.queue | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3348720-10344 | 3348720 | - | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-675187-16436 | 675187 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-796005-9445 | 796005 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_wshim_rx-657300 | s2eco-dp_hd_spn_wshim_rx | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-347491 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 28.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 24.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
