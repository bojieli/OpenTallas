# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'NO-DATA': 32, 'YOUNG': 98, 'KEEP': 52, 'PROGRESS': 2, 'PAUSED': 58}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 5_1_grt | 0.3 | grt rounds 2 overflow 5:88486 -> 10:1971 | GRT-LABEL: DESIGN-FAIL: overflow 1971 at round 10 > 1000 |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3676405 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 5.9 | grt rounds 2 overflow 5:28213 -> 10:16945 | GRT-LABEL: DESIGN-FAIL: overflow 16945 at round 10 > 1000 |  |
| epyc10 | colcredit_merge | colcredit_merge | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8247 last 0.8417 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (9687/9688 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2995689 | hd_lep0N | 5_1_grt | 1.5 | last meaningful line 1.0 h ago (1392/2423 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3723593 | hd_lep0N | s2close.queue | 4.1 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-3911669 | ot_s81sl_leaf__t17 | 3_3_place_gp | 0.9 | overflow best 0.1986 last 0.1986 rows 107 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-9599 | ot_s81sl_leaf__t24 | 3_4_place_resized | 0.7 | repair_Remaining best 40044 last 40044 rows 97 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3849986 | ot_s81sl_leaf__t44 | 3_3_place_gp | 0.9 | overflow best 0.3105 last 0.435 rows 51 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-3912184 | ot_s81sl_leaf__t60 | 3_3_place_gp | 0.9 | overflow best 0.2961 last 0.3988 rows 145 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3961138 | ot_s81sl_leaf__t65 | 3_3_place_gp | 0.9 | overflow best 0.2985 last 0.5325 rows 110 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-1069980 | ot_s81sl_leaf__t68 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5162/5162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-1193411 | ot_s81sl_leaf__t71 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.2 | last meaningful line 0.0 h ago (611/611 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.2 | last meaningful line 0.0 h ago (606/606 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1076548-26805 | 1076548 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-2003493 | s2eco-dp_cbn_q01 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-2874926 | s2eco-dp_cbn_q01 | s2close.queue | 1.5 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-2783398 | s2eco-dp_kv3_hgi_v5 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_sle_hc2__cl9c4c4509__cl3edce1b8-1409317 | s2eco-dp_sle_hc2 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-694187 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1209949_ff_23039 | so_1209949_ff_23039 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1209949_tt_23039 | so_1209949_tt_23039 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2614571_pg_80461 | so_2614571_pg_80461 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-189187 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (10116/10116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.4402 last 0.4402 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-942560 | s2eco-dp_hd_lep0N_w | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_543945_pg_76673 | so_543945_pg_76673 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3640740-30503 | 3640740 | column | 0.6 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-670216 | s2eco-dp_hd_lep0N_w | - | 3.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3135601_ff_11691 | so_3135601_ff_11691 | s2close.queue | 1.0 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3135601_tt_11691 | so_3135601_tt_11691 | s2close.queue | 1.0 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3726728_ff_83935 | so_3726728_ff_83935 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_3726728_tt_83935 | so_3726728_tt_83935 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_m8o_t48_6 | tiles_qc8r_m8o_t48_6 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t12_19 | tiles_qc8r_tiles_t12_19 | drt | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_20 | tiles_qc8r_tiles_t12_20 | drt | 0.3 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_21 | tiles_qc8r_tiles_t12_21 | drt | 0.4 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_22 | tiles_qc8r_tiles_t13_22 | drt | 0.2 | last meaningful line 0.1 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_19 | tiles_qc8r_tiles_t15_19 | drt | 0.3 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_21 | tiles_qc8r_tiles_t15_21 | drt | 0.4 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_22 | tiles_qc8r_tiles_t16_22 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_21 | tiles_qc8r_tiles_t17_21 | drt | 0.4 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_22 | tiles_qc8r_tiles_t17_22 | drt | 0.3 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t1_10 | tiles_qc8r_tiles_t1_10 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_19 | tiles_qc8r_tiles_t24_19 | drt | 0.2 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_19 | tiles_qc8r_tiles_t26_19 | drt | 0.2 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_22 | tiles_qc8r_tiles_t26_22 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_23 | tiles_qc8r_tiles_t26_23 | drt | 0.4 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_24 | tiles_qc8r_tiles_t26_24 | drt | 0.5 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_30 | tiles_qc8r_tiles_t26_30 | drt | 0.2 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_32 | tiles_qc8r_tiles_t26_32 | drt | 0.1 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t28_32 | tiles_qc8r_tiles_t28_32 | drt | 0.3 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t29_22 | tiles_qc8r_tiles_t29_22 | drt | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t29_8 | tiles_qc8r_tiles_t29_8 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_20 | tiles_qc8r_tiles_t32_20 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_29 | tiles_qc8r_tiles_t32_29 | drt | 0.3 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_30 | tiles_qc8r_tiles_t32_30 | drt | 0.2 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t36_0 | tiles_qc8r_tiles_t36_0 | drt | 0.7 | last meaningful line 0.0 h ago (746/746 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t36_1 | tiles_qc8r_tiles_t36_1 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t41_30 | tiles_qc8r_tiles_t41_30 | drt | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t42_4 | tiles_qc8r_tiles_t42_4 | drt | 0.4 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t45_30 | tiles_qc8r_tiles_t45_30 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | acl-134562 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | charming_chebyshev | charming_chebyshev | s2close.queue | 1.6 | last meaningful line 0.8 h ago (55/55 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_1_grt | 7.6 | last meaningful line 1.3 h ago (362/1381 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3305439 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 0.8 | last meaningful line 0.3 h ago (350/351 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-4071374-27408 | 4071374 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-1055028 | s2eco-dp_kv3_hgi_v4 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | so_275811_ff_65505 | so_275811_ff_65505 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_275811_tt_65505 | so_275811_tt_65505 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_290787_ff_54739 | so_290787_ff_54739 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_290787_tt_54739 | so_290787_tt_54739 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t15_20 | tiles_qc8r_tiles_t15_20 | drt | 0.4 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t17_20 | tiles_qc8r_tiles_t17_20 | drt | 0.3 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t18_20 | tiles_qc8r_tiles_t18_20 | drt | 0.4 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t18_22 | tiles_qc8r_tiles_t18_22 | drt | 0.4 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t22_19 | tiles_qc8r_tiles_t22_19 | drt | 0.1 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t22_20 | tiles_qc8r_tiles_t22_20 | drt | 0.3 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t22_22 | tiles_qc8r_tiles_t22_22 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t24_22 | tiles_qc8r_tiles_t24_22 | drt | 0.3 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t26_20 | tiles_qc8r_tiles_t26_20 | drt | 0.2 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t26_35 | tiles_qc8r_tiles_t26_35 | drt | 0.2 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t26_6 | tiles_qc8r_tiles_t26_6 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | busy_hugle | busy_hugle | t53b | 0.8 | last meaningful line 0.8 h ago (144/144 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2278839 | kv3_hub_Wi | 3_3_place_gp | 2.4 | overflow best 0.0995 last 0.0995 rows 47 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2351573 | kv3_hub_Wi | 5_1_grt | 1.8 | last meaningful line 1.3 h ago (384/1401 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1541133 | kv3_pv_v12e | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.5438 last 0.5438 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | otc-3331005-14498 | 3331005 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-1438119 | s2eco-dp_ot_s81sl_leaf__t42 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-1859000 | s2eco-dp_ot_s81sl_leaf__t58 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3061702_pg_35499 | so_3061702_pg_35499 | s2close.queue | 1.4 | last meaningful line 0.7 h ago (48/48 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_49647_ff_9174 | so_49647_ff_9174 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_lep0N_w-2153385 | hd_lep0N_w | 5_2_route | 5.4 | drt_violations best 863 last 863 rows 7 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3862361 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.2 | last meaningful line 0.8 h ago (138/138 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 4.4 | drt_violations best 46795 last 46795 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3707226 | ot_s81sl_leaf__t39 | 3_3_place_gp | 1.3 | overflow best 0.301 last 0.3504 rows 193 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t51-4010454 | ot_s81sl_leaf__t51 | 3_3_place_gp | 1.1 | overflow best 0.302 last 0.4148 rows 111 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3882291 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.2 | overflow best 0.3021 last 0.36 rows 156 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3832223 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.2 | last meaningful line 0.8 h ago (128/128 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1087131-31211 | 1087131 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-344939 | s2eco-dp_hd_spn_end | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_168038_short_c8206444ca | so_168038_short_c8206444ca | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t12_22 | tiles_qc8r_tiles_t12_22 | drt | 0.2 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t13_19 | tiles_qc8r_tiles_t13_19 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_22 | tiles_qc8r_tiles_t15_22 | drt | 0.2 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t17_19 | tiles_qc8r_tiles_t17_19 | drt | 0.3 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_19 | tiles_qc8r_tiles_t18_19 | drt | 0.2 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_21 | tiles_qc8r_tiles_t18_21 | drt | 0.1 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t22_21 | tiles_qc8r_tiles_t22_21 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t25_4 | tiles_qc8r_tiles_t25_4 | drt | 0.8 | last meaningful line 0.0 h ago (890/890 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t26_21 | tiles_qc8r_tiles_t26_21 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t26_5 | tiles_qc8r_tiles_t26_5 | drt | 0.0 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 5_2_route | 12.8 | drt_violations best 77999 last 77999 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | otc-1293812-2384 | 1293812 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3222920-28782 | 3222920 | - | 5.3 |  | NO-DATA: no log found |  |
| intel2 | otc-504546-24401 | 504546 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-1891515 | s2eco-dp_ot_s81sl_leaf__t1 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | so_1191469_short_547f9d983a | so_1191469_short_547f9d983a | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_22239_pg_10443 | so_22239_pg_10443 | abstract_exact | 1.9 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | so_4085190_pg_2408 | so_4085190_pg_2408 | pg_check | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_608276_ff_45234 | so_608276_ff_45234 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_608276_tt_45234 | so_608276_tt_45234 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-293029-1190 | 293029 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-485219-23489 | 485219 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-510509-29370 | 510509 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-564861-13877 | 564861 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-588228-28905 | 588228 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-777354-31660 | 777354 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-143997 | col_h9_r0_p3__t1 | 5_1_grt | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3632387-20274 | 3632387 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3633824-26594 | 3633824 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3636399-23298 | 3636399 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3628423-29752 | 3628423 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3740288-1272 | 3740288 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_4092243_pg_28471 | so_4092243_pg_28471 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1366375-18239 | 1366375 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1508271-31687 | 1508271 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1611821-31564 | 1611821 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1606244_short_bfd780f152 | so_1606244_short_bfd780f152 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_787714_pg_3663 | so_787714_pg_3663 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1556574-23642 | 1556574 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-194667-19483 | 194667 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-296902-20700 | 296902 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4118106-19303 | 4118106 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4164496-25807 | 4164496 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-6625-1764 | 6625 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 10.5 | drt_violations best 551 last 2066 rows 18 | before-window best 85179, window best 551 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 7.7 | overflow best 0.2497 last 0.3535 rows 2362 | before-window best 0.3003, window best 0.2497 | PROGRESS: overflow improved 16.8 % in window |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-295960 | col_h9_r1__t1 | abstract_exact | 12.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 5_2_route | 12.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 5_2_route | 12.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | 5_2_route | 12.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 5_2_route | 12.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 11.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | 5_2_route | 11.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | 5_2_route | 10.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 12.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | s2close.queue | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3908676-29028 | 3908676 | s2close.queue | 3.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1409736 | s2eco-dp_col_h9_r1__t1 | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_ctl-988109 | s2eco-dp_hd_ctl | - | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 40.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 39.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-2474885 | ot_s81sl_leaf__t21 | 3_5_place_dp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_1_place_gp_skip_io | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_1_place_gp_skip_io | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3500407 | ot_s81sl_leaf__t37 | 5_2_route | 4.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_1_place_gp_skip_io | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-2316989 | ot_s81sl_leaf__t43 | 5_1_grt | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_1_grt | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_1_place_gp_skip_io | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | 5_2_route | 3.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-197488 | ot_s81sl_leaf__t6 | synth_odb_v | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-720232-378 | 720232 | - | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ppr-dpkit-ot_s81sl_leaf__t27-4101453-1353964 | ppr-dpkit-ot_s81sl_leaf__t27-4101453 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 16.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 12.5 |  | PAUSED: Docker reports the container paused |  |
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
