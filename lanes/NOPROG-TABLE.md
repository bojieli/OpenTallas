# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 4, 'YOUNG': 205, 'NO-DATA': 25, 'EXCLUDED': 3, 'PROGRESS': 18, 'END-EARLY': 1, 'PAUSED': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_leaf__t39-963193 | ot_s81sl_leaf__t39 | 3_3_place_gp | 9.4 | overflow best 0.2974 last 0.5506 rows 480 | before-window best 0.2974, window best 0.3027 | NO-PROGRESS: overflow best 0.3027 vs 0.2974 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-ot_s81_spine_h9r0b1__t1-490786 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 1.5 | grt rounds 3 overflow 5:24842 -> 10:6826 -> 15:2716 | GRT-LABEL: DESIGN-FAIL: overflow 6826 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:59002 -> 10:1233 | GRT-LABEL: DESIGN-FAIL: overflow 1233 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1740282 | ot_s81sl_leaf__t14 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:25397 -> 10:17591 | GRT-LABEL: DESIGN-FAIL: overflow 17591 at round 10 > 1000 |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-2101769 | ot_s81sl_leaf__t3 | 5_1_grt | 0.1 | grt rounds 2 overflow 5:33542 -> 10:23674 | GRT-LABEL: DESIGN-FAIL: overflow 23674 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N_w-3866323 | hd_lep0N_w | 5_2_route | 6.1 | drt_violations best 5981 last 5981 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-4141904 | kv3_hub_Wo | 3_5_place_dp | 7.9 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (4923/4924 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1604822 | kv3_pc | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2775126 | kv3_pc_v1 | 3_5_place_dp | 8.4 | last meaningful line 1.5 h ago (67/67 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2846554 | kv3_pc_v1 | 3_5_place_dp | 8.4 | last meaningful line 0.5 h ago (67/67 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2793595 | kv3_pc_v1 | 3_5_place_dp | 8.4 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_5_place_dp | 8.4 | last meaningful line 0.5 h ago (78/78 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3578917 | ot_s81sl_leaf__t26 | 3_3_place_gp | 6.2 | overflow best 0.3015 last 0.4737 rows 384 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.2 | overflow best 0.3044 last 0.5759 rows 148 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-1025346 | ot_s81sl_leaf__t37 | 5_1_grt | 1.7 | last meaningful line 0.2 h ago (271/1275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | 6_report | 8.4 | last meaningful line 0.1 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-3884703 | ot_s81sl_leaf__t5 | 3_3_place_gp | 6.1 | overflow best 0.2116 last 0.2269 rows 569 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-4193264 | ot_s81sl_leaf__t59 | 3_3_place_gp | 1.9 | overflow best 0.299 last 0.4495 rows 213 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | abstract_exact | 23.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-502470 | ot_s81sl_leaf__t69 | 3_5_place_dp | 1.9 | last meaningful line 0.2 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 6.2 | overflow best 0.2971 last 0.568 rows 423 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5077/5077 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.3 | repair_Remaining best 218447 last 218447 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1880293 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 8.9 | last meaningful line 3.5 h ago (98/98 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (9326/9326 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 8.4 | last meaningful line 3.8 h ago (70/70 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 12.3 | last meaningful line 2.3 h ago (87/87 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-1171575-13143 | 1171575 | 5_1_grt | 1.7 | grt_hold_TNS best 189143 last 189143 rows 2 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-1219176-16125 | 1219176 | gen_lint_yosys | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 8.8 | repair_Violations best 44 last 79 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 2.3 | drt_violations best 197382 last 197382 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | s81disp-t60eco | s81disp-t60eco | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1399154_pg_22466 | so_1399154_pg_22466 | abstract_exact | 1.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_1625327_pg_72528 | so_1625327_pg_72528 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2342536_pg_45523 | so_2342536_pg_45523 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_3097126_pg_91846 | so_3097126_pg_91846 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_67562_pg_14975 | so_67562_pg_14975 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | so_67676_pg_50537 | so_67676_pg_50537 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-bk_sel__t2-238259 | bk_sel__t2 | 2_1_floorplan | 0.1 | repair_Viol best 284 last 284 rows 248 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | selrange | 3.6 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | 6_report | 5.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-gunit__t1-293716 | gunit__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_st_n3_turn-1766901 | hd_st_n3_turn | generate_abstract | 2.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-3048031 | kv3_hg_v1p2 | 3_4_place_resized | 1.5 | repair_Remaining best 227174 last 227174 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8235/8235 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (8228/8228 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (6452/6452 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_2_route | 7.7 | drt_violations best 38415 last 38415 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2644962 | ot_s81sl_leaf__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8403/8403 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-802128 | ot_s81sl_leaf__t23 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl501e5681-3948884 | ot_s81sl_leaf__t54 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2609128 | ot_s81sl_leaf__t57 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6058/6058 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-227175 | ot_s81sl_leaf__t6 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-4124841 | ot_s81sl_leaf__t62 | 5_1_grt | 5.8 | last meaningful line 0.7 h ago (277/1286 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (11225/11225 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-3375004 | sle_sc_v1 | 3_3_place_gp | 1.2 | overflow best 0.1482 last 0.1852 rows 37 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 3_3_place_gp | 2.3 | overflow best 0.3016 last 0.5736 rows 151 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-125080-7601 | 125080 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1604732-3079 | 1604732 | 5_2_route | 2.7 | drt_violations best 48545 last 48545 rows 3 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 1.7 | repair_Violations best 16 last 38 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | otc-2539318-21371 | 2539318 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 4.4 | drt_violations best 112869 last 112869 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-3288145-1358 | 3288145 | route | 1.3 | last meaningful line 0.1 h ago (443/443 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3468790-10516 | 3468790 | route | 1.1 | last meaningful line 0.0 h ago (540/540 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3982332-21338 | 3982332 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_3858728_pg_34891 | so_3858728_pg_34891 | pg_check | 0.4 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-ot-s81sl-leaf--t54--cl706d9749-dump-2965545 | ot-s81sl-leaf--t54--cl706d9749-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | abstract_exact | 13.0 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-1870791 | cbx_q10 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (266/267 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3811365 | col_h9_r2__t1 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (1273/1274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3961228 | col_h9_r2__t1 | 5_2_route | 1.9 | last meaningful line 0.1 h ago (1272/1272 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2993231 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-4188697 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.8 | overflow best 0.6111 last 0.7144 rows 46 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 1.7 | overflow best 0.6787 last 0.7423 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 6.0 | overflow best 0.8394 last 0.8601 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kit-2869302 | kit | selrange | 2.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | 5_2_route | 1.5 | last meaningful line 0.0 h ago (1265/1265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-2443772 | ot_s81_spine_h9r1__t1 | 5_2_route | 2.5 | drt_violations best 12508 last 12508 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-579519 | ot_s81_spine_h9r2__t1 | 5_2_route | 1.5 | drt_violations best 9343 last 9343 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-580002 | ot_s81_spine_h9r2__t1 | 5_2_route | 1.5 | drt_violations best 9133 last 9133 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (269/1274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-436219 | ot_s81sl_leaf__t16 | 3_3_place_gp | 1.5 | overflow best 0.2989 last 0.5888 rows 126 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 2.2 | overflow best 0.2987 last 0.5505 rows 372 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-278212 | ot_s81sl_leaf__t25 | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (270/1276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-1003281 | ot_s81sl_leaf__t4 | 3_3_place_gp | 2.5 | overflow best 0.298 last 0.2994 rows 285 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-678632 | ot_s81sl_leaf__t44 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6230/6230 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-2002863 | ot_s81sl_leaf__t47 | 3_3_place_gp | 3.8 | overflow best 0.2894 last 0.3026 rows 430 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | 3_3_place_gp | 2.7 | overflow best 0.3131 last 0.4262 rows 286 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3972892 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.9 | overflow best 0.2966 last 0.5128 rows 265 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-1737264 | ot_s81sl_leaf__t68 | 3_3_place_gp | 0.8 | overflow best 0.3079 last 0.5959 rows 101 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2101296 | ot_s81sl_leaf__t70 | 3_3_place_gp | 3.8 | overflow best 0.2992 last 0.5226 rows 416 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-4089653 | ot_s81sl_leaf__t71 | 3_3_place_gp | 1.8 | overflow best 0.3026 last 0.4657 rows 274 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-3906722 | serdes__t14 | 3_3_place_gp | 1.9 | overflow best 0.1966 last 0.1968 rows 119 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_1_grt | 5.8 | last meaningful line 0.2 h ago (166/166 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 8.7 | last meaningful line 1.5 h ago (1281/2289 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 8.3 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (12417/12417 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2513495-11731 | 2513495 | psm | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-381937-4664 | 381937 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | so_249285_pg_877 | so_249285_pg_877 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | so_2835218_pg_92644 | so_2835218_pg_92644 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2873392_short_7b169cb9bd | so_2873392_short_7b169cb9bd | stage1 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (5747/5747 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | generate_abstract | 13.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (11396/11396 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2415756 | cbn_q00 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (11396/11396 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-921771 | cbn_q11 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.8 | last meaningful line 0.8 h ago (72/80 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_1_grt | 2.1 | last meaningful line -0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1026685 | col_h9_r2__t1 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (1275/1276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (364/364 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-599323 | kv3_hub_Eo | 3_3_place_gp | 2.1 | overflow best 0.097 last 0.097 rows 134 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 5_2_route | 6.1 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_3_place_gp | 2.1 | overflow best 0.0999 last 0.0999 rows 46 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_3_place_gp | 2.1 | overflow best 0.6544 last 0.6544 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2671025 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8332 last 0.9055 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_3_place_gp | 1.9 | overflow best 0.7691 last 0.7722 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-1488223 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.8294 last 0.898 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_3_place_gp | 2.1 | overflow best 0.6947 last 0.6947 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_3_place_gp | 2.1 | overflow best 0.6641 last 0.6641 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-3869464 | ot_s81sl_leaf__t11 | 3_3_place_gp | 1.5 | overflow best 0.3005 last 0.3816 rows 123 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-2498285 | ot_s81sl_leaf__t21 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-745568 | ot_s81sl_leaf__t25 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2795109 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.0 | overflow best 0.3202 last 0.5688 rows 54 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1316055 | ot_s81sl_leaf__t40 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (268/1272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-resume-iop-2909391 | ot_s81sl_leaf__t69-resume-iop | 3_5_place_dp | 0.9 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 3.9 | overflow best 0.2977 last 0.5591 rows 358 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3117265 | sle_fe_v2 | 3_5_place_dp | 1.7 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 8.3 | drt_violations best 86134 last 86134 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_2_route | 7.0 | drt_violations best 27515 last 27515 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1546049-24167 | 1546049 | s2close.queue | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1573056-26994 | 1573056 | s2close.queue | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 3.3 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 3.2 | last meaningful line 1.5 h ago (1217/1238 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 4.4 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 7.3 | repair_Violations best 13 last 24 rows 14 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | otc-332794-29005 | 332794 | 3_5_place_dp | 7.0 | last meaningful line 0.5 h ago (72/72 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 7.3 | repair_Violations best 586 last 593 rows 13 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-580789-17279 | 580789 | 3_5_place_dp | 6.9 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_909165_pg_89278 | so_909165_pg_89278 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1274594 | col_h9_r2__t1 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (1152/1152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3134906 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 4.7 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 5.1 | overflow best 0.7696 last 0.7696 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 4.7 | last meaningful line 0.8 h ago (130/130 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 3.7 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 3.2 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1717750 | kv3_hgi_v2 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1426/1426 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (1414/1414 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 4_2_tapbal_grt | 7.4 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1616905 | ot_s81_spine_h9r0c__t1 | abstract_exact | 7.4 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4027797 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (6756/6756 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-171417 | ot_s81sl_leaf__t10 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (6848/6848 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 7.5 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 6.1 | overflow best 0.2976 last 0.4673 rows 307 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 5.7 | overflow best 0.3082 last 0.4316 rows 262 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 5_2_route | 5.3 | drt_violations best 3515 last 3515 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3512213 | ot_s81sl_leaf__t29 | 5_1_grt | 4.6 | last meaningful line 0.7 h ago (273/1282 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3307287 | ot_s81sl_leaf__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7107 last 0.7107 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (3667/3668 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-1922426 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.8 | overflow best 0.2979 last 0.3624 rows 195 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_3_place_gp | 3.6 | overflow best 0.3043 last 0.4749 rows 204 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 5_1_grt | 5.4 | last meaningful line 0.2 h ago (169/169 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 3.6 | overflow best 0.2984 last 0.73 rows 324 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-4038838 | ot_s81sl_leaf__t69 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (269/1274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-resume-iop-3054290 | ot_s81sl_leaf__t69-resume-iop | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1276132 | ot_s81sl_leaf__t7 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6929/6929 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_3_place_gp | 2.2 | overflow best 0.3002 last 0.5606 rows 106 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-3073154 | serdes__t16 | 3_3_place_gp | 3.3 | overflow best 0.4214 last 0.4214 rows 84 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 7.0 | drt_violations best 59325 last 59325 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3457449 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.7 | repair_Viol best 4030 last 4030 rows 574 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 9.1 | last meaningful line 0.8 h ago (97/97 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 5.2 | last meaningful line 0.8 h ago (85/85 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (10492/10492 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 8.1 | overflow best 0.6368 last 0.6368 rows 29 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-13405-32628 | 13405 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-15855-2859 | 15855 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 7.4 | repair_Violations best 40 last 40 rows 44 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | otc-23980-15475 | 23980 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_3 | 17.0 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 6.2 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | so_13974_ff_63350 | so_13974_ff_63350 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_13974_tt_63350 | so_13974_tt_63350 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_160215_short_4380ede852 | so_160215_short_4380ede852 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2540687_pg_87139 | so_2540687_pg_87139 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3844931_pg_4658 | so_3844931_pg_4658 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3942172_ff_8938 | so_3942172_ff_8938 | generate_abstract | 0.4 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3942172_tt_8938 | so_3942172_tt_8938 | generate_abstract | 0.4 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3942696_pg_9359 | so_3942696_pg_9359 | abstract_exact | 0.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | colcredit_mergeg | colcredit_mergeg | route | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1093681 | kv3_pc_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1084061 | kv3_pc_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-186137 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.231 last 0.231 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-3981814 | kv3_pc_v1 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (7596/7597 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4129993 | kv3_pc_v1 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t11-338571 | ot_s81sl_leaf__t11 | 3_3_place_gp | 1.1 | overflow best 0.3003 last 0.4462 rows 113 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t24__cl2456157b-238756 | ot_s81sl_leaf__t24 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6322/6322 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1199/1199 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t55-341710 | ot_s81sl_leaf__t55 | 3_3_place_gp | 1.1 | overflow best 0.3122 last 0.6335 rows 111 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t74-2114237 | ot_s81sl_leaf__t74 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-1757923 | serdes__t15 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2456 last 0.2456 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-sle_hc0__cl05696ed1-2274419 | sle_hc0 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1350393-10964 | 1350393 | colh9.eco | 0.6 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2279016-9553 | 2279016 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2301156-19378 | 2301156 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2302463-104 | 2302463 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2312740-351 | 2312740 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2312949-27039 | 2312949 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2321451-22512 | 2321451 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2327228-4535 | 2327228 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2328283-16007 | 2328283 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-959540-24294 | 959540 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_603587_pg_57420 | so_603587_pg_57420 | pg_check | 0.5 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-185463 | serdes__t15 | 2_4_floorplan_pdn | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-250059 | serdes__t4 | 2_4_floorplan_pdn | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1823445 | ot_s81sl_leaf__t34 | 3_3_place_gp | 8.9 | overflow best 0.3 last 0.5692 rows 434 | before-window best 0.3563, window best 0.3 | PROGRESS: overflow improved 15.8 % in window |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 9.5 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 13.6 | drt_violations best 140936 last 140936 rows 1 | before-window best 140936, window best 140936 | PROGRESS: drt_violations: active iteration at 42310 < best completed total 140936 (in-iter |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 18.0 | drt_violations best 12 last 12 rows 49 | before-window best 143049, window best 12 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 7.2 | last meaningful line 0.0 h ago (7325/7325 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (9314/9314 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 10.2 | overflow best 0.2952 last 0.4126 rows 314 | before-window best 0.3047, window best 0.2952 | PROGRESS: overflow improved 3.1 % in window |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 10.4 | LEC last write 0.1 h ago | PROGRESS: LEC still writing |  |
| epyc8 | otc-2183135-19206 | 2183135 | rotation-route | 4.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 33.7 | drt_violations best 901 last 1106 rows 19 | before-window best 1998, window best 901 | PROGRESS: drt_violations improved 54.9 % in window |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 9.3 | last meaningful line 0.0 h ago (1007/1007 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 4_1_cts | 3.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 9.0 | overflow best 0.2983 last 0.4767 rows 466 | before-window best 0.3676, window best 0.2983 | PROGRESS: overflow improved 18.9 % in window |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.6 | overflow best 0.2991 last 0.4938 rows 1064 | before-window best 0.5849, window best 0.2991 | PROGRESS: overflow improved 48.9 % in window |  |
| intel2 | dpkit-serdes__t2-1643707 | serdes__t2 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 3_5_place_dp | 1.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 42.0 | drt_violations best 6 last 6 rows 49 | before-window best 5479, window best 6 | END-EARLY: flat low plateau at 6 violations: route ends after the running iteration, ECO ne |  |
| epyc13 | otc-165662-25270 | 165662 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2939434-19602 | 2939434 | route | 1.6 | last meaningful line 0.1 h ago (433/433 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | so_262093_ff_94250 | so_262093_ff_94250 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | so_262093_tt_94250 | so_262093_tt_94250 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 23.5 | drt_violations best 4219 last 4219 rows 3 | before-window best 54750, window best 4219 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-native59-3329889 | native59 | postcts_gate_FF | 21.9 | last meaningful line 1.2 h ago (56864/56864 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_TT | 22.9 | last meaningful line 1.0 h ago (14875/14875 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 23.6 | last meaningful line 0.2 h ago (296/297 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 22.1 | last meaningful line 0.5 h ago (1964/1981 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 12.2 | drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 23.1 | drt_violations best 44 last 44 rows 9 | before-window best 94373, window best 44 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_TT | 23.1 | last meaningful line 1.0 h ago (2044/2044 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 23.1 | last meaningful line 1.2 h ago (300/301 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_TT | 21.7 | last meaningful line 0.8 h ago (1278/1278 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 22.7 | drt_violations best 821 last 821 rows 9 | before-window best 67157, window best 821 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 9.4 | last meaningful line 3.2 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2083511_ff_96821 | so_2083511_ff_96821 | signoff | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2083511_tt_96821 | so_2083511_tt_96821 | signoff | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2338856_ff_14850 | so_2338856_ff_14850 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2338856_tt_14850 | so_2338856_tt_14850 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_3902135_ff_34492 | so_3902135_ff_34492 | s2close.queue | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_3902135_tt_34492 | so_3902135_tt_34492 | s2close.queue | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_3980659_ff_97541 | so_3980659_ff_97541 | signoff_20261207_105332_2920508 | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | so_3980659_tt_97541 | so_3980659_tt_97541 | signoff_20261207_105332_2920508 | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
