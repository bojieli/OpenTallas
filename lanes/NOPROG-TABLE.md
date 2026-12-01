# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 8, 'NO-DATA': 12, 'YOUNG': 192, 'EXCLUDED': 1, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | pregrt_ff_hold | 4.2 | repair_TNS best 14547.7 last 14547.7 rows 1 | before-window best 14547.7, window best 14547.7 | NO-PROGRESS: repair_TNS best 14547.7 vs 14547.7 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (HEAD-C decides; never a |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 4.5 | grt rounds 5 overflow 5:10641 -> 10:5707 -> 15:3363 -> 20:2637 -> 25:1244 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 5_1_grt | 4.5 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 4.9 | grt rounds 2 overflow 5:23294 -> 10:21703 | GRT-LABEL: DESIGN-FAIL: overflow 21703 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v2__cl2862d491-1821050 | kv3_hgi_v2 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:27048 -> 10:15736 | GRT-LABEL: DESIGN-FAIL: overflow 15736 at round 10 > 1000 |  |
| epyc10 | clkbay_proof_hd_tile_run | clkbay_proof_hd_tile_run | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5389/5389 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | tt_setup_repair | 1.3 | repair_TNS best 209.972 last 209.972 rows 82 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-2749099 | cbn_q00 | 3_3_place_gp | 0.6 | overflow best 0.1558 last 0.1558 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4250/4250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-eng__t1-4146879 | eng__t1 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (266/1273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-1896187 | kv3_hgi_v7 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6713/6713 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v3-1899405 | kv3_pc_v3 | 3_3_place_gp | 1.2 | overflow best 0.6477 last 0.6477 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v1-1830409 | kv3_pv_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3ne-2597173 | kv3_pv_v3ne | 3_3_place_gp | 0.7 | overflow best 0.3591 last 0.3591 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (279/1283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | pregrt_ff_hold | 2.5 | repair_TNS best 692083 last 692083 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 2_4_floorplan_pdn | 2.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (7551/7551 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (265/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (9179/9179 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 1.2 | last meaningful line 0.8 h ago (1436/1436 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 2.4 | last meaningful line 2.0 h ago (1514/1514 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 3.3 | repair_TNS best 150389 last 150389 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 1.6 h ago (70/100 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 50310.7 last 50310.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 57355.9 last 57355.9 rows 210 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 8693.47 last 8693.47 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6e-402157 | kv3_pv_v6e | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 5_2_route | 3.4 | last meaningful line 0.3 h ago (269/270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_2_route | 3.4 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (6788/6788 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1691221 | slw_su_c | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | pregrt_ff_hold | 0.7 | repair_TNS best 43284.6 last 43284.6 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 4.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1052484-3436 | 1052484 | run | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1557016_ff_98052 | so_1557016_ff_98052 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | so_1557016_tt_98052 | so_1557016_tt_98052 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 3_3_place_gp | 3.0 | overflow best 0.2644 last 0.2644 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_2_route | 4.9 | drt_violations best 64924 last 64924 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_2_route | 5.1 | drt_violations best 76874 last 76874 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-2150498 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.7 h ago (301/1308 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | 5_1_grt | 3.1 | last meaningful line 1.0 h ago (304/1312 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-2002730 | kv3_pv_v6n | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8887/8887 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-1085416 | serdes__t12 | 5_1_grt | 2.9 | last meaningful line 0.5 h ago (264/1273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 3_3_place_gp | 2.8 | overflow best 0.427 last 0.427 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | tt_setup_repair_grt | 4.9 | last meaningful line 0.0 h ago (661/661 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (266/267 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (272/273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | 5_2_route | 2.8 | drt_violations best 16574 last 16574 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 5_2_route | 3.1 | drt_violations best 27595 last 27595 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 5_2_route | 3.0 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | pregrt_ff_hold | 5.0 | repair_TNS best 38064.3 last 38064.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_1_grt | 4.9 | repair_Remaining best 153194 last 153194 rows 338 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | drd_veh6_B_drt | drd_veh6_B_drt | drt | 0.2 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drd_veh6_Bshift_drt | drd_veh6_Bshift_drt | drt | 0.2 | last meaningful line 0.1 h ago (208/208 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drdfull_full5_head_24ed_drt | drdfull_full5_head_24ed_drt | drt | 2.7 | last meaningful line 1.1 h ago (239/239 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | 5_1_grt | 3.2 | last meaningful line 0.3 h ago (290/1296 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | tt_setup_repair | 0.6 | repair_TNS best 119131 last 119131 rows 329 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 5.5 | drt_violations best 3687 last 3687 rows 12 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1784805 | cbn_q01 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.0988 last 0.0988 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | postcts_gate_TT | 4.5 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | postcts_gate_TT | 3.0 | last meaningful line 0.0 h ago (891/891 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_2_route | 5.1 | last meaningful line 0.1 h ago (275/276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | 5_1_grt | 3.2 | last meaningful line 0.8 h ago (310/1317 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | hat_gate_before_TT | 3.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 3_3_place_gp | 3.5 | overflow best 0.099 last 0.099 rows 48 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 3_5_place_dp | 3.4 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (13330/13330 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-1125648 | kv3_pv_v4e | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 4_1_cts | 0.2 | repair_Viol best 48 last 48 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (8094/8094 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2624812 | sle_hc0 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (2131/2146 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | postcts_gate_TT | 2.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | postcts_gate_TT | 2.8 | last meaningful line 0.0 h ago (39462/39462 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | postcts_gate_TT | 3.0 | last meaningful line 0.0 h ago (1323/1323 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-1921165 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | postcts_gate_FF | 3.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 4.2 | repair_TNS best 3151.48 last 3151.48 rows 6 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | kvtls-ctl-eco2-kv3_hg.eco-1642123 | kvtls-ctl-eco2-kv3_hg.eco | repair | 0.7 | repair_Violations best 14251 last 14292 rows 99 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | kvtls-ctl-eco3m0-kv3_hg.eco-2250612 | kvtls-ctl-eco3m0-kv3_hg.eco | repair | 0.3 | repair_Violations best 14251 last 14292 rows 99 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | kvtls-cts-kv3_hg.place-2682732 | kvtls-cts-kv3_hg.place | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 3_3_place_gp | 2.7 | overflow best 0.3185 last 0.3363 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (636/644 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-341044 | iqf__t1 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5473/5473 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-2928937 | serdes__t12 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | postcts_gate_TT | 4.9 | last meaningful line 0.3 h ago (1104/1104 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (2139/2188 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | tt_setup_repair_grt | 3.4 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.9 | last meaningful line 2.8 h ago (48/48 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.4 | last meaningful line 4.8 h ago (45/45 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.6 | last meaningful line 2.5 h ago (46/46 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-2000822 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.4734 last 0.4734 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.2055 last 0.2259 rows 45 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.6765 last 0.6765 rows 32 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.7 | overflow best 0.887 last 0.887 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.2121 last 0.2277 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.7 | overflow best 0.8459 last 0.8459 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3230317 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.901 last 0.901 rows 19 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.4475 last 0.4475 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | eco2-base-233340 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | so_1844113_ff_91613 | so_1844113_ff_91613 | merged_gds_drc | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | so_1844113_tt_91613 | so_1844113_tt_91613 | merged_gds_drc | 0.9 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-1663080 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 1.7 | repair_Violations best 104917 last 104917 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-65489 | kv3_hgi_v6 | 5_1_grt | 2.8 | last meaningful line 1.3 h ago (309/1317 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_1_place_gp_skip_io | 4.2 | overflow best 0.2321 last 0.2321 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (5099/5099 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (11000/11000 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-729021 | kv3_pv_v7 | tt_setup_repair | 2.4 | repair_TNS best 46823.2 last 46823.2 rows 55 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (283/1287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1585187 | sle_ctl | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (442/442 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (9355/9355 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (8799/8799 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (7128/7128 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (2121/2156 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (1985/1991 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 5_2_route | 4.0 | drt_violations best 23343 last 23343 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (12512/12512 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (9530/9530 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (950/952 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | postcts_gate_TT | 4.9 | last meaningful line -0.0 h ago (56376/56376 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_1_grt | 4.8 | last meaningful line 0.3 h ago (2268/2315 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 4.9 | drt_violations best 140273 last 140273 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (278/1287 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5088/5088 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | pregrt_ff_hold | 2.6 | repair_TNS best 251.496 last 251.496 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | pregrt_ff_hold | 4.0 | repair_TNS best 45371.6 last 45371.6 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (6121/6121 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | pregrt_ff_hold | 2.2 | repair_TNS best 4923.35 last 4923.35 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | tt_setup_measure | 2.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | tt_setup_repair | 4.9 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | tt_setup_repair | 4.9 | repair_Viol best 69 last 69 rows 68 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | postcts_gate_FF | 5.0 | last meaningful line 0.1 h ago (550/550 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1437312 | sle_st_b_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | tt_setup_repair_grt | 4.9 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | pregrt_ff_hold | 3.4 | repair_TNS best 475.017 last 475.017 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_su_c-3202339 | sle_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_2_route | 3.5 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (251/252 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_2_route | 3.5 | last meaningful line 0.1 h ago (253/254 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 3.8 | last meaningful line 0.3 h ago (279/280 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (2096/2096 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_c__cl92142dac-3181929 | slw_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 2.5 | last meaningful line 1.6 h ago (1421/1421 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | kvtls-ctl-ctl-kv3_pve.eco-1596532 | kvtls-ctl-ctl-kv3_pve.eco | repair | 1.4 | repair_TNS best 975.979 last 975.979 rows 138 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | kvtls-ctl-eco2-kv3_pve.eco-2512178 | kvtls-ctl-eco2-kv3_pve.eco | repair | 0.7 | repair_TNS best 975.979 last 975.979 rows 138 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | kvtls-eco-kv3_pve.eco-955753 | kvtls-eco-kv3_pve.eco | repair | 1.8 | repair_TNS best 975.979 last 975.979 rows 138 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | kvtls-pc-ctl-2524992 | kvtls-pc-ctl | 3_5_place_dp | 0.7 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | kvtls-pc-new-2525418 | kvtls-pc-new | 3_5_place_dp | 0.7 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | qc-tteco-probeA | qc-tteco-probeA | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | qc-tteco-probeC | qc-tteco-probeC | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | clkbay_proof_kv3_hroot_ctl | clkbay_proof_kv3_hroot_ctl | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | clkbay_proof_kv3_hroot_run | clkbay_proof_kv3_hroot_run | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | die-integ-netlist-kv-kit-16873 | die-integ-netlist-kv-kit | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q01_s2-3948516 | cbf_q01_s2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (9684/9684 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-hd_host_e-3049098 | hd_host_e | 5_1_grt | 1.8 | last meaningful line 0.4 h ago (259/1303 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-3391563 | kv3_hgi_v4 | hold_gate | 1.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v5-216254 | kv3_hgi_v5 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3427064 | kv3_hgi_v8 | tt_setup_repair | 1.7 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (6936/6936 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7525/7525 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (9223/9223 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (8832/8832 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (266/267 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | hat_gate_before_TT | 2.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.2 | overflow best 0.3077 last 0.5021 rows 1056 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.9 | last meaningful line 1.5 h ago (49/49 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.5 | last meaningful line 3.3 h ago (46/46 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.9 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-tt_ctlm-3982812 | tt_ctlm | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-4111710-10936 | 4111710 | build_s81_srx7_m0_hc_xs_bc_tc | 0.2 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-4111714-20056 | 4111714 | build_s81_srx7_m0_hc_xs_bc_tc | 0.2 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-4111716-19510 | 4111716 | build_s81_srx7_m0_hc_xs_bc_tc | 0.2 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-4111717-25489 | 4111717 | build_s81_srx7_m0_hc_xs_bc_tc | 0.2 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-191424 | kv3_pc_v1 | 3_3_place_gp | 1.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 4_2_tapbal_grt | 2.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | tt_setup_repair | 2.8 | repair_TNS best 0 last 0 rows 576 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | tt_setup_repair | 2.8 | repair_TNS best 0 last 0 rows 571 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-166855 | serdes__t3 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t16-611851 | serdes__t16 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-281172 | serdes__t1 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-native59-1032838 | native59 | tt_setup_repair | 2.2 | repair_TNS best 0 last 0 rows 58 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1035513 | serdes__t15 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
