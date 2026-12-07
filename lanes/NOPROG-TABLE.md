# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 203, 'NO-DATA': 19, 'KEEP': 3, 'EXCLUDED': 3, 'PROGRESS': 12, 'END-EARLY': 1, 'PAUSED': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 14.9 | drt_violations best 1008 last 1008 rows 9 | before-window best 140936, window best 1008 | R5 iteration 5 report: 1176 of | DRT-BOX-STALL: iteration 5 report: 1176 of 1176 markers inside one 100 um box at x1250 y850 (>  | REPORTED (cancel next pass) |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 11.2 | overflow best 0.2952 last 0.3143 rows 366 | before-window best 0.2952, window best 0.2984 | NO-PROGRESS: overflow best 0.2984 vs 0.2952 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (SVC-ARRIVAL decides; ne |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:3693 -> 10:1018 | GRT-LABEL: DESIGN-FAIL: overflow 1018 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 5.9 | grt rounds 3 overflow 5:59002 -> 10:1233 -> 15:577 | GRT-LABEL: DESIGN-FAIL: overflow 1233 at round 10 > 1000 |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-2101769 | ot_s81sl_leaf__t3 | 5_1_grt | 1.1 | grt rounds 2 overflow 5:33542 -> 10:23674 | GRT-LABEL: DESIGN-FAIL: overflow 23674 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1604822 | kv3_pc | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (5200/5200 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_5_place_dp | 9.6 | last meaningful line 1.8 h ago (78/78 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t11-665990 | ot_s81sl_leaf__t11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t14-1078148 | ot_s81sl_leaf__t14 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-72201 | ot_s81sl_leaf__t26 | 3_3_place_gp | 0.7 | overflow best 0.309 last 0.3679 rows 78 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.5 | overflow best 0.3029 last 0.6097 rows 414 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_3_place_gp | 0.7 | overflow best 0.3161 last 0.4575 rows 76 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t41-495352 | ot_s81sl_leaf__t41 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-4193264 | ot_s81sl_leaf__t59 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (5962/5962 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1066147 | ot_s81sl_leaf__t62 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t66-323796 | ot_s81sl_leaf__t66 | 3_3_place_gp | 0.5 | overflow best 0.5798 last 0.5798 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 5_2_route | 2.9 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (1711/1750 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.5 | last meaningful line 0.8 h ago (81/81 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (9531/9531 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 9.6 | last meaningful line 5.0 h ago (70/70 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1509/1509 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1171575-13143 | 1171575 | 5_1_grt | 2.9 | grt_hold_TNS best 173243 last 173243 rows 7 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 10.1 | repair_Violations best 61 last 92 rows 32 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3516-4492 | 3516 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-40540-8048 | 40540 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 3.6 | drt_violations best 197382 last 197382 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-462541-707 | 462541 | pg | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | s81disp-eco-t42b | s81disp-eco-t42b | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | s81disp-eco-t60b | s81disp-eco-t60b | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_373773_pg_40006 | so_373773_pg_40006 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_3946557_pg_72679 | so_3946557_pg_72679 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_672160_pg_85063 | so_672160_pg_85063 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-1132253 | cbn_q00 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8826 last 0.8838 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-1333534 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-293716 | gunit__t1 | 3_5_place_dp | 1.1 | last meaningful line 0.5 h ago (51/51 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-3048031 | kv3_hg_v1p2 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (6899/6899 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 1.7 | last meaningful line 0.3 h ago (8644/8644 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-845390 | kv3_pc_v1 | 2_1_floorplan | 0.6 | repair_Viol best 8515 last 8515 rows 1140 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (212/215 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 5_2_route | 4.1 | last meaningful line 0.0 h ago (1265/1265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_2_route | 8.7 | drt_violations best 4007 last 4007 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2644962 | ot_s81sl_leaf__t1 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (8683/8684 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 5_1_grt | 4.2 | last meaningful line 0.5 h ago (279/1285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-632660 | ot_s81sl_leaf__t34 | 3_3_place_gp | 0.8 | overflow best 0.3022 last 0.5717 rows 88 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-711086 | ot_s81sl_leaf__t38 | 3_3_place_gp | 0.7 | overflow best 0.3018 last 0.5698 rows 57 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl501e5681-804589 | ot_s81sl_leaf__t54 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (4892/4892 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2609128 | ot_s81sl_leaf__t57 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (7908/7908 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-227175 | ot_s81sl_leaf__t6 | 3_3_place_gp | 1.1 | overflow best 0.3015 last 0.5851 rows 113 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 7.1 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (11320/11320 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 5_1_grt | 8.2 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1111714 | sle_sc_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5733/5733 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 3_5_place_dp | 3.3 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.1 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1604732-3079 | 1604732 | 5_2_route | 3.7 | drt_violations best 10227 last 10227 rows 5 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-165662-25270 | 165662 | s2close.queue | 1.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 2.7 | repair_Violations best 8 last 8 rows 20 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2539318-21371 | 2539318 | 3_5_place_dp | 2.7 | last meaningful line 1.0 h ago (71/71 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 5.4 | drt_violations best 19377 last 19377 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-2939434-19602 | 2939434 | route | 2.6 | last meaningful line 0.0 h ago (493/493 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-3288145-1358 | 3288145 | route | 2.3 | last meaningful line 0.1 h ago (498/498 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | so_1372327_short_07b2d4f719 | so_1372327_short_07b2d4f719 | stage1 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_262093_short_472425ca5b | so_262093_short_472425ca5b | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_614735_pg_66439 | so_614735_pg_66439 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-1870791 | cbx_q10 | 5_2_route | 1.7 | drt_violations best 25760 last 25760 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-4188697 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 2.8 | last meaningful line 0.3 h ago (71/71 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | generate_abstract | 24.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-2869302 | kit | selrange | 3.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | 5_2_route | 2.5 | drt_violations best 42365 last 42365 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 5_2_route | 3.0 | last meaningful line 0.0 h ago (269/270 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 3.2 | overflow best 0.2982 last 0.5193 rows 627 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-188977 | ot_s81sl_leaf__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-678632 | ot_s81sl_leaf__t44 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (271/1277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-4081999 | ot_s81sl_leaf__t47 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | 3_3_place_gp | 3.7 | overflow best 0.2979 last 0.5241 rows 429 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-3315425 | ot_s81sl_leaf__t54 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4161/4161 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-1737264 | ot_s81sl_leaf__t68 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-4089653 | ot_s81sl_leaf__t71 | 3_3_place_gp | 2.8 | overflow best 0.2977 last 0.474 rows 520 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-197468 | serdes__t14 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 24.6 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 9.7 | last meaningful line 2.5 h ago (1281/2291 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 9.3 | last meaningful line 3.5 h ago (86/86 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (12541/12541 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 6_report | 23.7 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-156248-24343 | 156248 | pg | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-381937-4664 | 381937 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2083511_pg_96821 | so_2083511_pg_96821 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3519333_pg_51506 | so_3519333_pg_51506 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3678185_short_36d9509773 | so_3678185_short_36d9509773 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3910248_pg_20606 | so_3910248_pg_20606 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_85505_ff_19957 | so_85505_ff_19957 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_85505_tt_19957 | so_85505_tt_19957 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles_tiles_plan | tiles_head14_tiles_tiles_plan | plan | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (6252/6252 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (12600/12600 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2415756 | cbn_q00 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (12600/12600 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (1283/1285 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (1267/1267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 4_1_cts | 7.1 | last meaningful line 0.0 h ago (8856/8856 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-599323 | kv3_hub_Eo | 3_5_place_dp | 3.1 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 5_2_route | 7.1 | drt_violations best 30846 last 30846 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (376/376 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2671025 | kv3_pc_v1 | 3_3_place_gp | 2.0 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_4_place_resized | 2.9 | last meaningful line 0.2 h ago (390/390 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-1488223 | kv3_pc_v1 | 3_3_place_gp | 2.2 | overflow best 0.4836 last 0.4836 rows 30 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-285950 | ot_s81sl_leaf__t11-stage1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-2498285 | ot_s81sl_leaf__t21 | 5_1_grt | 2.8 | last meaningful line 0.7 h ago (275/1285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-745568 | ot_s81sl_leaf__t25 | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (267/1272 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2795109 | ot_s81sl_leaf__t36 | 3_3_place_gp | 2.0 | overflow best 0.2988 last 0.3665 rows 290 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 4.9 | overflow best 0.2977 last 0.744 rows 490 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (9690/9690 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1480338 | sle_fe_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 9.3 | drt_violations best 6721 last 6721 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | generate_abstract | 8.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1546049-24167 | 1546049 | s2close.queue | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 4.3 | drt_violations best 13 last 13 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 4.2 | last meaningful line 2.5 h ago (1217/1250 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 5.4 | last meaningful line 5.0 h ago (4/4 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | otc-2623111-30894 | 2623111 | pg | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-277911-14045 | 277911 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-284340-10662 | 284340 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 8.3 | repair_Violations best 36 last 44 rows 15 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-332794-29005 | 332794 | 3_5_place_dp | 8.0 | last meaningful line 1.5 h ago (72/72 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 8.3 | repair_Violations best 582 last 590 rows 77 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-3412825-25791 | 3412825 | psm | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-342304-32302 | 342304 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3954800-27336 | 3954800 | short.client | 1.0 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-580789-17279 | 580789 | 3_5_place_dp | 7.9 | last meaningful line 1.3 h ago (70/70 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_722594_pg_77651 | so_722594_pg_77651 | pg_check | 0.3 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1274594 | col_h9_r2__t1 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 6.1 | overflow best 0.2608 last 0.2608 rows 70 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 5.7 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 4.7 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 5.8 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1477059 | kv3_hgi_v2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 2_1_floorplan | 1.8 | last meaningful line 1.0 h ago (1426/1426 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 3_1_place_gp_skip_io | 2.2 | overflow best 0.2901 last 0.2901 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 5_1_grt | 8.4 | last meaningful line 0.2 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4027797 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-171417 | ot_s81sl_leaf__t10 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 8.5 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 6.7 | overflow best 0.3006 last 0.6727 rows 370 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | abstract_exact | 6.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (277/279 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3307287 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.8 | overflow best 0.3137 last 0.4889 rows 60 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (270/272 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_3_place_gp | 4.6 | overflow best 0.2992 last 0.2992 rows 379 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 5_1_grt | 6.4 | last meaningful line 0.8 h ago (278/1286 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 4.6 | overflow best 0.2933 last 0.7648 rows 512 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1276132 | ot_s81sl_leaf__t7 | 5_1_grt | 3.0 | last meaningful line 0.3 h ago (276/1282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_3_place_gp | 3.2 | overflow best 0.3002 last 0.4879 rows 201 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1389570 | ot_s81sl_leaf__t74 | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 6_report | 8.0 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3457449 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.935 last 0.95 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 10.1 | last meaningful line 1.8 h ago (97/97 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 6.2 | last meaningful line 1.8 h ago (85/85 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (10608/10608 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 9.1 | overflow best 0.3267 last 0.5524 rows 49 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 8.4 | repair_Violations best 33 last 52 rows 37 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | shorts | 18.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-809641-2001 | 809641 | stage1 | 0.6 | last meaningful line 0.4 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-983636-1539 | 983636 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_1164788_pg_40267 | so_1164788_pg_40267 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_160215_pg_25347 | so_160215_pg_25347 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_3844931_pg_4658 | so_3844931_pg_4658 | s2close.queue | 1.2 | last meaningful line 0.7 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_3942172_pg_8938 | so_3942172_pg_8938 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8b2213035--3670796 | ap-render-dpkit-kv3_pc_v1 | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (7683/7683 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | colcredit_mergeg | colcredit_mergeg | route | 1.1 | last meaningful line 0.8 h ago (298/298 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (6549/6549 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3449281 | cbn_q11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3955/3955 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2771999 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.4298 last 0.4298 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1160/1160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (11796/11796 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | sdc_lint | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-2614939 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (54/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2660150 | kv3_pc_v1 | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1343/1343 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2667653 | kv3_pc_v1 | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1343/1343 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1093681 | kv3_pc_v1 | 4_1_cts | 1.7 | last meaningful line 0.3 h ago (6752/6752 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2667953 | kv3_pc_v1 | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1343/1343 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1084061 | kv3_pc_v1 | 4_1_cts | 1.7 | last meaningful line 0.3 h ago (7554/7554 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-186137 | kv3_pc_v1 | 3_3_place_gp | 2.2 | overflow best 0.2043 last 0.2043 rows 40 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-3981814 | kv3_pc_v1 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (7683/7683 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4129993 | kv3_pc_v1 | 3_3_place_gp | 2.3 | overflow best 0.0979 last 0.0979 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-2596951 | kv3_pc_v3 | 2_1_floorplan | 0.9 | repair_Viol best 8506 last 8506 rows 1071 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t42-2522329 | ot_s81sl_leaf__t42 | 3_3_place_gp | 0.9 | overflow best 0.3013 last 0.4146 rows 110 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t43-2426370 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.9 | overflow best 0.3082 last 0.3082 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t5-2859617 | ot_s81sl_leaf__t5 | 3_3_place_gp | 0.7 | overflow best 0.3174 last 0.3174 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 3_3_place_gp | 1.2 | overflow best 0.3053 last 0.5864 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t55-341710 | ot_s81sl_leaf__t55 | 3_3_place_gp | 2.1 | overflow best 0.3016 last 0.5862 rows 292 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t56-2385001 | ot_s81sl_leaf__t56 | 3_3_place_gp | 1.0 | overflow best 0.4123 last 0.4123 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-2990881 | ot_s81sl_leaf__t59 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-3092597 | ot_s81sl_leaf__t67 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t74-2114237 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.1 | last meaningful line 0.8 h ago (129/129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 3_3_place_gp | 1.5 | overflow best 0.228 last 0.8924 rows 52 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-sle_hc0__cl05696ed1-2274419 | sle_hc0 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (8851/8851 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2922545 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.7 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-2628462-18182 | 2628462 | kvsysc.eco | 0.8 | last meaningful line 0.1 h ago (1271/1271 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2628502-11380 | 2628502 | kvsysc.eco | 0.8 | last meaningful line 0.1 h ago (1271/1271 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-959540-24294 | 959540 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8b2213035--3617100 | ppr-dpkit-kv3_pc_v1 | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (7683/7683 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_603587_pg_57420 | so_603587_pg_57420 | pg_check | 1.5 | last meaningful line 0.7 h ago (2017/2017 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-stage1-3782331 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 1.1 |  | KEEP: dpkit-ot_s81sl_leaf__t69-stage1-3782331	FLEET 12-07 R15: duplicate leaf arm held |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-place-direct-966787 | ot_s81sl_leaf__t11-place-direct | 3_5_place_dp | 0.8 |  | KEEP: dpkit-ot_s81sl_leaf__t11-place-direct-966787	FLEET 12-07 R15: duplicate leaf arm |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-185463 | serdes__t15 | 3_3_place_gp | 1.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-250059 | serdes__t4 | 3_3_place_gp | 1.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-stage1-328115 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 1.0 |  | KEEP: dpkit-ot_s81sl_leaf__t69-stage1-328115	FLEET 12-07 R15: duplicate leaf arm held  |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 7.4 | overflow best 0.2971 last 0.4012 rows 659 | before-window best 0.5521, window best 0.2971 | PROGRESS: overflow improved 46.2 % in window |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 10.7 | LEC last write 0.0 h ago | PROGRESS: LEC still writing |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 8.6 | last meaningful line 0.5 h ago (9342/9342 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.8 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 11.4 | LEC last write 0.4 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 34.7 | drt_violations best 539 last 539 rows 20 | before-window best 1413, window best 539 | PROGRESS: drt_violations improved 61.9 % in window |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 10.3 | last meaningful line 0.0 h ago (1078/1078 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 7.2 | drt_violations best 44518 last 44518 rows 2 | before-window best 195033, window best 44518 | PROGRESS: drt_violations improved 77.2 % in window |  |
| intel2 | dpkit-ot_s81sl_leaf__t24__cl2456157b-238756 | ot_s81sl_leaf__t24 | 5_1_grt | 2.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 7.6 | overflow best 0.2991 last 0.3023 rows 1219 | before-window best 0.3138, window best 0.2991 | PROGRESS: overflow improved 4.7 % in window |  |
| intel2 | dpkit-serdes__t15__cla2127225-1757923 | serdes__t15 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t2-1643707 | serdes__t2 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 43.2 | drt_violations best 6 last 6 rows 49 | before-window best 3316, window best 6 | END-EARLY: flat low plateau at 6 violations: route ends after the running iteration, ECO ne |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_2_route | 22.9 | last meaningful line 0.1 h ago (272/273 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_FF | 23.9 | last meaningful line 0.0 h ago (1878/1878 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | postcts_gate_TT | 23.1 | last meaningful line 0.1 h ago (882/882 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 13.2 | drt_violations best 9340 last 9340 rows 2 | before-window best 88095, window best 9340 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | abstract_exact | 24.1 | last meaningful line 0.1 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_FF | 24.1 | last meaningful line 0.1 h ago (942/942 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 24.1 | last meaningful line 0.1 h ago (310/311 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_FF | 22.7 | last meaningful line 0.1 h ago (582/582 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 10.4 | last meaningful line 4.2 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-23980-15475 | 23980 | generate_abstract | 1.2 | last meaningful line 0.8 h ago (82/82 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
