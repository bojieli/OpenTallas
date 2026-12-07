# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 157, 'NO-DATA': 15, 'EXCLUDED': 3, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 7.7 | last meaningful line 6.0 h ago (1217/1295 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:23189 -> 10:16494 | GRT-LABEL: DESIGN-FAIL: overflow 16494 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 8.3 | grt rounds 3 overflow 5:112171 -> 10:3197 -> 15:562 | GRT-LABEL: DESIGN-FAIL: overflow 3197 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4037183 | col_h10_r2__t1 | 5_2_route | 1.2 | last meaningful line 0.0 h ago (1273/1273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1641271 | col_h9_r0_p1__t1 | 1_synth | 0.0 | last meaningful line -0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1671308 | col_h9_r0_p2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1667691 | col_h9_r0_p2__t1 | 1_synth | 0.0 | last meaningful line -0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-14701 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-4052775 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_1_grt | 6.1 | last meaningful line 3.5 h ago (161/161 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_5_place_dp | 6.0 | last meaningful line 3.8 h ago (66/66 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-native59-1093231 | native59 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t1-3262864 | ot_s81sl_leaf__t1 | 3_3_place_gp | 1.7 | overflow best 0.3004 last 0.4809 rows 146 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t14-837923 | ot_s81sl_leaf__t14 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-3111501 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.8 | overflow best 0.2995 last 0.6421 rows 325 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t23-1382934 | ot_s81sl_leaf__t23 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-72201 | ot_s81sl_leaf__t26 | 3_3_place_gp | 4.2 | overflow best 0.2987 last 0.373 rows 1063 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-3979753 | ot_s81sl_leaf__t28 | 3_3_place_gp | 1.3 | overflow best 0.3018 last 0.5917 rows 128 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-58050 | ot_s81sl_leaf__t29 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6862/6862 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.0 | overflow best 0.3028 last 0.561 rows 150 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 6.0 | overflow best 0.3002 last 0.5477 rows 1104 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_3_place_gp | 4.2 | overflow best 0.2981 last 0.3716 rows 882 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-3254617 | ot_s81sl_leaf__t57 | 3_3_place_gp | 1.7 | overflow best 0.3009 last 0.346 rows 383 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-840327 | ot_s81sl_leaf__t62 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t66-323796 | ot_s81sl_leaf__t66 | 3_3_place_gp | 4.0 | overflow best 0.3001 last 0.4749 rows 657 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3689267 | ot_s81sl_leaf__t71 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (275/1280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t74-3710704 | ot_s81sl_leaf__t74 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-1137571 | ot_s81sl_leaf__t9 | 3_3_place_gp | 3.5 | overflow best 0.1985 last 0.1985 rows 497 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-1150528 | sle_fw_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-1102168 | sle_sc_v1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9921 last 0.9921 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1093720 | slw_fe_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1112331 | slw_fw_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1286455 | slw_su_l1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.0 | last meaningful line 4.3 h ago (81/81 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.1 | last meaningful line 0.5 h ago (85/85 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | eco2-base-2662899 | eco2-base | signoff | 2.2 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 13.6 | repair_Violations best 61 last 92 rows 32 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 6_report | 46.7 | last meaningful line 0.5 h ago (154/154 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-3671225-30046 | 3671225 | 5_2_route | 1.5 | last meaningful line 1.3 h ago (28/28 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | so_3612463_pg_23210 | so_3612463_pg_23210 | s2close.queue | 1.3 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | so_3672375_pg_91854 | so_3672375_pg_91854 | pg_check | 1.2 | last meaningful line 0.6 h ago (32/32 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | so_3764800_pg_22354 | so_3764800_pg_22354 | pg_check | 1.1 | last meaningful line 0.4 h ago (30/30 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2419061 | cbn_q00 | 5_2_route | 2.4 | last meaningful line 0.3 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-1333534 | dsdv_slice_c1x_C__t4 | 3_4_place_resized | 3.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 4_1_cts | 8.1 | last meaningful line 0.2 h ago (8892/8892 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 9.4 | last meaningful line 0.0 h ago (7736/7736 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3971653 | hd_lep0N | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2091103 | hd_lep0N_w | 5_2_route | 2.7 | drt_violations best 12845 last 12845 rows 2 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn-2043118 | hd_spn | 5_2_route | 2.8 | drt_violations best 17854 last 17854 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2909866 | kv3_hg_v1p2 | 5_2_route | 1.9 | last meaningful line 0.3 h ago (423/424 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 5.2 | last meaningful line 3.8 h ago (8644/8644 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-845390 | kv3_pc_v1 | 2_1_floorplan | 4.1 | repair_Viol best 8515 last 8515 rows 1140 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 9.4 | last meaningful line 3.5 h ago (212/215 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | abstract_exact | 7.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3824017 | ot_s81sl_leaf__t3 | 3_3_place_gp | 0.9 | overflow best 0.3115 last 0.3115 rows 81 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-3590155 | ot_s81sl_leaf__t34 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5634/5634 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-711086 | ot_s81sl_leaf__t38 | 3_3_place_gp | 4.2 | overflow best 0.2983 last 0.308 rows 1101 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2748109 | ot_s81sl_leaf__t46 | 3_3_place_gp | 2.1 | overflow best 0.2974 last 0.6285 rows 366 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 10.6 | drt_violations best 7225 last 7225 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2743611 | ot_s81sl_leaf__t7 | 3_3_place_gp | 2.1 | overflow best 0.2984 last 0.6643 rows 370 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 5_1_grt | 9.4 | last meaningful line 2.0 h ago (281/1291 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-256728 | sle_fw_v2 | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 4_1_cts | 6.8 | last meaningful line 0.2 h ago (8872/8872 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-47637 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.5 | repair_Viol best 4029 last 4029 rows 826 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.6 | last meaningful line 2.0 h ago (98/98 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 6.2 | repair_Violations best 8 last 8 rows 20 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | otc-4147158-32407 | 4147158 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-507734-4984 | 507734 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3058491_pg_3374 | so_3058491_pg_3374 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3058803_pg_49626 | so_3058803_pg_49626 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-ot_s81sl_leaf__t30-68891 | ot_s81sl_leaf__t30 | 5_2_route | 1.4 | last meaningful line 0.0 h ago (279/280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-69936 | ot_s81sl_leaf__t31 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-70553 | ot_s81sl_leaf__t58 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (278/1286 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3117649 | col_h9_r0_p3__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-2951477 | col_h9_r0_p4__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 739 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2809421 | dsdv_slice_kv512_C__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | abstract_exact | 6.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2226090 | ot_s81sl_leaf__t40 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4975/4975 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t55-1854589 | ot_s81sl_leaf__t55 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6966/6966 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 5_2_route | 3.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_2_route | 10.3 | drt_violations best 143230 last 143230 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 5.9 | last meaningful line 1.0 h ago (296/298 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 14.7 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | ot-rb-2243055-0-digest | ot-rb-2243055-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2172870-28278 | 2172870 | s2close.queue | 0.6 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2118647_pg_20922 | so_2118647_pg_20922 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2294283_pg_34559 | so_2294283_pg_34559 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles2_tiles_t14_12 | tiles_head14_tiles2_tiles_t14_12 | drt | 0.5 | last meaningful line 0.0 h ago (1411/1411 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_head14pg_tiles_tiles_plan | tiles_head14pg_tiles_tiles_plan | plan | 0.2 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 5_2_route | 7.0 | drt_violations best 10375 last 10375 rows 2 | YOUNG: evidence 7.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 5_2_route | 4.7 | drt_violations best 97642 last 97642 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-4173440 | cbx_q10 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 6.5 | last meaningful line 3.5 h ago (1283/2318 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_2_route | 6.6 | drt_violations best 48306 last 48306 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-1949151 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 1.3 h ago (129/129 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1966557 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 1.3 h ago (135/135 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-1866429 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.8 | last meaningful line 1.5 h ago (133/133 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 4_1_cts | 3.3 | last meaningful line 0.5 h ago (10031/10031 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 4.3 | last meaningful line 3.5 h ago (376/376 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_5_place_dp | 6.6 | last meaningful line 3.5 h ago (127/127 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 6.6 | last meaningful line 3.5 h ago (47/47 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_4_place_resized | 6.4 | last meaningful line 3.5 h ago (390/390 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 6.6 | last meaningful line 3.5 h ago (47/47 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 6.6 | last meaningful line 3.5 h ago (59/59 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t22-2237631 | ot_s81sl_leaf__t22 | 3_3_place_gp | 2.6 | overflow best 0.3036 last 0.307 rows 362 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t42-2267768 | ot_s81sl_leaf__t42 | 5_2_route | 2.6 | drt_violations best 24005 last 24005 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2036059 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.7 | overflow best 0.2996 last 0.302 rows 378 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2249179 | ot_s81sl_leaf__t61 | 3_3_place_gp | 2.6 | overflow best 0.3051 last 0.4139 rows 304 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 4.3 | last meaningful line 0.5 h ago (286/287 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 5_1_grt | 6.5 | last meaningful line 1.5 h ago (280/1289 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_1_grt | 4.2 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (5435/5435 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2535642 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.5 | overflow best 0.6427 last 0.6427 rows 24 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2083859 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 2.7 | last meaningful line 0.1 h ago (485/485 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.9 | last meaningful line 3.5 h ago (70/70 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-1304446-25500 | 1304446 | 3_5_place_dp | 1.2 | last meaningful line 1.0 h ago (30/30 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1405593-24981 | 1405593 | 3_5_place_dp | 1.1 | last meaningful line 1.0 h ago (51/51 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 11.8 | repair_Violations best 36 last 44 rows 15 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | so_2435085_pg_70336 | so_2435085_pg_70336 | s2close.queue | 0.7 | last meaningful line 0.4 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_3799011_pg_4667 | so_3799011_pg_4667 | pg_check | 0.5 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_4007772_short_30faf40f5a | so_4007772_short_30faf40f5a | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1948908 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 512 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1938674 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 650 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2089544 | col_h9_r0_p4__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-2090704 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 8.2 | drt_violations best 16 last 16 rows 15 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 6_report | 9.3 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1477059 | kv3_hgi_v2 | abstract_exact | 3.6 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_3_place_gp | 5.3 | overflow best 0.4011 last 0.4107 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 3_5_place_dp | 5.7 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 13.8 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3561534 | ot_s81sl_leaf__t13 | 3_3_place_gp | 2.0 | overflow best 0.2118 last 0.2118 rows 361 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | abstract_exact | 5.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-3478661 | ot_s81sl_leaf__t73 | 3_3_place_gp | 2.1 | overflow best 0.2997 last 0.3825 rows 311 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 4_1_cts | 6.7 | last meaningful line 0.0 h ago (7736/7736 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2819530 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.5 | last meaningful line 0.8 h ago (72/72 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t5-3425998 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.1 | last meaningful line 0.5 h ago (82/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 5.9 | last meaningful line 0.7 h ago (2436/3441 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 12.6 | overflow best 0.2977 last 0.3071 rows 262 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 11.9 | repair_Violations best 33 last 52 rows 37 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | so_1061759_pg_88899 | so_1061759_pg_88899 | stage1 | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | so_1299581_pg_75622 | so_1299581_pg_75622 | stage1 | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | so_1320009_pg_73997 | so_1320009_pg_73997 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1848034_short_494deb43d6 | so_1848034_short_494deb43d6 | stage1 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_1955519_short_b82fabb6a3 | so_1955519_short_b82fabb6a3 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2086341_ff_78312 | so_2086341_ff_78312 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2086341_tt_78312 | so_2086341_tt_78312 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_929924_pg_3798 | so_929924_pg_3798 | stage1 | 0.6 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3449281 | cbn_q11 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 5_2_route | 4.7 | drt_violations best 30984 last 30984 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 5.3 | overflow best 0.5849 last 0.7434 rows 52 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 5.5 | overflow best 0.4109 last 0.4697 rows 66 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.0 | last meaningful line 0.1 h ago (257/257 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 6.4 | repair_Viol best 211 last 211 rows 100 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t43-2426370 | ot_s81sl_leaf__t43 | 3_3_place_gp | 4.4 | overflow best 0.2311 last 0.2311 rows 624 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 3_3_place_gp | 4.7 | overflow best 0.1078 last 0.1078 rows 593 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t56-2385001 | ot_s81sl_leaf__t56 | 3_4_place_resized | 4.5 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-3092597 | ot_s81sl_leaf__t67 | 3_3_place_gp | 4.0 | overflow best 0.2982 last 0.6966 rows 405 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_1_grt | 5.8 | last meaningful line 0.2 h ago (1338/1396 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 4_1_cts | 5.0 | last meaningful line 0.2 h ago (15916/15916 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1724488 | sle_hc0 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1706759 | slw_st_b_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (1171/1171 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3024570 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 3.0 | last meaningful line 1.5 h ago (1283/2290 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2922545 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 4.2 | last meaningful line 1.8 h ago (98/98 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 5.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2628502-11380 | 2628502 | kvsysc.eco | 4.3 | last meaningful line 0.3 h ago (1458/1458 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | so_2124199_short_7107b4f529 | so_2124199_short_7107b4f529 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 6.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2191128 | serdes__t15 | 5_1_grt | 2.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-1693271 | serdes__t4 | 5_1_grt | 2.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 14.2 | LEC last write 0.0 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 18.4 | drt_violations best 484 last 3072 rows 18 | before-window best 140936, window best 484 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 6.7 | overflow best 0.2982 last 0.4975 rows 1587 | before-window best 0.5906, window best 0.2982 | PROGRESS: overflow improved 49.5 % in window |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 9.4 | last meaningful line 5.8 h ago (1283/2318 lines) | PROGRESS: log still growing |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 14.9 | LEC last write 0.1 h ago | PROGRESS: LEC still writing |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 11.8 | repair_Violations best 582 last 590 rows 77 | before-window best 594, window best 582 | PROGRESS: repair_Violations improved 2.0 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 38.2 | drt_violations best 84 last 84 rows 23 | before-window best 901, window best 84 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_1_grt | 1.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 5_1_grt | 7.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
