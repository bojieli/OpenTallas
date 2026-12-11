# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 64, 'NO-DATA': 40, 'KEEP': 46, 'PROGRESS': 6, 'PAUSED': 70}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 31.6 | drt_violations best 964 last 1532 rows 23 | before-window best 964, window best 1532 | NO-PROGRESS: drt_violations best 1532 vs 964 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc10 | acl-3852876 | acl | s2close.queue | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3409780 | hd_lep0N | 5_2_route | 7.7 | drt_violations best 86 last 112 rows 27 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_tile-219150 | hd_tile | 4_1_cts | 0.8 | last meaningful line 0.3 h ago (2479/2480 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | s2close.queue | 17.9 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-177322 | ot_s81sl_leaf__t60 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (298/298 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1524279 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1524599 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1524606 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.7 | repair_Remaining best 419242 last 419242 rows 119 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2970695 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.7 | overflow best 0.6541 last 0.6541 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2971300 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.7 | overflow best 0.6383 last 0.6398 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-1148377-6913 | 1148377 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3472987-19001 | 3472987 | s2close.queue | 4.6 | last meaningful line 4.3 h ago (6/6 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-501568-22501 | 501568 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-923118-7425 | 923118 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-962739-27359 | 962739 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-1645906 | s2eco-dp_kv3_hgi_v5 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t17-3303888 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-853683 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t68-1109928 | s2eco-dp_ot_s81sl_leaf__t68 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1245888_pg_4acee67e55 | so_1245888_pg_4acee67e55 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_273316_ff_33011 | so_273316_ff_33011 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_273316_tt_33011 | so_273316_tt_33011 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_824054_ff_92906 | so_824054_ff_92906 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_824054_tt_92906 | so_824054_tt_92906 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | acl-1038082 | acl | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t66-597347 | s2eco-dp_ot_s81sl_leaf__t66 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 7.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-3992021 | cbn_q00 | 5_2_route | 4.8 | drt_violations best 7764 last 7764 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-hd_ctl-3211081 | hd_ctl | 5_2_route | 1.2 | drt_violations best 6400 last 6400 rows 2 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | otc-1790231-29427 | 1790231 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-236684-7371 | 236684 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-326384-8024 | 326384 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3633197-8211 | 3633197 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.6 | last meaningful line 0.1 h ago (650/650 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 0.5 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 0.9 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 0.9 | last meaningful line 0.1 h ago (696/696 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 0.9 | last meaningful line 0.0 h ago (947/947 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 0.2 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 0.9 | last meaningful line 0.2 h ago (618/618 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | vigilant_cannon | vigilant_cannon | drt | 1.1 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | abstract_exact | 19.4 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_coll_s-1330993 | s2eco-dp_coll_s | s2close.queue | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-2098295 | s2eco-dp_kv3_hub_Eo | - | 4.6 |  | NO-DATA: no log found |  |
| epyc7 | so_3598597_pg_22736 | so_3598597_pg_22736 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3632373_short_7bbab57c66 | so_3632373_short_7bbab57c66 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chainSb_tiles_t11_5 | tiles_chainSb_tiles_t11_5 | drt | 0.2 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t13_23 | tiles_chainSb_tiles_t13_23 | drt | 0.0 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t13_27 | tiles_chainSb_tiles_t13_27 | drt | 0.0 | last meaningful line 0.0 h ago (445/445 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t14_14 | tiles_chainSb_tiles_t14_14 | drt | 0.1 | last meaningful line 0.0 h ago (862/862 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t14_18 | tiles_chainSb_tiles_t14_18 | drt | 0.1 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_16 | tiles_chainSb_tiles_t16_16 | drt | 0.0 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_7 | tiles_chainSb_tiles_t16_7 | drt | 0.2 | last meaningful line 0.0 h ago (647/647 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t27_5 | tiles_chainSb_tiles_t27_5 | drt | 0.1 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t2_12 | tiles_chainSb_tiles_t2_12 | drt | 0.2 | last meaningful line 0.0 h ago (629/629 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t3_11 | tiles_chainSb_tiles_t3_11 | drt | 0.1 | last meaningful line 0.0 h ago (478/478 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t3_5 | tiles_chainSb_tiles_t3_5 | drt | 0.1 | last meaningful line 0.0 h ago (589/589 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t8_15 | tiles_chainSb_tiles_t8_15 | drt | 0.1 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p2-1482517 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.2 h ago (564/564 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-1826963 | kv3_hg_v3 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.5106 last 0.5836 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2135286 | kv3_hub_Wi | 5_1_grt | 1.5 | last meaningful line 0.8 h ago (386/1397 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1098471 | kv3_hub_Wo | 5_2_route | 2.8 | last meaningful line 0.2 h ago (429/430 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | s2close.queue | 14.3 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | otc-2353397-4326 | 2353397 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3387224-21819 | 3387224 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | placekv-pvprobe-kv3_pv_v4ne-d12 | placekv-pvprobe-kv3_pv_v4ne-d12 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | placekv-pvprobe-kv3_pv_v4ne-d20 | placekv-pvprobe-kv3_pv_v4ne-d20 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | placekv-pvprobe-kv3_pv_v4ne-pd | placekv-pvprobe-kv3_pv_v4ne-pd | 3_3_place_gp | 1.1 | overflow best 0.3906 last 0.3934 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-793643 | s2eco-dp_slw_fe_v1 | s2close.queue | 3.0 | last meaningful line 3.0 h ago (15/15 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-3891970 | hd_host_e | 5_1_grt | 0.8 | last meaningful line 0.7 h ago (259/1360 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-3924588 | hd_host_e | 5_1_grt | 0.7 | last meaningful line 0.7 h ago (259/1372 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 5_1_grt | 19.3 | last meaningful line 0.2 h ago (1470/1476 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-346615 | ot_s81sl_leaf__t10 | abstract_exact | 6.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-730533 | ot_s81sl_leaf__t14 | 5_2_route | 4.0 | drt_violations best 47390 last 47390 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-332301 | ot_s81sl_leaf__t39 | abstract_exact | 6.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc9 | ot-rb-180883-0-digest | ot-rb-180883-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-4069780-0-digest | ot-rb-4069780-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-17889-12162 | 17889 | abstract_exact | 0.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3559912-8554 | 3559912 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-36306-10904 | 36306 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3864822-15198 | 3864822 | s2close.queue | 0.8 | last meaningful line 0.5 h ago (114/114 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-398049-1772 | 398049 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-4100372-5029 | 4100372 | s2close.queue | 6.9 | last meaningful line 5.7 h ago (6/6 lines) | YOUNG: evidence 6.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-3110178 | s2eco-dp_hd_spn_end | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-4163036 | s2eco-dp_hd_spn_end | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-3783140 | s2eco-dp_hd_st_n3_turn | s2close.queue | 0.9 | last meaningful line 0.8 h ago (104/104 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-185332 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-376252 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_340922_short_ce7067ec2c | so_340922_short_ce7067ec2c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_391117_ff_33482 | so_391117_ff_33482 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_391117_tt_33482 | so_391117_tt_33482 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-532763 | s2eco-dp_cbf_q00_s2 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t45-903535 | s2eco-dp_ot_s81sl_leaf__t45 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-292014 | s2eco-dp_serdes__t12 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | so_1004266_pg_6005 | so_1004266_pg_6005 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | so_2340946_pg_18095 | so_2340946_pg_18095 | pg_check | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_423834_pg_68900 | so_423834_pg_68900 | pg_check | 1.5 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2227431 | col_h10_r2__t1 | 5_2_route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1777196 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2169662 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2230911 | col_h9_r1__t1 | 5_2_route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-861298-15895 | 861298 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 22.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1364534-11585 | 1364534 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1470384-2714 | 1470384 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pva2e3974f-435810 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pva2793873-473633 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1405906_short_7e6edf9eeb | so_1405906_short_7e6edf9eeb | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-173104-3132 | 173104 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-4172859-25476 | 4172859 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3850930 | col_h9_r0_p1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-166988-5186 | 166988 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-304401-13523 | 304401 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-405826-29043 | 405826 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-429807-26440 | 429807 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-cbn_q00__cl622f65d2-3346655 | cbn_q00 | 5_2_route | 7.8 | drt_violations best 355 last 355 rows 10 | before-window best 67747, window best 355 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 5_2_route | 17.9 | drt_violations best 64884 last 64884 rows 1 | before-window best 64884, window best 64884 | PROGRESS: drt_violations: active iteration at 18205 < best completed total 64884 (in-itera |  |
| epyc10 | otc-3827557-15961 | 3827557 | s2close.queue | 7.4 | last meaningful line 6.5 h ago (50/50 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 24.8 | last meaningful line 12.3 h ago (1418/2427 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_2_route | 19.4 | drt_violations best 68611 last 68611 rows 1 | before-window best 68611, window best 68611 | PROGRESS: drt_violations: active iteration at 24623 < best completed total 68611 (in-itera |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_2_route | 19.3 | drt_violations best 7241 last 7241 rows 2 | before-window best 67067, window best 7241 | PROGRESS: drt_violations improved 89.2 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pve-62349 | kv3_pve | 3_5_place_dp | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 6.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 6.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 6.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 31.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 64.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t22-3221236 | ot_s81sl_leaf__t22 | 3_3_place_gp | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t22-3724521 | ot_s81sl_leaf__t22 | 3_3_place_gp | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t22-3954034 | ot_s81sl_leaf__t22 | 3_3_place_gp | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 63.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3964434 | ot_s81sl_leaf__t72 | 3_3_place_gp | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 12.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_hroot-2899983 | s2eco-dp_kv3_hroot | - | 8.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t17-2330875 | s2eco-dp_ot_s81sl_leaf__t17 | - | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 9.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf71da13a-3828513 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 21.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1355726-3280 | 1355726 | s2close.queue | 10.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 21.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-477209-15552 | 477209 | s2close.queue | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 2.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-963816 | s2eco-dp_kv3_hgi_v7 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 5.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-751705 | s2eco-dp_ot_s81sl_leaf__t11 | - | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7e-3878568 | kv3_pv_v7e | 4_1_cts | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-3738465 | kv3_pv_v8e | 3_5_place_dp | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 6.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 6.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 20.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 8.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 4.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 40.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 36.5 |  | PAUSED: Docker reports the container paused |  |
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
