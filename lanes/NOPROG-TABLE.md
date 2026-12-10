# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 20:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 37, 'YOUNG': 100, 'KEEP': 67, 'PROGRESS': 1, 'PAUSED': 58}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 9.8 | drt_violations best 652 last 652 rows 15 | before-window best 85179, window best 652 | R5 iteration 10 report: 1164 of 1 | DRT-BOX-STALL: iteration 10 report: 1164 of 1164 markers inside one 100 um box at x2300 y300 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-hd_lep0N-2995689 | hd_lep0N | 5_1_grt | 0.7 | grt rounds 1 overflow 5:1115 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | colcredit_merge | colcredit_merge | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2912577 | hd_lep0N | 3_4_place_resized | 0.8 | repair_Remaining best 264187 last 264187 rows 16 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-3723593 | hd_lep0N | 5_2_route | 3.4 | drt_violations best 46 last 48 rows 55 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-3911669 | ot_s81sl_leaf__t17 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1513/1513 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3849986 | ot_s81sl_leaf__t44 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8563 last 0.8647 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-3912184 | ot_s81sl_leaf__t60 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1276/1276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3961138 | ot_s81sl_leaf__t65 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-3844602 | ot_s81sl_leaf__t68 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8705 last 0.8843 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3838187 | ot_s81sl_leaf__t71 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8726 last 0.8871 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.4 | overflow best 0.6397 last 0.6397 rows 23 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.4 | overflow best 0.6393 last 0.6393 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | hardcore_meitner | hardcore_meitner | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | ot-canary-4178646 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1409374-5827 | 1409374 | s2close.queue | 1.9 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-2003493 | s2eco-dp_cbn_q01 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-2874926 | s2eco-dp_cbn_q01 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-2783398 | s2eco-dp_kv3_hgi_v5 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1145731_short_ba58fe59c0 | so_1145731_short_ba58fe59c0 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_2614571_pg_80461 | so_2614571_pg_80461 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_3960552_ff_84164 | so_3960552_ff_84164 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3960552_tt_84164 | so_3960552_tt_84164 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-3448358 | cbn_q00 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (359/1368 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-189187 | svc_hi_dsdv_svc_rs__t6_rs | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.1 | repair_Viol best 4112 last 4112 rows 64 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | otc-214334-8889 | 214334 | chk_eco | 0.1 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-214335-9106 | 214335 | chk_eco | 0.1 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3654302_pg_98404 | so_3654302_pg_98404 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-2901074-19906 | 2901074 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_ctl-988109 | s2eco-dp_hd_ctl | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 3.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-670216 | s2eco-dp_hd_lep0N_w | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | so_3135601_ff_11691 | so_3135601_ff_11691 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3135601_tt_11691 | so_3135601_tt_11691 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t21_21 | tiles_qc8r_fix_t21_21 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_m8o_t47_27 | tiles_qc8r_m8o_t47_27 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t22_31 | tiles_qc8r_tiles_t22_31 | drt | 0.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t22_33 | tiles_qc8r_tiles_t22_33 | drt | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_10 | tiles_qc8r_tiles_t23_10 | drt | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_21 | tiles_qc8r_tiles_t23_21 | drt | 0.4 | last meaningful line 0.0 h ago (603/603 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_33 | tiles_qc8r_tiles_t23_33 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_34 | tiles_qc8r_tiles_t23_34 | drt | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_37 | tiles_qc8r_tiles_t23_37 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_4 | tiles_qc8r_tiles_t23_4 | drt | 0.3 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t23_8 | tiles_qc8r_tiles_t23_8 | drt | 0.0 | last meaningful line -0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_17 | tiles_qc8r_tiles_t24_17 | drt | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_39 | tiles_qc8r_tiles_t24_39 | drt | 0.2 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_41 | tiles_qc8r_tiles_t24_41 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_42 | tiles_qc8r_tiles_t24_42 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t25_24 | tiles_qc8r_tiles_t25_24 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t25_34 | tiles_qc8r_tiles_t25_34 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t25_40 | tiles_qc8r_tiles_t25_40 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t2_18 | tiles_qc8r_tiles_t2_18 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t30_27 | tiles_qc8r_tiles_t30_27 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t31_19 | tiles_qc8r_tiles_t31_19 | drt | 0.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_14 | tiles_qc8r_tiles_t34_14 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t39_1 | tiles_qc8r_tiles_t39_1 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t39_33 | tiles_qc8r_tiles_t39_33 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t40_17 | tiles_qc8r_tiles_t40_17 | drt | 0.3 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t40_3 | tiles_qc8r_tiles_t40_3 | drt | 0.3 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t42_0 | tiles_qc8r_tiles_t42_0 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t42_17 | tiles_qc8r_tiles_t42_17 | drt | 0.3 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t42_34 | tiles_qc8r_tiles_t42_34 | drt | 0.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t46_4 | tiles_qc8r_tiles_t46_4 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | charming_chebyshev | charming_chebyshev | s2close.queue | 0.9 | last meaningful line 0.5 h ago (54/54 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 7.0 | overflow best 0.2497 last 0.3551 rows 2114 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_1_grt | 6.8 | last meaningful line 0.5 h ago (362/1375 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3305439 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-qkd_hr_core_tx__164.16x164.16_-1840079 | kvcore-qkd_hr_core_tx__164.16x164.16_ | 5_2_route | 1.2 | drt_violations best 14349 last 14349 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-2266675-17428 | 2266675 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-1055028 | s2eco-dp_kv3_hgi_v4 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | so_2366927_short_d6660f100a | so_2366927_short_d6660f100a | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3098958_short_b3c8238d20 | so_3098958_short_b3c8238d20 | stage1 | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | tiles_qc8r_tiles_t22_30 | tiles_qc8r_tiles_t22_30 | drt | 0.3 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t23_11 | tiles_qc8r_tiles_t23_11 | drt | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t23_18 | tiles_qc8r_tiles_t23_18 | drt | 0.2 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t23_23 | tiles_qc8r_tiles_t23_23 | drt | 0.4 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t23_32 | tiles_qc8r_tiles_t23_32 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t23_5 | tiles_qc8r_tiles_t23_5 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t24_38 | tiles_qc8r_tiles_t24_38 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t24_40 | tiles_qc8r_tiles_t24_40 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t24_6 | tiles_qc8r_tiles_t24_6 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t25_36 | tiles_qc8r_tiles_t25_36 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t25_38 | tiles_qc8r_tiles_t25_38 | drt | 0.0 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | busy_hugle | busy_hugle | t53b | 0.1 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2278839 | kv3_hub_Wi | 3_3_place_gp | 1.6 | last meaningful line 0.2 h ago (559/559 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2351573 | kv3_hub_Wi | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (384/1393 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1433458 | kv3_pv_v12e | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3331005-14498 | 3331005 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-1984640 | s2eco-dp_ot_s81sl_leaf__t42 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-1859000 | s2eco-dp_ot_s81sl_leaf__t58 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-222434 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_1573633_tt_52944 | so_1573633_tt_52944 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_3061702_pg_35499 | so_3061702_pg_35499 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (47/47 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2153385 | hd_lep0N_w | 5_2_route | 4.7 | drt_violations best 8280 last 8280 rows 3 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3862361 | ot_s81sl_leaf__t10 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 3.6 | last meaningful line 0.7 h ago (313/314 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3803381 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3707226 | ot_s81sl_leaf__t39 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t51-4010454 | ot_s81sl_leaf__t51 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3882291 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-3944199 | ot_s81sl_leaf__t59 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3832223 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3676405 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 5.2 | last meaningful line 2.5 h ago (384/1394 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | ot-rb-168038-0-digest | ot-rb-168038-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-182448-8757 | 182448 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-188735-22819 | 188735 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-210413-31974 | 210413 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-345082-18216 | 345082 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-418817-17667 | 418817 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1042465_short_c8206444ca | so_1042465_short_c8206444ca | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t22_23 | tiles_qc8r_tiles_t22_23 | drt | 0.3 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t22_9 | tiles_qc8r_tiles_t22_9 | drt | 0.1 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t23_31 | tiles_qc8r_tiles_t23_31 | drt | 0.1 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t23_35 | tiles_qc8r_tiles_t23_35 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t24_2 | tiles_qc8r_tiles_t24_2 | drt | 0.2 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t24_23 | tiles_qc8r_tiles_t24_23 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t24_24 | tiles_qc8r_tiles_t24_24 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t24_36 | tiles_qc8r_tiles_t24_36 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t24_4 | tiles_qc8r_tiles_t24_4 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t25_35 | tiles_qc8r_tiles_t25_35 | drt | 0.0 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t25_4 | tiles_qc8r_tiles_t25_4 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 5_2_route | 12.1 | last meaningful line 0.5 h ago (388/389 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | otc-3222920-28782 | 3222920 | - | 4.6 |  | NO-DATA: no log found |  |
| intel2 | otc-3715470-11227 | 3715470 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-504546-24401 | 504546 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-1008320 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 3.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-1891515 | s2eco-dp_ot_s81sl_leaf__t1 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-1517684 | s2eco-dp_serdes__t12 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | so_1191469_pg_94946 | so_1191469_pg_94946 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_22239_pg_10443 | so_22239_pg_10443 | abstract_exact | 1.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3265785-4992 | 3265785 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3276664-2112 | 3276664 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3279323-18955 | 3279323 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3306768-19282 | 3306768 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3307487-17897 | 3307487 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3315744-16533 | 3315744 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3723278-3790 | 3723278 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-143997 | col_h9_r0_p3__t1 | 5_1_grt | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-191419-2718 | 191419 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-195164-8829 | 195164 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-230948-31415 | 230948 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-262159-26045 | 262159 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4189461-19126 | 4189461 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4193075-10409 | 4193075 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-86167-24313 | 86167 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-97393-21828 | 97393 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3221663-18518 | 3221663 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1409736 | s2eco-dp_col_h9_r1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2765542_pg_59519 | so_2765542_pg_59519 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2920180_short_465e57d4e4 | so_2920180_short_465e57d4e4 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2751282-30478 | 2751282 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2818541-24088 | 2818541 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2843944-26936 | 2843944 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3395859-11868 | 3395859 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1696846-7295 | 1696846 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1766324-13432 | 1766324 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1794766-24463 | 1794766 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1904170-11007 | 1904170 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1919314-17069 | 1919314 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1928728-25627 | 1928728 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3141353_pg_1962 | so_3141353_pg_1962 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3362683_pg_45775 | so_3362683_pg_45775 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-194667-19483 | 194667 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-296902-20700 | 296902 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3865842-31573 | 3865842 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4118106-19303 | 4118106 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4164496-25807 | 4164496 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-6625-1764 | 6625 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-4021739 | kv3_pc_v1 | abstract_exact | 9.5 | last meaningful line 0.2 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-295960 | col_h9_r1__t1 | abstract_exact | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 5_2_route | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 5_2_route | 11.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | 5_2_route | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 5_2_route | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | 5_2_route | 9.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-192849 | col_h9_r2__t1 | 5_2_route | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 11.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2476849-26455 | 2476849 | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2477310-21691 | 2477310 | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2477688-31350 | 2477688 | - | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3908676-29028 | 3908676 | s2close.queue | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 39.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 38.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t27-4101453-88976 | ap-render-dpkit-ot_s81sl_leaf__t27-4101453 | dump | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_1_place_gp_skip_io | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-2474885 | ot_s81sl_leaf__t21 | 3_5_place_dp | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-4101453 | ot_s81sl_leaf__t27 | 5_1_grt | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 2_4_floorplan_pdn | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 2_4_floorplan_pdn | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3500407 | ot_s81sl_leaf__t37 | 5_2_route | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_1_place_gp_skip_io | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-2316989 | ot_s81sl_leaf__t43 | 5_1_grt | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_1_grt | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_1_place_gp_skip_io | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | 5_2_route | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-197488 | ot_s81sl_leaf__t6 | 1_2_yosys | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 16.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 11.7 |  | PAUSED: Docker reports the container paused |  |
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
