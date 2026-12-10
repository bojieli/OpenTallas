# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 04:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 113, 'NO-DATA': 19, 'KEEP': 72, 'PROGRESS': 7, 'PAUSED': 101}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 15.0 | overflow best 0.2497 last 0.3475 rows 4859 | before-window best 0.2497, window best 0.3231 | NO-PROGRESS: overflow best 0.3231 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 5_2_route | 7.4 | drt_violations best 60656 last 60656 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-2436511 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.2 | overflow best 0.6396 last 0.6396 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2607310 | hd_lep0N | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (9830/9830 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 8.8 | drt_violations best 114 last 118 rows 20 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3421413 | hd_lep0N | 3_3_place_gp | 0.5 | overflow best 0.5458 last 0.5458 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3653095 | ot_s81sl_leaf__t24 | abstract_exact | 6.5 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 9.4 | last meaningful line 5.2 h ago (1532/2539 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 9.4 | last meaningful line 0.3 h ago (1533/1535 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2898268 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.9 | overflow best 0.2278 last 0.2278 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 3.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3870561-26177 | 3870561 | s2close.queue | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | so_2673322_pg_63410 | so_2673322_pg_63410 | pg_check | 0.3 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3479298_ff_79436 | so_3479298_ff_79436 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3479298_tt_79436 | so_3479298_tt_79436 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3624806_short_16b6fad568 | so_3624806_short_16b6fad568 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2629334 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.4 | repair_Viol best 4031 last 4031 rows 744 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1422606 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 1.4 | overflow best 0.3825 last 0.4335 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 8.1 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | otc-2686036-26655 | 2686036 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2686052-8024 | 2686052 | ot_s81hd_mesh_estrip | 0.4 | last meaningful line 0.4 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2686068-26084 | 2686068 | ot_s81hd_mesh_estrip | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_2768868_short_1d434756a7 | so_2768868_short_1d434756a7 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t47_2 | tiles_qc8r_tiles_t47_2 | drt | 0.2 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t47_34 | tiles_qc8r_tiles_t47_34 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t49_19 | tiles_qc8r_tiles_t49_19 | drt | 0.2 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t49_2 | tiles_qc8r_tiles_t49_2 | drt | 0.4 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t4_10 | tiles_qc8r_tiles_t4_10 | drt | 0.2 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t4_24 | tiles_qc8r_tiles_t4_24 | drt | 0.4 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t4_38 | tiles_qc8r_tiles_t4_38 | drt | 0.4 | last meaningful line 0.0 h ago (616/616 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t50_15 | tiles_qc8r_tiles_t50_15 | drt | 0.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t50_9 | tiles_qc8r_tiles_t50_9 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t51_24 | tiles_qc8r_tiles_t51_24 | drt | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t51_39 | tiles_qc8r_tiles_t51_39 | drt | 0.2 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_17 | tiles_qc8r_tiles_t5_17 | drt | 0.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_19 | tiles_qc8r_tiles_t5_19 | drt | 0.0 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_27 | tiles_qc8r_tiles_t5_27 | drt | 0.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_40 | tiles_qc8r_tiles_t5_40 | drt | 0.1 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t7_22 | tiles_qc8r_tiles_t7_22 | drt | 0.0 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t8_11 | tiles_qc8r_tiles_t8_11 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t8_34 | tiles_qc8r_tiles_t8_34 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t9_32 | tiles_qc8r_tiles_t9_32 | drt | 0.2 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-4093472 | hd_lep0N | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | abstract_exact | 19.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3489814-6129 | 3489814 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-39984-31859 | 39984 | m8 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-2344235 | s2eco-dp_slw_sc_v1 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 1.9 | last meaningful line 0.1 h ago (707/707 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 1.9 | last meaningful line 0.3 h ago (818/818 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 1.6 | last meaningful line 0.1 h ago (1006/1006 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 1.7 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t38_20 | tiles_qc8r_tiles_t38_20 | drt | 1.7 | last meaningful line 0.0 h ago (832/832 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t44_38 | tiles_qc8r_tiles_t44_38 | drt | 0.6 | last meaningful line 0.0 h ago (697/697 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t46_32 | tiles_qc8r_tiles_t46_32 | drt | 0.3 | last meaningful line 0.0 h ago (599/599 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_11 | tiles_qc8r_tiles_t47_11 | drt | 0.1 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_13 | tiles_qc8r_tiles_t47_13 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_16 | tiles_qc8r_tiles_t47_16 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_24 | tiles_qc8r_tiles_t47_24 | drt | 0.3 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t48_11 | tiles_qc8r_tiles_t48_11 | drt | 0.2 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t48_25 | tiles_qc8r_tiles_t48_25 | drt | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t48_27 | tiles_qc8r_tiles_t48_27 | drt | 0.2 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t48_28 | tiles_qc8r_tiles_t48_28 | drt | 0.2 | last meaningful line 0.0 h ago (330/330 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_11 | tiles_qc8r_tiles_t49_11 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_16 | tiles_qc8r_tiles_t49_16 | drt | 0.0 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_30 | tiles_qc8r_tiles_t49_30 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_33 | tiles_qc8r_tiles_t49_33 | drt | 0.0 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t49_37 | tiles_qc8r_tiles_t49_37 | drt | 0.0 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_11 | tiles_qc8r_tiles_t4_11 | drt | 0.0 | last meaningful line -0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_21 | tiles_qc8r_tiles_t4_21 | drt | 0.7 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t4_33 | tiles_qc8r_tiles_t4_33 | drt | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_14 | tiles_qc8r_tiles_t50_14 | drt | 0.2 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_19 | tiles_qc8r_tiles_t50_19 | drt | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_21 | tiles_qc8r_tiles_t50_21 | drt | 0.7 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_30 | tiles_qc8r_tiles_t50_30 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t51_32 | tiles_qc8r_tiles_t51_32 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t7_40 | tiles_qc8r_tiles_t7_40 | drt | 0.3 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t9_20 | tiles_qc8r_tiles_t9_20 | drt | 1.7 | last meaningful line 0.2 h ago (1011/1011 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 3_5_place_dp | 2.7 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-ot_qwen_tp8_pv_join_t__172.8x172.8_fR180_-1646243 | kvcore-ot_qwen_tp8_pv_join_t__172.8x172.8_fR180_ | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (200/336 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | kvcore-qkd_hr_core_tx__164.16x164.16_-1286509 | kvcore-qkd_hr_core_tx__164.16x164.16_ | 1_2_yosys | 0.8 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | kvcore-qkd_kvs_ctl__371.52x371.52_-1678962 | kvcore-qkd_kvs_ctl__371.52x371.52_ | 5_2_route | 0.5 | last meaningful line 0.0 h ago (1118/1118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1447339-5646 | 1447339 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-2098542-15740 | 2098542 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-2241620-12799 | 2241620 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_fe_v2-1852510 | s2eco-dp_sle_fe_v2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__cl5ea486db-1389248 | s2eco-dp_sle_su_l1 | route | 0.7 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1389792 | s2eco-dp_slw_su_l1 | route | 0.7 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__clcc9d0155-2371972 | s2eco-dp_slw_su_l1 | route | 0.0 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 1.4 | last meaningful line 0.1 h ago (695/695 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t47_18 | tiles_qc8r_tiles_t47_18 | drt | 0.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t47_22 | tiles_qc8r_tiles_t47_22 | drt | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_15 | tiles_qc8r_tiles_t48_15 | drt | 0.2 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_33 | tiles_qc8r_tiles_t48_33 | drt | 0.1 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t48_36 | tiles_qc8r_tiles_t48_36 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_26 | tiles_qc8r_tiles_t49_26 | drt | 0.1 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_28 | tiles_qc8r_tiles_t49_28 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_29 | tiles_qc8r_tiles_t49_29 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_40 | tiles_qc8r_tiles_t49_40 | drt | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t49_41 | tiles_qc8r_tiles_t49_41 | drt | 0.0 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-2187679 | kv3_hgi_v6 | 5_2_route | 4.9 | drt_violations best 46484 last 46484 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-12919 | kv3_hgi_v7 | 5_2_route | 4.6 | last meaningful line 0.2 h ago (430/431 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-2928068 | ot_s81sl_leaf__t11 | 5_2_route | 3.9 | last meaningful line 0.1 h ago (288/289 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-1193768 | ot_s81sl_leaf__t17 | 5_2_route | 4.4 | drt_violations best 44306 last 44306 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.0 | last meaningful line 3.8 h ago (1490/2497 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | otc-1339523-4145 | 1339523 | 5_2_route | 0.1 | drt_violations best 9962 last 9962 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 4.8 | last meaningful line 4.8 h ago (62/62 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | physloop-cong-rep-3722234 | physloop-cong-rep | 5_1_grt | 6.6 | last meaningful line 0.1 h ago (330/344 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2169148 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-2266291 | s2eco-dp_ot_s81sl_leaf__t11 | s2close.queue | 4.9 | last meaningful line 4.8 h ago (81/81 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3720432 | hd_lep0N_w | 5_2_route | 4.6 | drt_violations best 1413 last 1413 rows 6 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-416048 | ot_s81sl_leaf__t53 | 5_2_route | 6.6 | drt_violations best 41897 last 41897 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2761216 | svc_hi_dsdv_svc_rs__t3_rs | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 3.7 | last meaningful line 3.5 h ago (66/66 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | so_2673033_short_41592b94af | so_2673033_short_41592b94af | abstract_exact | 0.3 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t44_23 | tiles_qc8r_tiles_t44_23 | drt | 0.6 | last meaningful line 0.0 h ago (622/622 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t46_30 | tiles_qc8r_tiles_t46_30 | drt | 0.4 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t47_4 | tiles_qc8r_tiles_t47_4 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t48_7 | tiles_qc8r_tiles_t48_7 | drt | 0.1 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1365540-1239 | 1365540 | route | 0.0 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2596681-3150 | 2596681 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-3258903 | s2eco-dp_cbf_q00_s2 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-2677327 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-3923455 | s2eco-dp_serdes__t12 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-2079287 | s2eco-dp_serdes__t2 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | so_2936321_pg_30772 | so_2936321_pg_30772 | pg_check | 0.5 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_4154515_pg_26822 | so_4154515_pg_26822 | - | 1.7 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2881069-29432 | 2881069 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2887974-26363 | 2887974 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2898789-19324 | 2898789 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3459157-24792 | 3459157 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3460223-16048 | 3460223 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3461372-18896 | 3461372 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4024378-5984 | 4024378 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_1_grt | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 4_1_cts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p6__t1__pv082a7609-3480523 | col_h9_r0_p6__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2687412-105 | 2687412 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2687914-3806 | 2687914 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2688225-3120 | 2688225 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3006372-19462 | 3006372 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-3003342 | col_h9_r1__t1 | 3_5_place_dp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-914905 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1808495-22621 | 1808495 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2445852-5494 | 2445852 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-325647-27036 | 325647 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3762461_pg_88850 | so_3762461_pg_88850 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_4012485_short_f17e610461 | so_4012485_short_f17e610461 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1777213 | col_h10_r0_p4__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2093855 | col_h9_r0_p1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-908431 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-123115-16892 | 123115 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2347072-25441 | 2347072 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-74545-26391 | 74545 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1896854_pg_58507 | so_1896854_pg_58507 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1946228_pg_49684 | so_1946228_pg_49684 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1993042_pg_63104 | so_1993042_pg_63104 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r1__t1__cld01bb4ae-3375838 | col_h10_r1__t1 | 3_5_place_dp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3368894 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3432959-17994 | 3432959 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3595580-10473 | 3595580 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4166825-22197 | 4166825 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-524742-17656 | 524742 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-851966-15417 | 851966 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2332227_pg_51536 | so_2332227_pg_51536 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2377050_pg_15406 | so_2377050_pg_15406 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3015895_short_199d17ced6 | so_3015895_short_199d17ced6 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3298314_short_72276405c4 | so_3298314_short_72276405c4 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-853577-13935 | 853577 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2110352 | ot_s81sl_leaf__t44 | 5_2_route | 6.0 | drt_violations best 0 last 0 rows 15 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 17.8 | last meaningful line 0.5 h ago (289/290 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 14.8 | drt_violations best 70316 last 70316 rows 2 | before-window best 226104, window best 70316 | PROGRESS: drt_violations improved 68.9 % in window |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 5_2_route | 7.5 | drt_violations best 9962 last 9962 rows 2 | before-window best 58478, window best 9962 | PROGRESS: drt_violations improved 83.0 % in window |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | 5_2_route | 6.1 | drt_violations best 102600 last 102600 rows 1 | before-window best 102600, window best 102600 | PROGRESS: drt_violations: active iteration at 17725 < best completed total 102600 (in-iter |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | abstract_exact | 10.9 | last meaningful line 2.7 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 9.0 | drt_violations best 5210 last 5210 rows 2 | before-window best 38618, window best 5210 | PROGRESS: drt_violations improved 86.5 % in window |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-253542 | col_h10_r2__t1 | 5_2_route | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 4_1_cts | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 4_1_cts | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-3462309 | ot_s81sl_leaf__t16 | 3_1_place_gp_skip_io | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-1911087 | ot_s81sl_leaf__t17 | 5_2_route | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2439242 | ot_s81sl_leaf__t60 | 5_2_route | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3040645 | ot_s81sl_leaf__t65 | 5_2_route | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3219828 | ot_s81sl_leaf__t71 | 5_2_route | 6.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 5_1_grt | 8.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-3930398 | s2eco-dp_cbn_q01 | s2close.queue | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-2854064 | s2eco-dp_sle_st_a_v2 | s2close.queue | 5.7 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | tiles_qc8r_tiles_t44_16 | tiles_qc8r_tiles_t44_16 | drt | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 4_1_cts | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-hd_ctl-2280558 | hd_ctl | 5_1_grt | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1065743-16899 | 1065743 | s2close.queue | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | s2close.queue | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3077069-6638 | 3077069 | s2close.queue | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3738728-30430 | 3738728 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3787450-31708 | 3787450 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3915543-8844 | 3915543 | abstract_exact | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 11.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 47.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 46.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-161282-27072 | 161282 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1622000-27643 | 1622000 | eco.otrun | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2166311-9412 | 2166311 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1509875-8882 | 1509875 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_cbn_q00__cld7bf7197-1890062 | s2eco-dp_cbn_q00 | - | 5.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3339246 | s2eco-dp_ot_s81sl_leaf__t51 | - | 5.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-591678 | s2eco-dp_ot_s81sl_leaf__t58 | - | 6.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2632013 | s2eco-dp_ot_s81sl_leaf__t60 | - | 5.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2757984 | s2eco-dp_ot_s81sl_leaf__t60 | - | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1806980 | s2eco-dp_slw_fe_v1 | - | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-ageom-kw-ot-s81sl-leaf--t3-dump-3006149 | ot-s81sl-leaf--t3-dump | - | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407-1601119 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407 | s2close.queue | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t6-2756140-1186999 | ap-render-dpkit-ot_s81sl_leaf__t6-2756140 | 5_1_grt | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_host_e-2000553 | hd_host_e | 5_1_grt | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_tile-438988 | hd_tile | 4_1_cts | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 1_1_yosys_canonicalize | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-746223 | ot_s81sl_leaf__t10 | 5_2_route | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 11.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_1_grt | 3.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | 5_2_route | 7.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 8.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 9.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-400442 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-52246 | ot_s81sl_leaf__t39 | 5_2_route | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_2_route | 8.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_1_grt | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 9.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 10.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-2446291 | ot_s81sl_leaf__t59 | 5_2_route | 7.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-714051 | ot_s81sl_leaf__t74 | 5_2_route | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_3_place_gp | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2103869-15322 | 2103869 | - | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2905639-25915 | 2905639 | swap-and-interface | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3084255-29011 | 3084255 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3613526-16504 | 3613526 | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3632309-32551 | 3632309 | scan | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693309-9220 | 3693309 | pv387_merged_3 | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694064-19995 | 3694064 | pv387_merged_3 | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694382-4342 | 3694382 | pv387_merged_3 | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-652688-26874 | 652688 | s2close.queue | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_host_e-186520 | s2eco-dp_hd_host_e | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-1424064 | s2eco-dp_hd_spn_end | - | 3.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-2997221 | s2eco-dp_hd_st_n3_turn | - | 2.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 24.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 19.7 |  | PAUSED: Docker reports the container paused |  |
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
