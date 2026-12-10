# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 119, 'NO-DATA': 25, 'KEEP': 61, 'PROGRESS': 6, 'PAUSED': 107}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 15.2 | overflow best 0.2497 last 0.3437 rows 4931 | before-window best 0.2497, window best 0.3231 | NO-PROGRESS: overflow best 0.3231 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 5_2_route | 7.7 | drt_violations best 60656 last 60656 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-2436511 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.3019 last 0.3019 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2607310 | hd_lep0N | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (9897/9897 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 9.1 | drt_violations best 114 last 118 rows 21 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3421413 | hd_lep0N | 3_3_place_gp | 0.7 | overflow best 0.228 last 0.245 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3653095 | ot_s81sl_leaf__t24 | abstract_exact | 6.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2110352 | ot_s81sl_leaf__t44 | s2close.queue | 6.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 5_1_grt | 8.4 | last meaningful line 1.3 h ago (287/1292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 9.7 | last meaningful line 5.5 h ago (1532/2539 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 9.7 | last meaningful line 0.4 h ago (1533/1535 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2898268 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 3.5 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-3870529 | s2eco-dp_kv3_hgi_v5 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2673322_pg_63410 | so_2673322_pg_63410 | pg_check | 0.5 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_3479298_ff_79436 | so_3479298_ff_79436 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3479298_tt_79436 | so_3479298_tt_79436 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3624806_pg_85004 | so_3624806_pg_85004 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2629334 | svc_hi_dsdv_svc_rs__t5_att | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1422606 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 1.6 | overflow best 0.1992 last 0.1992 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 8.3 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | otc-2686036-26655 | 2686036 | ot_s81hd_mesh_estrip | 0.6 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2686052-8024 | 2686052 | ot_s81hd_mesh_estrip | 0.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2686068-26084 | 2686068 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3253339-29930 | 3253339 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | tiles_qc8r_tiles_t49_2 | tiles_qc8r_tiles_t49_2 | drt | 0.6 | last meaningful line 0.0 h ago (884/884 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t4_36 | tiles_qc8r_tiles_t4_36 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t50_15 | tiles_qc8r_tiles_t50_15 | drt | 0.4 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t50_2 | tiles_qc8r_tiles_t50_2 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t50_33 | tiles_qc8r_tiles_t50_33 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t51_11 | tiles_qc8r_tiles_t51_11 | drt | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t51_33 | tiles_qc8r_tiles_t51_33 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_15 | tiles_qc8r_tiles_t5_15 | drt | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_19 | tiles_qc8r_tiles_t5_19 | drt | 0.3 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_27 | tiles_qc8r_tiles_t5_27 | drt | 0.4 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t6_31 | tiles_qc8r_tiles_t6_31 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t7_1 | tiles_qc8r_tiles_t7_1 | drt | 0.1 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t7_20 | tiles_qc8r_tiles_t7_20 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t7_22 | tiles_qc8r_tiles_t7_22 | drt | 0.3 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t7_4 | tiles_qc8r_tiles_t7_4 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t7_5 | tiles_qc8r_tiles_t7_5 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t8_20 | tiles_qc8r_tiles_t8_20 | drt | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_29 | tiles_qc8r_tiles_t9_29 | drt | 0.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_32 | tiles_qc8r_tiles_t9_32 | drt | 0.4 | last meaningful line 0.0 h ago (761/761 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_35 | tiles_qc8r_tiles_t9_35 | drt | 0.2 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-105930 | hd_lep0N | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | abstract_exact | 20.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-286695-19129 | 286695 | drt | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-310801-24881 | 310801 | drt.fresh-session | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-2344235 | s2eco-dp_slw_sc_v1 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc14 | tiles_private-reseat-eastern-clock_cut_plan | tiles_private-reseat-eastern-clock_cut_plan | plan | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 1.8 | last meaningful line 0.2 h ago (1008/1008 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 2.0 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t38_20 | tiles_qc8r_tiles_t38_20 | drt | 1.9 | last meaningful line 0.0 h ago (952/952 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_39 | tiles_qc8r_tiles_t47_39 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_42 | tiles_qc8r_tiles_t47_42 | drt | 0.0 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_9 | tiles_qc8r_tiles_t47_9 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t48_40 | tiles_qc8r_tiles_t48_40 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_11 | tiles_qc8r_tiles_t49_11 | drt | 0.4 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_16 | tiles_qc8r_tiles_t49_16 | drt | 0.3 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_20 | tiles_qc8r_tiles_t49_20 | drt | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_25 | tiles_qc8r_tiles_t49_25 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_8 | tiles_qc8r_tiles_t49_8 | drt | 0.2 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_0 | tiles_qc8r_tiles_t4_0 | drt | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_11 | tiles_qc8r_tiles_t4_11 | drt | 0.3 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_2 | tiles_qc8r_tiles_t4_2 | drt | 0.2 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_20 | tiles_qc8r_tiles_t4_20 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_13 | tiles_qc8r_tiles_t50_13 | drt | 0.1 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_16 | tiles_qc8r_tiles_t50_16 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_19 | tiles_qc8r_tiles_t50_19 | drt | 0.3 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_21 | tiles_qc8r_tiles_t50_21 | drt | 0.9 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_26 | tiles_qc8r_tiles_t50_26 | drt | 0.0 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_30 | tiles_qc8r_tiles_t50_30 | drt | 0.3 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_35 | tiles_qc8r_tiles_t50_35 | drt | 0.0 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t51_29 | tiles_qc8r_tiles_t51_29 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t6_35 | tiles_qc8r_tiles_t6_35 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t7_3 | tiles_qc8r_tiles_t7_3 | drt | 0.0 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t8_4 | tiles_qc8r_tiles_t8_4 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 1.9 | last meaningful line 0.2 h ago (1013/1013 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t9_26 | tiles_qc8r_tiles_t9_26 | drt | 0.1 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2481380 | kv3_hub_Wi | port_bind | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | kvcore-ot_qwen_tp8_pv_join_t__172.8x172.8_fR180_-1646243 | kvcore-ot_qwen_tp8_pv_join_t__172.8x172.8_fR180_ | 5_2_route | 0.8 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvcore-qkd_hr_core_tx__164.16x164.16_-1286509 | kvcore-qkd_hr_core_tx__164.16x164.16_ | 3_3_place_gp | 1.0 | overflow best 0.3198 last 0.401 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvcore-qkd_kvs_ctl__371.52x371.52_-2844647 | kvcore-qkd_kvs_ctl__371.52x371.52_ | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (487/487 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2098542-15740 | 2098542 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2241620-12799 | 2241620 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2471483-6313 | 2471483 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2684050-7234 | 2684050 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_fe_v2-1852510 | s2eco-dp_sle_fe_v2 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__cl5ea486db-1389248 | s2eco-dp_sle_su_l1 | route | 1.0 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1389792 | s2eco-dp_slw_su_l1 | route | 1.0 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__clcc9d0155-2371972 | s2eco-dp_slw_su_l1 | route | 0.3 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 1.6 | last meaningful line 0.1 h ago (699/699 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t47_14 | tiles_qc8r_tiles_t47_14 | drt | 0.2 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t47_22 | tiles_qc8r_tiles_t47_22 | drt | 0.3 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t47_41 | tiles_qc8r_tiles_t47_41 | drt | 0.0 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_12 | tiles_qc8r_tiles_t48_12 | drt | 0.2 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_21 | tiles_qc8r_tiles_t48_21 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_22 | tiles_qc8r_tiles_t48_22 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_23 | tiles_qc8r_tiles_t48_23 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_8 | tiles_qc8r_tiles_t48_8 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_29 | tiles_qc8r_tiles_t49_29 | drt | 0.3 | last meaningful line 0.0 h ago (572/572 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_40 | tiles_qc8r_tiles_t49_40 | drt | 0.3 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-2187679 | kv3_hgi_v6 | 5_2_route | 5.2 | drt_violations best 46484 last 46484 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-12919 | kv3_hgi_v7 | 5_2_route | 4.8 | drt_violations best 53747 last 53747 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-2928068 | ot_s81sl_leaf__t11 | 5_2_route | 4.2 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-1193768 | ot_s81sl_leaf__t17 | 5_2_route | 4.6 | drt_violations best 44306 last 44306 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.2 | last meaningful line 4.0 h ago (1490/2497 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 5.0 | last meaningful line 5.0 h ago (62/62 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | physloop-cong-rep-3722234 | physloop-cong-rep | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (345/347 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2169148 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-2266291 | s2eco-dp_ot_s81sl_leaf__t11 | s2close.queue | 5.2 | last meaningful line 5.0 h ago (81/81 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | so_1653472_ff_31734 | so_1653472_ff_31734 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_1653472_tt_31734 | so_1653472_tt_31734 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_lep0N_w-3720432 | hd_lep0N_w | 5_2_route | 4.9 | drt_violations best 1200 last 1200 rows 8 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-416048 | ot_s81sl_leaf__t53 | 5_2_route | 6.8 | drt_violations best 41897 last 41897 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2761216 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.5 | overflow best 0.6541 last 0.6568 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 3.9 | last meaningful line 3.8 h ago (66/66 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | so_2673033_pg_36795 | so_2673033_pg_36795 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t47_33 | tiles_qc8r_tiles_t47_33 | drt | 0.2 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t47_6 | tiles_qc8r_tiles_t47_6 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t48_18 | tiles_qc8r_tiles_t48_18 | drt | 0.1 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t49_14 | tiles_qc8r_tiles_t49_14 | drt | 0.2 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t49_21 | tiles_qc8r_tiles_t49_21 | drt | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t49_34 | tiles_qc8r_tiles_t49_34 | drt | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t49_36 | tiles_qc8r_tiles_t49_36 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t49_38 | tiles_qc8r_tiles_t49_38 | drt | 0.2 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t4_12 | tiles_qc8r_tiles_t4_12 | drt | 0.2 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t50_28 | tiles_qc8r_tiles_t50_28 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-3258903 | s2eco-dp_cbf_q00_s2 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-2677327 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-3923455 | s2eco-dp_serdes__t12 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-2079287 | s2eco-dp_serdes__t2 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | so_1536718_ff_41699 | so_1536718_ff_41699 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_1536718_tt_41699 | so_1536718_tt_41699 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2936321_pg_30772 | so_2936321_pg_30772 | pg_check | 0.7 | last meaningful line 0.5 h ago (35/35 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_4154515_pg_26822 | so_4154515_pg_26822 | - | 1.9 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-253542 | col_h10_r2__t1 | 5_2_route | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3459157-24792 | 3459157 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3460223-16048 | 3460223 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3461372-18896 | 3461372 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4065455-5516 | 4065455 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4066442-23565 | 4066442 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_1_grt | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 3_5_place_dp | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p6__t1__pv082a7609-3480523 | col_h9_r0_p6__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2687412-105 | 2687412 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2687914-3806 | 2687914 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2688225-3120 | 2688225 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3127472_short_7e6edf9eeb | so_3127472_short_7e6edf9eeb | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-914905 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1808495-22621 | 1808495 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-208628-28595 | 208628 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2445852-5494 | 2445852 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-321351-2700 | 321351 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-325647-27036 | 325647 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1777213 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2093855 | col_h9_r0_p1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3368894 | col_h9_r0_p5__t1 | 3_4_place_resized | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3432959-17994 | 3432959 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3595580-10473 | 3595580 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3668267-7643 | 3668267 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3693664-8969 | 3693664 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3698167-19993 | 3698167 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3729411-32726 | 3729411 | winroute | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3925125-21887 | 3925125 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3925932-2194 | 3925932 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2199108-24475 | 2199108 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 18.0 | last meaningful line 0.2 h ago (291/292 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 15.1 | drt_violations best 70316 last 70316 rows 2 | before-window best 226104, window best 70316 | PROGRESS: drt_violations improved 68.9 % in window |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 5_2_route | 7.8 | drt_violations best 9962 last 9962 rows 2 | before-window best 58478, window best 9962 | PROGRESS: drt_violations improved 83.0 % in window |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | 5_2_route | 6.4 | drt_violations best 11447 last 11447 rows 2 | before-window best 102600, window best 11447 | PROGRESS: drt_violations improved 88.8 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | abstract_exact | 11.2 | last meaningful line 0.2 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 9.2 | drt_violations best 5210 last 5210 rows 2 | before-window best 38618, window best 5210 | PROGRESS: drt_violations improved 86.5 % in window |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 4_1_cts | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 4_1_cts | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-3462309 | ot_s81sl_leaf__t16 | 3_3_place_gp | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-1911087 | ot_s81sl_leaf__t17 | 5_2_route | 6.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2439242 | ot_s81sl_leaf__t60 | 5_2_route | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3040645 | ot_s81sl_leaf__t65 | 5_2_route | 5.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3219828 | ot_s81sl_leaf__t71 | 5_2_route | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4070200-29786 | 4070200 | stage1 | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4129279-24920 | 4129279 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4140138-11615 | 4140138 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-3930398 | s2eco-dp_cbn_q01 | s2close.queue | 5.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-2854064 | s2eco-dp_sle_st_a_v2 | s2close.queue | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | tiles_qc8r_tiles_t44_16 | tiles_qc8r_tiles_t44_16 | drt | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 4_1_cts | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-hd_ctl-2280558 | hd_ctl | 5_1_grt | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1065743-16899 | 1065743 | s2close.queue | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | s2close.queue | 9.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-228325-21535 | 228325 | - | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3077069-6638 | 3077069 | s2close.queue | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3738728-30430 | 3738728 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3787450-31708 | 3787450 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3915543-8844 | 3915543 | abstract_exact | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 10.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 47.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 47.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-123115-16892 | 123115 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-161282-27072 | 161282 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1622000-27643 | 1622000 | eco.otrun | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2166311-9412 | 2166311 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2347072-25441 | 2347072 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2458889-21287 | 2458889 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2459227-2674 | 2459227 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2500742-21462 | 2500742 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-74545-26391 | 74545 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-dpkit-ot_s81sl_leaf__t11-2928068-1544038 | ap-render-dpkit-ot_s81sl_leaf__t11-2928068 | 5_2_route | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_cbn_q00__cld7bf7197-1890062 | s2eco-dp_cbn_q00 | - | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3339246 | s2eco-dp_ot_s81sl_leaf__t51 | - | 5.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-591678 | s2eco-dp_ot_s81sl_leaf__t58 | - | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2632013 | s2eco-dp_ot_s81sl_leaf__t60 | - | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2757984 | s2eco-dp_ot_s81sl_leaf__t60 | - | 5.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1806980 | s2eco-dp_slw_fe_v1 | - | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-ageom-kw-ot-s81sl-leaf--t3-dump-3006149 | ot-s81sl-leaf--t3-dump | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407-1601119 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407 | s2close.queue | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t6-2756140-1186999 | ap-render-dpkit-ot_s81sl_leaf__t6-2756140 | 5_1_grt | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-qc-cbx899h-rebound-3681861 | ap-render-qc-cbx899h-rebound | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_host_e-2000553 | hd_host_e | 5_1_grt | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_tile-438988 | hd_tile | 4_1_cts | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 1_1_yosys_canonicalize | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-746223 | ot_s81sl_leaf__t10 | 5_2_route | 6.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 11.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_1_grt | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | 5_2_route | 7.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-400442 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-52246 | ot_s81sl_leaf__t39 | 5_2_route | 7.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_2_route | 8.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_1_grt | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 9.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-2446291 | ot_s81sl_leaf__t59 | 5_2_route | 7.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-714051 | ot_s81sl_leaf__t74 | 5_2_route | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_3_place_gp | 6.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2905639-25915 | 2905639 | swap-and-interface | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3613526-16504 | 3613526 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3693309-9220 | 3693309 | pv387_merged_3 | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694064-19995 | 3694064 | pv387_merged_3 | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694382-4342 | 3694382 | pv387_merged_3 | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-652688-26874 | 652688 | s2close.queue | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_host_e-186520 | s2eco-dp_hd_host_e | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-1424064 | s2eco-dp_hd_spn_end | - | 3.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-2997221 | s2eco-dp_hd_st_n3_turn | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 24.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 20.0 |  | PAUSED: Docker reports the container paused |  |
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
