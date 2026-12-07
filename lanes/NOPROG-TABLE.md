# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 214, 'NO-DATA': 27, 'EXCLUDED': 3, 'KEEP': 1, 'PROGRESS': 24, 'PAUSED': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-ot_s81sl_leaf__t38-2850065 | ot_s81sl_leaf__t38 | 3_3_place_gp | 8.4 | overflow best 0.3032 last 0.4903 rows 481 | before-window best 0.3032, window best 0.304 | NO-PROGRESS: overflow best 0.304 vs 0.3032 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-ot_s81_spine_h9r0b1__t1-490786 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 1.0 | grt rounds 3 overflow 5:24842 -> 10:6826 -> 15:2716 | GRT-LABEL: DESIGN-FAIL: overflow 6826 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b2__t1-491356 | ot_s81_spine_h9r0b2__t1 | 5_1_grt | 1.0 | grt rounds 3 overflow 5:23332 -> 10:4520 -> 15:1319 | GRT-LABEL: DESIGN-FAIL: overflow 4520 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1469574 | ot_s81sl_leaf__t56 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:63178 -> 10:34812 | GRT-LABEL: DESIGN-FAIL: overflow 34812 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N_w-3866323 | hd_lep0N_w | 5_2_route | 5.6 | drt_violations best 46910 last 46910 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-4141904 | kv3_hub_Wo | 3_5_place_dp | 7.4 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1604822 | kv3_pc | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1719512 | kv3_pc_v1 | 3_5_place_dp | 8.5 | last meaningful line 2.5 h ago (67/67 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2775126 | kv3_pc_v1 | 3_5_place_dp | 7.9 | last meaningful line 1.0 h ago (67/67 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2846554 | kv3_pc_v1 | 3_5_place_dp | 7.9 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2793595 | kv3_pc_v1 | 3_5_place_dp | 7.9 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_5_place_dp | 7.9 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v3-2926020 | kv3_pc_v3 | 3_5_place_dp | 7.9 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3578917 | ot_s81sl_leaf__t26 | 3_3_place_gp | 5.7 | overflow best 0.3015 last 0.4769 rows 307 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 0.7 | overflow best 0.3071 last 0.5417 rows 47 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-1025346 | ot_s81sl_leaf__t37 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | 5_2_route | 7.9 | drt_violations best 12 last 15 rows 46 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-3316826 | ot_s81sl_leaf__t43 | 5_1_grt | 5.8 | last meaningful line 1.5 h ago (274/1284 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-3884703 | ot_s81sl_leaf__t5 | 3_3_place_gp | 5.6 | overflow best 0.2977 last 0.5287 rows 471 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-4193264 | ot_s81sl_leaf__t59 | 3_3_place_gp | 1.4 | overflow best 0.299 last 0.5147 rows 117 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | abstract_exact | 23.1 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-502470 | ot_s81sl_leaf__t69 | 3_3_place_gp | 1.4 | overflow best 0.3094 last 0.3094 rows 34 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 5.7 | overflow best 0.2971 last 0.5581 rows 339 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4777/4777 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | hold_gate | 1.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.8 | overflow best 0.2989 last 0.2989 rows 44 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1880293 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 8.4 | last meaningful line 3.0 h ago (98/98 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (8884/8884 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 7.9 | last meaningful line 3.3 h ago (70/70 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 11.8 | last meaningful line 1.8 h ago (87/87 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1171575-13143 | 1171575 | 5_1_grt | 1.2 | repair_Remaining best 339213 last 339213 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1219176-16125 | 1219176 | gen_lint_yosys | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 3_5_place_dp | 8.3 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 1.8 | last meaningful line 0.5 h ago (299/300 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | s81disp-t60eco | s81disp-t60eco | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_1399154_pg_22466 | so_1399154_pg_22466 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_1625327_pg_72528 | so_1625327_pg_72528 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2342536_pg_45523 | so_2342536_pg_45523 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_67562_pg_14975 | so_67562_pg_14975 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_67676_pg_50537 | so_67676_pg_50537 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | selrange | 3.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1918585 | dsdv_slice_lepe_nh_mus_C__t1 | 3_1_place_gp_skip_io | 4.2 | overflow best 0.9956 last 0.9956 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | selrange | 4.4 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | 5_2_route | 4.9 | drt_violations best 4922 last 4922 rows 2 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_st_n3_turn-1766901 | hd_st_n3_turn | 5_2_route | 1.9 | drt_violations best 8494 last 8494 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-3048031 | kv3_hg_v1p2 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-2233000 | kv3_hgi_v8 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (285/285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (7918/7918 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (6142/6142 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_2_route | 7.2 | drt_violations best 38415 last 38415 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2644962 | ot_s81sl_leaf__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6981/6981 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (8602/8602 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-802128 | ot_s81sl_leaf__t23 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (8056/8056 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl501e5681-3948884 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1466/1466 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2609128 | ot_s81sl_leaf__t57 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-4124841 | ot_s81sl_leaf__t62 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (277/1282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_1_grt | 5.5 | last meaningful line 0.1 h ago (1376/1401 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (11152/11152 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 3_3_place_gp | 1.8 | overflow best 0.3031 last 0.4166 rows 99 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1604732-3079 | 1604732 | 5_2_route | 2.2 | drt_violations best 57133 last 57133 rows 2 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 3.9 | drt_violations best 112869 last 112869 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-3219983-15305 | 3219983 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3288145-1358 | 3288145 | route | 0.8 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3468790-10516 | 3468790 | route | 0.6 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3982332-21338 | 3982332 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3657744_pg_92948 | so_3657744_pg_92948 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_3858728_short_00ca25563b | so_3858728_short_00ca25563b | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 6_report | 12.5 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-1870791 | cbx_q10 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-415406 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.1 | overflow best 0.3242 last 0.3242 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2993231 | dsdv_slice_c1x_C__t1 | sdc_lint | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-4188697 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.3 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 5.5 | last meaningful line 0.1 h ago (423/423 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-2869302 | kit | sdc_lint | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | 5_1_grt | 1.0 | last meaningful line 0.7 h ago (1268/2311 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-2443772 | ot_s81_spine_h9r1__t1 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (253/254 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-1783311 | ot_s81_spine_h9r2__t1 | 5_2_route | 1.9 | drt_violations best 8394 last 8394 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-2899126 | ot_s81_spine_h9r2__t1 | 5_2_route | 1.9 | drt_violations best 8176 last 8176 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-579519 | ot_s81_spine_h9r2__t1 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (242/243 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-580002 | ot_s81_spine_h9r2__t1 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (241/242 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-436219 | ot_s81sl_leaf__t16 | 3_3_place_gp | 1.0 | overflow best 0.3377 last 0.3377 rows 35 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 1.7 | overflow best 0.3073 last 0.5039 rows 249 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-278212 | ot_s81sl_leaf__t25 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-1003281 | ot_s81sl_leaf__t4 | 3_3_place_gp | 2.0 | overflow best 0.298 last 0.5403 rows 181 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-678632 | ot_s81sl_leaf__t44 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-2002863 | ot_s81sl_leaf__t47 | 3_3_place_gp | 3.3 | overflow best 0.2972 last 0.4012 rows 351 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | 3_3_place_gp | 2.2 | overflow best 0.3131 last 0.5599 rows 223 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3972892 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.4 | overflow best 0.3041 last 0.3788 rows 171 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-4177084 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.3 | overflow best 0.2995 last 0.4919 rows 189 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-1737264 | ot_s81sl_leaf__t68 | 3_3_place_gp | 0.3 | overflow best 0.6254 last 0.6254 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2101296 | ot_s81sl_leaf__t70 | 3_3_place_gp | 3.3 | overflow best 0.2992 last 0.5769 rows 333 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-4089653 | ot_s81sl_leaf__t71 | 3_3_place_gp | 1.3 | overflow best 0.3038 last 0.4851 rows 165 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-3906722 | serdes__t14 | 3_3_place_gp | 1.4 | overflow best 0.954 last 0.9879 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-814744 | svc_hi_dsdv_svc_rs__t1_rs | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 8.2 | last meaningful line 1.0 h ago (1281/2288 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 7.8 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (11939/11939 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1939408-393 | 1939408 | psm | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-381937-4664 | 381937 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | so_249285_pg_877 | so_249285_pg_877 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 6_report | 13.2 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-3925751 | cbn_q00 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-921771 | cbn_q11 | 3_3_place_gp | 0.8 | overflow best 0.484 last 0.4947 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.3 | last meaningful line 0.3 h ago (72/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 4.4 | last meaningful line 0.8 h ago (1283/2293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (72/78 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-952157 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (70/77 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2526540 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.0 h ago (70/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cld01bb4ae-1377604 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (70/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1026685 | col_h9_r2__t1 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (1151/1151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 4_1_cts | 5.6 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-599323 | kv3_hub_Eo | 3_3_place_gp | 1.6 | overflow best 0.5214 last 0.5214 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 5_2_route | 5.6 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_3_place_gp | 1.6 | overflow best 0.7628 last 0.7681 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.1601 last 0.1601 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2671025 | kv3_pc_v1 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.7209 last 0.7209 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-1488223 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.255 last 0.255 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.1834 last 0.1834 rows 43 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-3869464 | ot_s81sl_leaf__t11 | 3_3_place_gp | 1.0 | overflow best 0.3005 last 0.3005 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-2498285 | ot_s81sl_leaf__t21 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5274/5274 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-745568 | ot_s81sl_leaf__t25 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2795109 | ot_s81sl_leaf__t36 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1316055 | ot_s81sl_leaf__t40 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-resume-iop-2909391 | ot_s81sl_leaf__t69-resume-iop | 3_4_place_resized | 0.4 | repair_Remaining best 40956 last 40956 rows 49 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 3.4 | overflow best 0.2977 last 0.6793 rows 283 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3117265 | sle_fe_v2 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2637373 | sle_hc0 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 7.8 | drt_violations best 86134 last 86134 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_2_route | 6.5 | drt_violations best 27515 last 27515 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-1546049-24167 | 1546049 | s2close.queue | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1573056-26994 | 1573056 | s2close.queue | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 2.8 | last meaningful line 0.3 h ago (287/288 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 2.7 | last meaningful line 1.0 h ago (1217/1230 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 3.9 | last meaningful line 3.5 h ago (4/4 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 6.8 | repair_Violations best 24 last 24 rows 21 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | otc-332794-29005 | 332794 | 3_5_place_dp | 6.5 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 6.8 | repair_Violations best 577 last 594 rows 69 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-580789-17279 | 580789 | 3_4_place_resized | 6.4 | last meaningful line 0.1 h ago (399/399 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_909165_short_6ddc63ac66 | so_909165_short_6ddc63ac66 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2817818 | col_h10_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1266/1266 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-3028399 | col_h10_r0_p4__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3728/3728 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2592931 | col_h10_r1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4109/4109 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3184705 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1274594 | col_h9_r2__t1 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3134906 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 4.2 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 1_2_yosys | 4.6 | last meaningful line 0.1 h ago (420/420 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 4.2 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (272/273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (266/1271 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 4.3 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 3.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1717750 | kv3_hgi_v2 | 3_3_place_gp | 1.4 | overflow best 0.1697 last 0.1988 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 2_1_floorplan | 0.7 | last meaningful line 0.1 h ago (1414/1414 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-630890 | kv3_pc | 3_5_place_dp | 5.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 4_1_cts | 6.9 | repair_Violations best 16 last 16 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1616905 | ot_s81_spine_h9r0c__t1 | 6_report | 6.9 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4027797 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (6612/6612 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1695555 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-171417 | ot_s81sl_leaf__t10 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6676/6676 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 7.0 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 5.6 | overflow best 0.3003 last 0.5006 rows 260 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1740282 | ot_s81sl_leaf__t14 | 5_1_grt | 6.8 | last meaningful line 1.3 h ago (279/1289 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 5.2 | overflow best 0.3082 last 0.4401 rows 215 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 5_2_route | 4.8 | drt_violations best 22130 last 22130 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (10755/10755 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3512213 | ot_s81sl_leaf__t29 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (273/1277 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3307287 | ot_s81sl_leaf__t3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1493/1493 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-1922426 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.3 | overflow best 0.2979 last 0.3056 rows 78 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_3_place_gp | 3.1 | overflow best 0.3043 last 0.4573 rows 123 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1242715 | ot_s81sl_leaf__t52 | 3_3_place_gp | 5.1 | overflow best 0.3065 last 0.4028 rows 512 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 3.1 | overflow best 0.2984 last 0.7011 rows 228 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-4038838 | ot_s81sl_leaf__t69 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-resume-iop-3054290 | ot_s81sl_leaf__t69-resume-iop | 3_4_place_resized | 0.5 | repair_Remaining best 88956 last 88956 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1276132 | ot_s81sl_leaf__t7 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6764/6764 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_3_place_gp | 1.7 | overflow best 0.3002 last 0.4339 rows 69 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t9-2597945 | ot_s81sl_leaf__t9 | 5_1_grt | 6.3 | last meaningful line 1.0 h ago (275/1284 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-3073154 | serdes__t16 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.2635 last 0.2635 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 6.5 | drt_violations best 59325 last 59325 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3457449 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 8.6 | last meaningful line 0.3 h ago (97/97 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 4.7 | last meaningful line 0.3 h ago (85/85 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (10052/10052 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.6 | overflow best 0.832 last 0.8363 rows 10 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (8303/8303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3766534-32624 | 3766534 | 5_3_fillcell | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3780635-6235 | 3780635 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_3 | 16.5 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 5.7 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | so_2540687_pg_87139 | so_2540687_pg_87139 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_3008906_pg_15548 | so_3008906_pg_15548 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | colcredit_mergef | colcredit_mergef | route | 0.1 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | colcredit_mergeg | colcredit_mergeg | route | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-899152 | col_h10_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (687/687 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1150923 | col_h10_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-1509079 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1093681 | kv3_pc_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1084061 | kv3_pc_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-186137 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-3981814 | kv3_pc_v1 | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (7191/7191 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4129993 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t11-338571 | ot_s81sl_leaf__t11 | 3_3_place_gp | 0.6 | overflow best 0.6063 last 0.6063 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t24__cl2456157b-238756 | ot_s81sl_leaf__t24 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-965507 | ot_s81sl_leaf__t3 | 5_1_grt | 6.3 | last meaningful line 1.3 h ago (281/1291 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.1 | overflow best 0.2991 last 0.4957 rows 973 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t55-341710 | ot_s81sl_leaf__t55 | 3_3_place_gp | 0.6 | overflow best 0.5977 last 0.6003 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-3405428 | ot_s81sl_leaf__t59 | 3_3_place_gp | 1.2 | overflow best 0.299 last 0.4258 rows 230 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 3_3_place_gp | 0.8 | overflow best 0.3422 last 0.3422 rows 99 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | selrange | 0.0 |  | NO-DATA: empty log |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1350393-10964 | 1350393 | kvsysc.eco | 0.1 | last meaningful line 0.0 h ago (1133/1133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1350609-6066 | 1350609 | kvsysc.eco | 0.1 | last meaningful line 0.0 h ago (1133/1133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1445200-30839 | 1445200 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1450591-11610 | 1450591 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1490825-18058 | 1490825 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1512739-22686 | 1512739 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1516537-10667 | 1516537 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1517018-9250 | 1517018 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1523336-29293 | 1523336 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1526143-4642 | 1526143 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1528516-489 | 1528516 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1529355-30719 | 1529355 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1532988-28666 | 1532988 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1535511-9895 | 1535511 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-959540-24294 | 959540 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_603587_pg_57420 | so_603587_pg_57420 | pg_check | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-185463 | serdes__t15 | 1_2_yosys | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-250059 | serdes__t4 | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-168059 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1823445 | ot_s81sl_leaf__t34 | 3_3_place_gp | 8.4 | overflow best 0.3017 last 0.303 rows 367 | before-window best 0.5754, window best 0.3017 | PROGRESS: overflow improved 47.6 % in window |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-963193 | ot_s81sl_leaf__t39 | 3_3_place_gp | 8.9 | overflow best 0.2974 last 0.4505 rows 408 | before-window best 0.4345, window best 0.2974 | PROGRESS: overflow improved 31.6 % in window |  |
| epyc10 | dpkit-serdes__t15__cla2127225-3329560 | serdes__t15 | 3_5_place_dp | 7.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 9.0 | LEC last write 0.1 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 41.5 | drt_violations best 6 last 6 rows 46 | before-window best 6869, window best 6 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 13.1 | drt_violations best 140936 last 140936 rows 1 | before-window best 140936, window best 140936 | PROGRESS: drt_violations: active iteration at 73933 < best completed total 140936 (in-iter |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 17.5 | drt_violations best 1018 last 1018 rows 4 | before-window best 143049, window best 1018 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (7314/7314 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 7.1 | last meaningful line 0.3 h ago (9262/9262 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-2539318-21371 | 2539318 | 3_3_place_gp | 1.2 | overflow best 0 last 0.0684 rows 205 | PROGRESS: overflow reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3811365 | col_h9_r2__t1 | 5_1_grt | 1.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3961228 | col_h9_r2__t1 | 5_1_grt | 1.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 23.0 | drt_violations best 6723 last 6723 rows 2 | before-window best 54750, window best 6723 | PROGRESS: drt_violations improved 87.7 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 9.7 | overflow best 0.2952 last 0.3819 rows 291 | before-window best 0.3047, window best 0.2952 | PROGRESS: overflow improved 3.1 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 9.9 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc8 | otc-2183135-19206 | 2183135 | rotation-route | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 33.2 | drt_violations best 901 last 7486 rows 18 | before-window best 1998, window best 901 | PROGRESS: drt_violations improved 54.9 % in window |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2815499 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 8.8 | last meaningful line 0.0 h ago (974/974 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2920508 | ot_s81sl_leaf__t74 | abstract_exact | 8.3 | last meaningful line 0.5 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 4_1_cts | 2.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 8.5 | overflow best 0.2983 last 0.4739 rows 403 | before-window best 0.663, window best 0.2983 | PROGRESS: overflow improved 55.0 % in window |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-3375004 | sle_sc_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.0995 last 0.0995 rows 53 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2939434-19602 | 2939434 | route | 1.1 | last meaningful line 0.0 h ago (419/419 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-native59-3329889 | native59 | postcts_gate_FF | 21.4 | last meaningful line 0.7 h ago (56864/56864 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_TT | 22.4 | last meaningful line 0.5 h ago (14875/14875 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 23.1 | last meaningful line 0.2 h ago (292/293 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 21.6 | last meaningful line 0.1 h ago (1964/1964 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 11.7 | drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 22.6 | drt_violations best 44 last 44 rows 9 | before-window best 94373, window best 44 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_TT | 22.6 | last meaningful line 0.5 h ago (2044/2044 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 22.6 | last meaningful line 0.7 h ago (300/301 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_TT | 21.2 | last meaningful line 0.3 h ago (1278/1278 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 22.2 | drt_violations best 1472 last 1472 rows 5 | before-window best 67157, window best 1472 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 8.9 | last meaningful line 2.7 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2083511_ff_96821 | so_2083511_ff_96821 | signoff | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2083511_tt_96821 | so_2083511_tt_96821 | signoff | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
