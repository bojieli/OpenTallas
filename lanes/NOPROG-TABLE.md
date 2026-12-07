# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 156, 'NO-DATA': 8, 'EXCLUDED': 3, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:112171 -> 10:3197 | GRT-LABEL: DESIGN-FAIL: overflow 3197 at round 10 > 1000 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3024570 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:17977 -> 10:18073 | GRT-LABEL: DESIGN-FAIL: overflow 18073 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-14701 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-4052775 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_1_grt | 5.6 | last meaningful line 3.0 h ago (161/161 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_5_place_dp | 5.5 | last meaningful line 3.3 h ago (66/66 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t1-3262864 | ot_s81sl_leaf__t1 | 3_3_place_gp | 1.2 | overflow best 0.3153 last 0.4323 rows 57 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-3111501 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.3 | overflow best 0.2995 last 0.6123 rows 193 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t23-1382934 | ot_s81sl_leaf__t23 | 3_3_place_gp | 2.8 | overflow best 0.298 last 0.42 rows 429 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-72201 | ot_s81sl_leaf__t26 | 3_3_place_gp | 3.7 | overflow best 0.2987 last 0.477 rows 881 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-3979753 | ot_s81sl_leaf__t28 | 3_3_place_gp | 0.7 | overflow best 0.3118 last 0.3118 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-58050 | ot_s81sl_leaf__t29 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.5 | overflow best 0.5619 last 0.5621 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 5.5 | overflow best 0.3002 last 0.5453 rows 1003 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_3_place_gp | 3.7 | overflow best 0.2981 last 0.3843 rows 751 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-3254617 | ot_s81sl_leaf__t57 | 3_3_place_gp | 1.2 | overflow best 0.3023 last 0.5674 rows 232 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t66-323796 | ot_s81sl_leaf__t66 | 3_3_place_gp | 3.5 | overflow best 0.3001 last 0.4307 rows 530 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3689267 | ot_s81sl_leaf__t71 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6877/6877 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t74-3710704 | ot_s81sl_leaf__t74 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6669/6669 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-1137571 | ot_s81sl_leaf__t9 | 3_3_place_gp | 3.0 | overflow best 0.2982 last 0.299 rows 403 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.5 | last meaningful line 3.8 h ago (81/81 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.6 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-base-2662899 | eco2-base | signoff | 1.7 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 13.1 | repair_Violations best 61 last 92 rows 32 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 6_report | 46.2 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3671225-30046 | 3671225 | 5_2_route | 1.0 | last meaningful line 0.8 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_3612463_pg_23210 | so_3612463_pg_23210 | s2close.queue | 0.8 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_3672375_pg_91854 | so_3672375_pg_91854 | pg_check | 0.7 | last meaningful line 0.2 h ago (32/32 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_3764800_pg_22354 | so_3764800_pg_22354 | pg_check | 0.6 | last meaningful line 0.5 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2419061 | cbn_q00 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-1333534 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (8873/8873 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 8.9 | last meaningful line 0.1 h ago (7514/7514 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3971653 | hd_lep0N | 3_3_place_gp | 0.2 | overflow best 0.6611 last 0.6611 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-2091103 | hd_lep0N_w | 5_2_route | 2.2 | drt_violations best 73904 last 73904 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn-2043118 | hd_spn | 5_2_route | 2.3 | drt_violations best 17854 last 17854 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2909866 | kv3_hg_v1p2 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (417/418 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 4.7 | last meaningful line 3.3 h ago (8644/8644 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-845390 | kv3_pc_v1 | 2_1_floorplan | 3.6 | repair_Viol best 8515 last 8515 rows 1140 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 8.9 | last meaningful line 3.0 h ago (212/215 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | abstract_exact | 7.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3824017 | ot_s81sl_leaf__t3 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (427/427 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-3590155 | ot_s81sl_leaf__t34 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-711086 | ot_s81sl_leaf__t38 | 3_3_place_gp | 3.7 | overflow best 0.2983 last 0.4757 rows 958 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2748109 | ot_s81sl_leaf__t46 | 3_3_place_gp | 1.6 | overflow best 0.2974 last 0.4955 rows 255 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 10.0 | drt_violations best 51536 last 51536 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2743611 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.6 | overflow best 0.3004 last 0.6984 rows 225 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 5_1_grt | 8.9 | last meaningful line 1.5 h ago (281/1290 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 4_1_cts | 6.3 | last meaningful line 0.2 h ago (8858/8858 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.1 | last meaningful line 1.5 h ago (98/98 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 5.7 | repair_Violations best 8 last 8 rows 20 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | otc-4147158-32407 | 4147158 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3058491_pg_3374 | so_3058491_pg_3374 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | so_3058803_pg_49626 | so_3058803_pg_49626 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_LP__t2-68360 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t30-68891 | ot_s81sl_leaf__t30 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (266/1276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t50-69475 | ot_s81sl_leaf__t50 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t52-87326 | ot_s81sl_leaf__t52 | 3_3_place_gp | 0.9 | overflow best 0.2991 last 0.6188 rows 224 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-70553 | ot_s81sl_leaf__t58 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8228/8228 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-dsdv-slice-kv512-C--t1-dump-2250019 | dsdv-slice-kv512-C--t1-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kit-2869302 | kit | 5_1_grt | 6.2 | last meaningful line 2.3 h ago (291/1301 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | abstract_exact | 6.0 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | 5_2_route | 3.0 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 6.2 | overflow best 0.2982 last 0.5136 rows 1412 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2226090 | ot_s81sl_leaf__t40 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-4081999 | ot_s81sl_leaf__t47 | 5_1_grt | 3.3 | last meaningful line 0.5 h ago (276/1285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t55-1854589 | ot_s81sl_leaf__t55 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (273/1279 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_2_route | 9.8 | last meaningful line 0.3 h ago (307/308 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 5.4 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 14.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2172870-28278 | 2172870 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_1796460_pg_82470 | so_1796460_pg_82470 | s2close.queue | 0.2 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2118647_ff_20922 | so_2118647_ff_20922 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2118647_tt_20922 | so_2118647_tt_20922 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2243055_ff_5686 | so_2243055_ff_5686 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2243055_tt_5686 | so_2243055_tt_5686 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles2_tiles_t13_12 | tiles_head14_tiles2_tiles_t13_12 | drt | 0.0 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles2_tiles_t13_13 | tiles_head14_tiles2_tiles_t13_13 | drt | 0.0 | last meaningful line 0.0 h ago (668/668 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles2_tiles_t14_12 | tiles_head14_tiles2_tiles_t14_12 | drt | 0.0 | last meaningful line 0.0 h ago (808/808 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles2_tiles_t14_13 | tiles_head14_tiles2_tiles_t14_13 | drt | 0.0 | last meaningful line 0.0 h ago (688/688 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 5_2_route | 6.5 | drt_violations best 120245 last 120245 rows 1 | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 5_2_route | 4.2 | drt_violations best 97642 last 97642 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-4173440 | cbx_q10 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 8.9 | last meaningful line 5.3 h ago (1283/2316 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 6.0 | last meaningful line 3.0 h ago (1283/2315 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_2_route | 6.1 | drt_violations best 48306 last 48306 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-1949151 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.8 h ago (129/129 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1966557 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.8 h ago (134/134 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-1866429 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (10030/10030 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 3.8 | last meaningful line 3.0 h ago (376/376 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_5_place_dp | 6.1 | last meaningful line 3.0 h ago (127/127 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 6.1 | last meaningful line 3.0 h ago (47/47 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_4_place_resized | 5.9 | last meaningful line 3.0 h ago (390/390 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 6.1 | last meaningful line 3.0 h ago (47/47 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 6.1 | last meaningful line 3.0 h ago (59/59 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t22-2237631 | ot_s81sl_leaf__t22 | 3_3_place_gp | 2.1 | overflow best 0.3036 last 0.6542 rows 276 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t42-2267768 | ot_s81sl_leaf__t42 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2036059 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.2 | overflow best 0.2996 last 0.502 rows 279 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2249179 | ot_s81sl_leaf__t61 | 3_3_place_gp | 2.1 | overflow best 0.3051 last 0.6998 rows 225 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 3.8 | last meaningful line 0.5 h ago (284/285 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 5_1_grt | 6.0 | last meaningful line 1.0 h ago (280/1287 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 4_1_cts | 4.5 | last meaningful line 0.2 h ago (5404/5404 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2535642 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.0 | overflow best 0.7508 last 0.7533 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2083859 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.2 | overflow best 0.4339 last 0.4339 rows 35 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.4 | last meaningful line 3.0 h ago (70/70 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1304446-25500 | 1304446 | 3_5_place_dp | 0.7 | last meaningful line 0.5 h ago (30/30 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1405593-24981 | 1405593 | 3_5_place_dp | 0.6 | last meaningful line 0.5 h ago (51/51 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 11.3 | repair_Violations best 36 last 44 rows 15 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 11.3 | repair_Violations best 582 last 590 rows 77 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | so_2435085_pg_70336 | so_2435085_pg_70336 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3346089_pg_25661 | so_3346089_pg_25661 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_3799011_pg_4667 | so_3799011_pg_4667 | pg_check | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4007772_pg_41129 | so_4007772_pg_41129 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 7.7 | drt_violations best 52981 last 52981 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | s2close.queue | 7.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 8.8 | drt_violations best 6372 last 6372 rows 2 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1477059 | kv3_hgi_v2 | 6_1_fill | 3.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_1_place_gp_skip_io | 4.8 | overflow best 0.9935 last 0.9935 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 3_4_place_resized | 5.2 | last meaningful line 0.5 h ago (696/696 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 13.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 11.5 | drt_violations best 6518 last 6518 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3561534 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.5 | overflow best 0.2996 last 0.644 rows 198 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (9391/9391 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2469561 | ot_s81sl_leaf__t36 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (273/1280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3550800 | ot_s81sl_leaf__t37 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (269/1276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 6_report | 4.7 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-3478661 | ot_s81sl_leaf__t73 | 3_3_place_gp | 1.6 | overflow best 0.3002 last 0.5948 rows 186 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2819530 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t5-3425998 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (82/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 5.4 | last meaningful line 0.3 h ago (2436/2438 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 12.1 | overflow best 0.2977 last 0.343 rows 226 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 11.4 | repair_Violations best 33 last 52 rows 37 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-770310-11124 | 770310 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1299581_ff_75622 | so_1299581_ff_75622 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1299581_tt_75622 | so_1299581_tt_75622 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_929924_pg_3798 | so_929924_pg_3798 | s2close.queue | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 5_1_grt | 6.5 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3449281 | cbn_q11 | 5_2_route | 3.3 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 5_2_route | 4.2 | drt_violations best 30984 last 30984 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (12103/12103 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 4.8 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 5.0 | last meaningful line 0.3 h ago (218/218 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 4.5 | overflow best 0.396 last 0.396 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wo-2614939 | kv3_hub_Wo | 3_5_place_dp | 3.8 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t43-2426370 | ot_s81sl_leaf__t43 | 3_3_place_gp | 3.9 | overflow best 0.3017 last 0.3999 rows 524 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 3_3_place_gp | 4.2 | overflow best 0.299 last 0.5005 rows 484 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t56-2385001 | ot_s81sl_leaf__t56 | 3_3_place_gp | 4.0 | overflow best 0.2966 last 0.6368 rows 483 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-3092597 | ot_s81sl_leaf__t67 | 3_3_place_gp | 3.5 | overflow best 0.2982 last 0.6657 rows 324 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (15332/15332 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (1148/1148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2922545 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 3.7 | last meaningful line 1.3 h ago (98/98 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 4.6 |  | NO-DATA: no log found |  |
| intel2 | otc-2628502-11380 | 2628502 | colh9.shorts | 3.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-972339-22072 | 972339 | colh9.shorts | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2191128 | serdes__t15 | 5_1_grt | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-1693271 | serdes__t4 | 5_1_grt | 2.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4037183 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 13.7 | LEC last write 0.1 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 17.9 | drt_violations best 484 last 484 rows 17 | before-window best 140936, window best 484 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-69936 | ot_s81sl_leaf__t31 | 5_1_grt | 0.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 14.4 | LEC last write 0.1 h ago | PROGRESS: LEC still writing |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 7.2 | last meaningful line 5.5 h ago (1217/1291 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 37.7 | drt_violations best 84 last 84 rows 23 | before-window best 901, window best 84 | PROGRESS: drt_violations improved 90.7 % in window |  |
