# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 02:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 69, 'NO-DATA': 17, 'KEEP': 62, 'PROGRESS': 3, 'PAUSED': 110}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 13.0 | overflow best 0.2497 last 0.3526 rows 4224 | before-window best 0.2497, window best 0.3206 | NO-PROGRESS: overflow best 0.3206 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc10 | dpkit-hd_lep0N-4122907 | hd_lep0N | 5_1_grt | 0.8 | grt rounds 1 overflow 5:1115 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 5_2_route | 5.4 | last meaningful line 0.5 h ago (375/376 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 6.8 | drt_violations best 132 last 132 rows 9 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-593520 | hd_lep0N | 3_3_place_gp | 0.4 | overflow best 0.5425 last 0.5425 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2110352 | ot_s81sl_leaf__t44 | 5_2_route | 4.0 | drt_violations best 42280 last 42280 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3040645 | ot_s81sl_leaf__t65 | 5_2_route | 3.6 | last meaningful line 0.5 h ago (318/319 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 7.4 | last meaningful line 3.2 h ago (1532/2537 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1248308-27516 | 1248308 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3870561-26177 | 3870561 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-2685539 | s2eco-dp_cbn_q01 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-1076498 | s2eco-dp_serdes__t1 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 5.8 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-2344235 | s2eco-dp_slw_sc_v1 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t18_20 | tiles_qc8r_tiles_t18_20 | drt | 0.4 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_20 | tiles_qc8r_tiles_t20_20 | drt | 0.3 | last meaningful line 0.0 h ago (556/556 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t20_22 | tiles_qc8r_tiles_t20_22 | drt | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t21_22 | tiles_qc8r_tiles_t21_22 | drt | 0.0 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t22_20 | tiles_qc8r_tiles_t22_20 | drt | 0.3 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t22_21 | tiles_qc8r_tiles_t22_21 | drt | 0.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t22_22 | tiles_qc8r_tiles_t22_22 | drt | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_19 | tiles_qc8r_tiles_t24_19 | drt | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_21 | tiles_qc8r_tiles_t24_21 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_22 | tiles_qc8r_tiles_t24_22 | drt | 0.3 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 1.9 | last meaningful line 0.1 h ago (703/703 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 1.9 | last meaningful line 0.3 h ago (818/818 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 1.6 | last meaningful line 0.2 h ago (1004/1004 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 1.7 | last meaningful line 0.2 h ago (628/628 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t36_19 | tiles_qc8r_tiles_t36_19 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t36_22 | tiles_qc8r_tiles_t36_22 | drt | 0.5 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t37_19 | tiles_qc8r_tiles_t37_19 | drt | 1.0 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t38_20 | tiles_qc8r_tiles_t38_20 | drt | 1.7 | last meaningful line 0.0 h ago (842/842 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t3_20 | tiles_qc8r_tiles_t3_20 | drt | 0.4 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t3_39 | tiles_qc8r_tiles_t3_39 | drt | 0.2 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t40_6 | tiles_qc8r_tiles_t40_6 | drt | 0.2 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_4 | tiles_qc8r_tiles_t50_4 | drt | 0.3 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t5_30 | tiles_qc8r_tiles_t5_30 | drt | 0.4 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t7_24 | tiles_qc8r_tiles_t7_24 | drt | 0.4 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t7_34 | tiles_qc8r_tiles_t7_34 | drt | 0.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t8_22 | tiles_qc8r_tiles_t8_22 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t9_19 | tiles_qc8r_tiles_t9_19 | drt | 0.4 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 1.7 | last meaningful line 0.2 h ago (1011/1011 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 12.8 | drt_violations best 226104 last 226104 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-2098542-15740 | 2098542 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-3524317-26849 | 3524317 | grt | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3467966_ff_30186 | so_3467966_ff_30186 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3467966_tt_30186 | so_3467966_tt_30186 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t21_19 | tiles_qc8r_tiles_t21_19 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t26_20 | tiles_qc8r_tiles_t26_20 | drt | 0.3 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t26_21 | tiles_qc8r_tiles_t26_21 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t33_19 | tiles_qc8r_tiles_t33_19 | drt | 0.3 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 1.4 | last meaningful line 0.1 h ago (699/699 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t36_20 | tiles_qc8r_tiles_t36_20 | drt | 0.9 | last meaningful line 0.0 h ago (711/711 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t36_21 | tiles_qc8r_tiles_t36_21 | drt | 0.9 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t37_20 | tiles_qc8r_tiles_t37_20 | drt | 0.9 | last meaningful line 0.0 h ago (631/631 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t38_19 | tiles_qc8r_tiles_t38_19 | drt | 0.9 | last meaningful line 0.0 h ago (1026/1026 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t3_31 | tiles_qc8r_tiles_t3_31 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t40_13 | tiles_qc8r_tiles_t40_13 | drt | 0.0 | last meaningful line -0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2169148 | s2eco-dp_ot_s81sl_leaf__t1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-2266291 | s2eco-dp_ot_s81sl_leaf__t11 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (81/81 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3720432 | hd_lep0N_w | 5_2_route | 2.6 | drt_violations best 83052 last 83052 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3500407 | ot_s81sl_leaf__t37 | s2close.queue | 9.6 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 7.0 | drt_violations best 38618 last 38618 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (66/66 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t13_22 | tiles_qc8r_tiles_t13_22 | drt | 0.3 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_22 | tiles_qc8r_tiles_t16_22 | drt | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t22_19 | tiles_qc8r_tiles_t22_19 | drt | 0.2 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t34_19 | tiles_qc8r_tiles_t34_19 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t38_21 | tiles_qc8r_tiles_t38_21 | drt | 0.8 | last meaningful line 0.0 h ago (768/768 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t38_22 | tiles_qc8r_tiles_t38_22 | drt | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t3_33 | tiles_qc8r_tiles_t3_33 | drt | 0.0 | last meaningful line -0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t40_1 | tiles_qc8r_tiles_t40_1 | drt | 0.0 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3259143-11574 | 3259143 | s2close.queue | 4.3 | last meaningful line 4.3 h ago (18/18 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2030482 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-2677327 | s2eco-dp_ot_s81sl_leaf__t1 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-3923455 | s2eco-dp_serdes__t12 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-504532 | s2eco-dp_serdes__t16 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-2079287 | s2eco-dp_serdes__t2 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_4154515_short_b7828cdfd2 | so_4154515_short_b7828cdfd2 | stage1 | 0.5 |  | NO-DATA: empty log |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-184547-26725 | 184547 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-184875-29116 | 184875 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-188793-31454 | 188793 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-195922-12694 | 195922 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-221508-30420 | 221508 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-294672-18482 | 294672 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p6__t1__pv082a7609-3480523 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3156211-32400 | 3156211 | win | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | stage1 | 15.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1215003-21514 | 1215003 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1367867-6239 | 1367867 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-325647-27036 | 325647 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_800348_short_980df6e7f6 | so_800348_short_980df6e7f6 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2359123-29458 | 2359123 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3366858-3299 | 3366858 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3459425-21085 | 3459425 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3482637-32433 | 3482637 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3522019-2811 | 3522019 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3524269-16388 | 3524269 | defswap | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3303205_short_ca6722e68a | so_3303205_short_ca6722e68a | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1527542-29704 | 1527542 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2420830_pg_88791 | so_2420830_pg_88791 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2380905-24062 | 2380905 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2388562-18505 | 2388562 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2722477-6161 | 2722477 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2729941-14251 | 2729941 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2750693-15852 | 2750693 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2785301-22102 | 2785301 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2865212-20049 | 2865212 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3415772-14110 | 3415772 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1794576_pg_733 | so_1794576_pg_733 | - | 0.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | so_3293807_short_199d17ced6 | so_3293807_short_199d17ced6 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 17.9 | drt_violations best 3262 last 3262 rows 2 | before-window best 51127, window best 3262 | PROGRESS: drt_violations improved 93.6 % in window |  |
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 15.8 | drt_violations best 551 last 863 rows 22 | before-window best 652, window best 551 | PROGRESS: drt_violations improved 15.5 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | 5_2_route | 8.9 | drt_violations best 41490 last 41490 rows 1 | before-window best 41490, window best 41490 | PROGRESS: drt_violations: active iteration at 12512 < best completed total 41490 (in-itera |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-253542 | col_h10_r2__t1 | 3_3_place_gp | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 1_synth | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-1911087 | ot_s81sl_leaf__t17 | 5_2_route | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3653095 | ot_s81sl_leaf__t24 | 5_2_route | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-4175093 | ot_s81sl_leaf__t60 | 5_1_grt | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-2073335 | ot_s81sl_leaf__t68 | 5_2_route | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3219828 | ot_s81sl_leaf__t71 | 5_2_route | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 4_1_cts | 6.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 7.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-3930398 | s2eco-dp_cbn_q01 | s2close.queue | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-2854064 | s2eco-dp_sle_st_a_v2 | s2close.queue | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t39_11 | tiles_qc8r_tiles_t39_11 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t3_37 | tiles_qc8r_tiles_t3_37 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t40_26 | tiles_qc8r_tiles_t40_26 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t42_9 | tiles_qc8r_tiles_t42_9 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t43_5 | tiles_qc8r_tiles_t43_5 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t44_16 | tiles_qc8r_tiles_t44_16 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t5_8 | tiles_qc8r_tiles_t5_8 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t6_34 | tiles_qc8r_tiles_t6_34 | drt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | acl-1579780 | acl | s2close.queue14 | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 15.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 4_1_cts | 0.5 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-914905 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | otc-1065743-16899 | 1065743 | s2close.queue | 4.4 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 7.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | s2close.queue | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3077069-6638 | 3077069 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 9.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-670216 | s2eco-dp_hd_lep0N_w | - | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 45.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 44.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 5_2_route | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v6-2187679 | kv3_hgi_v6 | 5_2_route | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-12919 | kv3_hgi_v7 | 5_2_route | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | 5_2_route | 4.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-2928068 | ot_s81sl_leaf__t11 | 5_2_route | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-1193768 | ot_s81sl_leaf__t17 | 5_2_route | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | physloop-cong-rep-3722234 | physloop-cong-rep | 3_5_place_dp | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | placekv-spreadB-place | placekv-spreadB-place | 3_5_place_dp | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_cbn_q00__cld7bf7197-1890062 | s2eco-dp_cbn_q00 | - | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-3347709 | s2eco-dp_ot_s81sl_leaf__t42 | - | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3339246 | s2eco-dp_ot_s81sl_leaf__t51 | - | 3.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-591678 | s2eco-dp_ot_s81sl_leaf__t58 | - | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2632013 | s2eco-dp_ot_s81sl_leaf__t60 | - | 3.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2757984 | s2eco-dp_ot_s81sl_leaf__t60 | - | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1806980 | s2eco-dp_slw_fe_v1 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-ageom-kw-ot-s81sl-leaf--t3-dump-3006149 | ot-s81sl-leaf--t3-dump | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407-1601119 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407 | s2close.queue | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t6-2756140-1186999 | ap-render-dpkit-ot_s81sl_leaf__t6-2756140 | dump | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 1_1_yosys_canonicalize | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-746223 | ot_s81sl_leaf__t10 | 5_2_route | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 9.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_1_grt | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | 5_2_route | 5.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-400442 | ot_s81sl_leaf__t32 | 3_3_place_gp | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-52246 | ot_s81sl_leaf__t39 | 5_2_route | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_2_route | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_1_grt | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-416048 | ot_s81sl_leaf__t53 | 5_2_route | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 8.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-2446291 | ot_s81sl_leaf__t59 | 5_2_route | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-714051 | ot_s81sl_leaf__t74 | 5_2_route | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_3_place_gp | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2101527-4356 | 2101527 | - | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2103869-15322 | 2103869 | - | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3692748-4466 | 3692748 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3692879-18644 | 3692879 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693241-6908 | 3693241 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693309-9220 | 3693309 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693484-20203 | 3693484 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693688-30300 | 3693688 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694064-19995 | 3694064 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694382-4342 | 3694382 | pv387_merged_31 | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-1424064 | s2eco-dp_hd_spn_end | - | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-2997221 | s2eco-dp_hd_st_n3_turn | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 22.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 17.7 |  | PAUSED: Docker reports the container paused |  |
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
