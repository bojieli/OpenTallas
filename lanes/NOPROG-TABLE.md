# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 4, 'YOUNG': 201, 'NO-DATA': 23, 'EXCLUDED': 3, 'PROGRESS': 14, 'END-EARLY': 1, 'PAUSED': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 9.5 | overflow best 0.2983 last 0.4786 rows 529 | before-window best 0.2983, window best 0.4373 | NO-PROGRESS: overflow best 0.4373 vs 0.2983 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-ot_s81sl_leaf__t37-1025346 | ot_s81sl_leaf__t37 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:48831 -> 10:35261 | GRT-LABEL: DESIGN-FAIL: overflow 35261 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 5.4 | grt rounds 3 overflow 5:59002 -> 10:1233 -> 15:577 | GRT-LABEL: DESIGN-FAIL: overflow 1233 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1316055 | ot_s81sl_leaf__t40 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:5500 -> 10:2738 | GRT-LABEL: DESIGN-FAIL: overflow 2738 at round 10 > 1000 |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-2101769 | ot_s81sl_leaf__t3 | 5_1_grt | 0.6 | grt rounds 2 overflow 5:33542 -> 10:23674 | GRT-LABEL: DESIGN-FAIL: overflow 23674 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (5184/5184 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1604822 | kv3_pc | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (5108/5108 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_4_place_resized | 2.0 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_5_place_dp | 9.1 | last meaningful line 1.3 h ago (78/78 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-72201 | ot_s81sl_leaf__t26 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.0 | overflow best 0.3029 last 0.4247 rows 306 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5059 last 0.5059 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | abstract_exact | 9.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-4193264 | ot_s81sl_leaf__t59 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t66-323796 | ot_s81sl_leaf__t66 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-stage1-3782331 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 6.9 | overflow best 0.2971 last 0.5488 rows 563 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (1624/1624 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (81/81 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 6.4 | last meaningful line 0.1 h ago (9439/9439 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 9.1 | last meaningful line 4.5 h ago (70/70 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | drdfull_qc_real_route_ck | drdfull_qc_real_route_ck | combo | 0.4 | last meaningful line 0.1 h ago (371/378 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1171575-13143 | 1171575 | 5_1_grt | 2.4 | grt_hold_TNS best 180195 last 180195 rows 6 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 9.6 | repair_Violations best 58 last 95 rows 19 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-3516-4492 | 3516 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-40540-8048 | 40540 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 3.1 | drt_violations best 197382 last 197382 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | s1o-qc_real-14 | s1o-qc_real | grt | 0.3 | last meaningful line 0.0 h ago (384/385 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | s81disp-eco-t42b | s81disp-eco-t42b | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | s81disp-eco-t60b | s81disp-eco-t60b | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2342536_pg_45523 | so_2342536_pg_45523 | s2close.queue | 1.4 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | so_271532_pg_50996 | so_271532_pg_50996 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_3097126_pg_91846 | so_3097126_pg_91846 | s2close.queue | 0.9 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | so_373773_ff_40006 | so_373773_ff_40006 | 6_report | 0.0 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_373773_tt_40006 | so_373773_tt_40006 | 6_report | 0.0 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_3946557_ff_72679 | so_3946557_ff_72679 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | so_3946557_tt_72679 | so_3946557_tt_72679 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-bk_sel__t2-238259 | bk_sel__t2 | 3_4_place_resized | 0.6 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | abstract_exact | 5.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-293716 | gunit__t1 | 3_5_place_dp | 0.6 | last meaningful line 0.2 h ago (51/51 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-3048031 | kv3_hg_v1p2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (8567/8567 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-845390 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (1272/2284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_2_route | 8.2 | drt_violations best 38415 last 38415 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2644962 | ot_s81sl_leaf__t1 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (8486/8486 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (279/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-802128 | ot_s81sl_leaf__t23 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (277/1284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-632660 | ot_s81sl_leaf__t34 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-711086 | ot_s81sl_leaf__t38 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8291 last 0.8767 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl501e5681-804589 | ot_s81sl_leaf__t54 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2609128 | ot_s81sl_leaf__t57 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (7527/7527 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-227175 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.6 | overflow best 0.6279 last 0.6279 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 6.6 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (11289/11289 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-3375004 | sle_sc_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 3_3_place_gp | 2.8 | overflow best 0.194 last 0.194 rows 194 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-125080-7601 | 125080 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1604732-3079 | 1604732 | 5_2_route | 3.2 | drt_violations best 15624 last 15624 rows 4 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 2.2 | repair_Violations best 16 last 38 rows 28 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2539318-21371 | 2539318 | 3_5_place_dp | 2.2 | last meaningful line 0.5 h ago (71/71 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 4.9 | drt_violations best 19377 last 19377 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-3288145-1358 | 3288145 | route | 1.8 | last meaningful line 0.1 h ago (451/451 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3982332-21338 | 3982332 | gen_lint_yosys | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_262093_pg_94250 | so_262093_pg_94250 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_3858728_pg_34891 | so_3858728_pg_34891 | pg_check | 0.9 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_614735_pg_66439 | so_614735_pg_66439 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-1870791 | cbx_q10 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-4188697 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 2.2 | repair_Remaining best 282052 last 282052 rows 106 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 6.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2869302 | kit | selrange | 2.7 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (1280/1281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-580002 | ot_s81_spine_h9r2__t1 | abstract_exact | 2.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 5_2_route | 2.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-436219 | ot_s81sl_leaf__t16 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 2.7 | overflow best 0.2986 last 0.5312 rows 497 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-1003281 | ot_s81sl_leaf__t4 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-678632 | ot_s81sl_leaf__t44 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | 3_3_place_gp | 3.2 | overflow best 0.2979 last 0.5232 rows 349 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3972892 | ot_s81sl_leaf__t53 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-3315425 | ot_s81sl_leaf__t54 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-1737264 | ot_s81sl_leaf__t68 | 3_3_place_gp | 1.3 | overflow best 0.3043 last 0.4679 rows 219 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-4089653 | ot_s81sl_leaf__t71 | 3_3_place_gp | 2.3 | overflow best 0.2977 last 0.5274 rows 387 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_1_grt | 6.3 | last meaningful line 0.2 h ago (283/1290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 9.2 | last meaningful line 2.0 h ago (1281/2290 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 8.8 | last meaningful line 3.0 h ago (86/86 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (12459/12459 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-381937-4664 | 381937 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | so_249285_pg_877 | so_249285_pg_877 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc7 | so_3519333_short_76765eae96 | so_3519333_short_76765eae96 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_3565618_pg_20394 | so_3565618_pg_20394 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3604074_pg_92267 | so_3604074_pg_92267 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3678185_ff_29555 | so_3678185_ff_29555 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3678185_tt_29555 | so_3678185_tt_29555 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (5859/5859 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | abstract_exact | 14.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (12175/12175 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2415756 | cbn_q00 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (12175/12175 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 2.5 | last meaningful line -0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_1_grt | 2.6 | last meaningful line 0.3 h ago (1277/2288 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-599323 | kv3_hub_Eo | 3_4_place_resized | 2.6 | last meaningful line 0.2 h ago (345/345 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_5_place_dp | 2.6 | last meaningful line 0.3 h ago (44/44 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_3_place_gp | 2.6 | overflow best 0.0993 last 0.0993 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2671025 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.7698 last 0.7737 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_3_place_gp | 2.4 | overflow best 0.2063 last 0.2063 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-1488223 | kv3_pc_v1 | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_3_place_gp | 2.6 | overflow best 0.0987 last 0.0987 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_3_place_gp | 2.6 | overflow best 0.0999 last 0.0999 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-3869464 | ot_s81sl_leaf__t11 | 3_4_place_resized | 2.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-place-direct-966787 | ot_s81sl_leaf__t11-place-direct | 3_3_place_gp | 0.3 | overflow best 0.3596 last 0.3596 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-2498285 | ot_s81sl_leaf__t21 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (275/1279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-745568 | ot_s81sl_leaf__t25 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4753/4753 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2795109 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.5 | overflow best 0.3057 last 0.646 rows 159 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5844/5844 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 4.4 | overflow best 0.2977 last 0.3205 rows 423 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1480338 | sle_fe_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 3_3_place_gp | 1.0 | overflow best 0.2004 last 0.2004 rows 36 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 8.8 | drt_violations best 10320 last 10320 rows 2 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_2_route | 7.5 | drt_violations best 27515 last 27515 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.9 | overflow best 0.405 last 0.405 rows 37 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | otc-1546049-24167 | 1546049 | s2close.queue | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 3.8 | drt_violations best 13 last 13 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 3.7 | last meaningful line 2.0 h ago (1217/1245 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 4.9 | last meaningful line 4.5 h ago (4/4 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | otc-277911-14045 | 277911 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-284340-10662 | 284340 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 7.8 | repair_Violations best 36 last 44 rows 15 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-332794-29005 | 332794 | 3_5_place_dp | 7.5 | last meaningful line 1.0 h ago (72/72 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 7.8 | repair_Violations best 571 last 596 rows 30 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-342304-32302 | 342304 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3954800-27336 | 3954800 | short.client | 0.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-580789-17279 | 580789 | 3_5_place_dp | 7.4 | last meaningful line 0.8 h ago (70/70 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_722594_ff_77651 | so_722594_ff_77651 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_722594_tt_77651 | so_722594_tt_77651 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_909165_pg_89278 | so_909165_pg_89278 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1274594 | col_h9_r2__t1 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (1276/1277 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 5.6 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 5.2 | last meaningful line 1.3 h ago (130/130 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 4.2 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (272/273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 5.3 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 4.3 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1717750 | kv3_hgi_v2 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (4102/4102 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 2_1_floorplan | 1.3 | last meaningful line 0.5 h ago (1426/1426 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9737 last 0.9737 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 4_2_tapbal_grt | 7.9 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4027797 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-171417 | ot_s81sl_leaf__t10 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 6.6 | overflow best 0.2109 last 0.2138 rows 365 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 6.2 | overflow best 0.3006 last 0.6722 rows 315 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 6_report | 5.8 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 5_1_grt | 6.1 | last meaningful line 0.3 h ago (167/167 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3307287 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.3 | overflow best 0.4817 last 0.4817 rows 5 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_3_place_gp | 4.1 | overflow best 0.3043 last 0.4812 rows 287 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (278/1283 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 4.1 | overflow best 0.2933 last 0.71 rows 429 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-stage1-328115 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1276132 | ot_s81sl_leaf__t7 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_3_place_gp | 2.7 | overflow best 0.3002 last 0.489 rows 155 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-3073154 | serdes__t16 | 3_5_place_dp | 3.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 7.5 | drt_violations best 59325 last 59325 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3457449 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 9.6 | last meaningful line 1.3 h ago (97/97 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 5.7 | last meaningful line 1.3 h ago (85/85 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (10565/10565 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 8.6 | overflow best 0.48 last 0.48 rows 34 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 7.9 | repair_Violations best 47 last 56 rows 18 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | parent_only_2 | 17.5 | last meaningful line -0.0 h ago (1316/1316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-809641-2001 | 809641 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_160215_pg_25347 | so_160215_pg_25347 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2540687_pg_87139 | so_2540687_pg_87139 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | so_3844931_pg_4658 | so_3844931_pg_4658 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_3942172_pg_8938 | so_3942172_pg_8938 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_414677_pg_38982 | so_414677_pg_38982 | s2close.queue | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | colcredit_mergeg | colcredit_mergeg | route | 0.6 | last meaningful line 0.3 h ago (298/298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (6192/6192 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2771999 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 764 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (11400/11400 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.5 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-2614939 | kv3_hub_Wo | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2660150 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8513 last 8513 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2667653 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8511 last 8511 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1093681 | kv3_pc_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2667953 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8510 last 8510 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1084061 | kv3_pc_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7234/7234 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-186137 | kv3_pc_v1 | 3_3_place_gp | 1.7 | overflow best 0.6643 last 0.6643 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-3981814 | kv3_pc_v1 | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (7636/7636 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4129993 | kv3_pc_v1 | 3_3_place_gp | 1.8 | overflow best 0.2028 last 0.2028 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v3-2596951 | kv3_pc_v3 | 2_1_floorplan | 0.4 | repair_Viol best 8506 last 8506 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 3_5_place_dp | 2.4 | last meaningful line 0.3 h ago (161/161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t24__cl2456157b-238756 | ot_s81sl_leaf__t24 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t42-2522329 | ot_s81sl_leaf__t42 | 3_3_place_gp | 0.4 | overflow best 0.5958 last 0.607 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t43-2426370 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t5-2859617 | ot_s81sl_leaf__t5 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7273 last 0.816 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (245/245 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t55-341710 | ot_s81sl_leaf__t55 | 3_3_place_gp | 1.6 | overflow best 0.3027 last 0.4047 rows 207 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t56-2385001 | ot_s81sl_leaf__t56 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-2990881 | ot_s81sl_leaf__t59 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-3092597 | ot_s81sl_leaf__t67 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t74-2114237 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.6 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 3_3_place_gp | 1.0 | overflow best 0.2834 last 0.9791 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_hc0__cl05696ed1-2274419 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (94/94 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2922545 | svc_hi_dsdv_svc_rs__t2_att | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2628462-18182 | 2628462 | kvsysc.eco | 0.3 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2628502-11380 | 2628502 | kvsysc.eco | 0.3 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-959540-24294 | 959540 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (11/11 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_603587_pg_57420 | so_603587_pg_57420 | pg_check | 1.0 | last meaningful line 0.2 h ago (2017/2017 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-185463 | serdes__t15 | 3_1_place_gp_skip_io | 1.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-250059 | serdes__t4 | 3_1_place_gp_skip_io | 1.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 10.2 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 14.4 | drt_violations best 14280 last 14280 rows 2 | before-window best 140936, window best 14280 | PROGRESS: drt_violations improved 89.9 % in window |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 7.7 | last meaningful line 0.0 h ago (7588/7588 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 8.1 | last meaningful line 0.1 h ago (9341/9341 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-serdes__t14-3906722 | serdes__t14 | 3_5_place_dp | 2.4 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 10.7 | overflow best 0.2952 last 0.4523 rows 338 | before-window best 0.3047, window best 0.2952 | PROGRESS: overflow improved 3.1 % in window |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 10.9 | LEC last write 0.0 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 34.2 | drt_violations best 901 last 1106 rows 19 | before-window best 1413, window best 901 | PROGRESS: drt_violations improved 36.2 % in window |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 9.8 | last meaningful line 0.0 h ago (1041/1041 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 4_1_cts | 3.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 6.7 | drt_violations best 44518 last 44518 rows 2 | before-window best 195033, window best 44518 | PROGRESS: drt_violations improved 77.2 % in window |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 7.1 | overflow best 0.2991 last 0.5015 rows 1148 | before-window best 0.3138, window best 0.2991 | PROGRESS: overflow improved 4.7 % in window |  |
| intel2 | dpkit-serdes__t15__cla2127225-1757923 | serdes__t15 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t2-1643707 | serdes__t2 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 42.7 | drt_violations best 6 last 6 rows 49 | before-window best 4587, window best 6 | END-EARLY: flat low plateau at 6 violations: route ends after the running iteration, ECO ne |  |
| epyc13 | otc-165662-25270 | 165662 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2939434-19602 | 2939434 | route | 2.1 | last meaningful line 0.2 h ago (439/439 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-glue-898500 | glue | 6_report | 24.0 | last meaningful line 0.0 h ago (33/33 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_2_route | 22.4 | last meaningful line 0.1 h ago (141/141 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_TT | 23.4 | last meaningful line 0.1 h ago (111413/111413 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 24.1 | last meaningful line 0.2 h ago (300/301 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | hat_gate_after_FF | 22.6 | last meaningful line 0.1 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 12.7 | drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | generate_abstract | 23.6 | last meaningful line 0.0 h ago (70/70 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_TT | 23.6 | last meaningful line -0.0 h ago (97366/97366 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 23.6 | last meaningful line 0.2 h ago (304/305 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_TT | 22.2 | last meaningful line -0.0 h ago (72380/72380 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 23.2 | drt_violations best 0 last 0 rows 30 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 9.9 | last meaningful line 3.7 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2083511_ff_96821 | so_2083511_ff_96821 | signoff | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2083511_tt_96821 | so_2083511_tt_96821 | signoff | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-23980-15475 | 23980 | generate_abstract | 0.7 | last meaningful line 0.3 h ago (82/82 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_13974_ff_63350 | so_13974_ff_63350 | generate_abstract | 0.7 | last meaningful line 0.3 h ago (82/82 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_3980659_ff_97541 | so_3980659_ff_97541 | s2close.queue | 0.9 | last meaningful line 0.6 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_3980659_tt_97541 | so_3980659_tt_97541 | s2close.queue | 0.9 | last meaningful line 0.6 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
