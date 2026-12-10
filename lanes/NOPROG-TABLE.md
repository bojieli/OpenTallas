# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 59, 'NO-DATA': 28, 'KEEP': 72, 'PROGRESS': 13, 'PAUSED': 80}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 16.5 | overflow best 0.2497 last 0.3524 rows 5323 | before-window best 0.2497, window best 0.3231 | NO-PROGRESS: overflow best 0.3231 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 5_2_route | 8.9 | drt_violations best 60656 last 60656 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1696144 | ot_s81sl_leaf__t16 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5390/5390 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-1911087 | ot_s81sl_leaf__t17 | generate_abstract | 7.5 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2110352 | ot_s81sl_leaf__t44 | abstract_exact | 7.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2439242 | ot_s81sl_leaf__t60 | 5_2_route | 2.7 | last meaningful line 0.5 h ago (313/314 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3219828 | ot_s81sl_leaf__t71 | abstract_exact | 8.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 5_1_grt | 9.6 | last meaningful line 2.5 h ago (287/1296 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3396542 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 4.7 | last meaningful line 0.4 h ago (297/298 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-1445145-11893 | 1445145 | abstract_exact | 0.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1688150-25429 | 1688150 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1834601-22565 | 1834601 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-679851-1775 | 679851 | abstract_exact | 0.9 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-1317875 | s2eco-dp_cbn_q01 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-3870529 | s2eco-dp_kv3_hgi_v5 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1687264_ff_42692 | so_1687264_ff_42692 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1687264_tt_42692 | so_1687264_tt_42692 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2673322_pg_63410 | so_2673322_pg_63410 | pg_check | 1.8 | last meaningful line 0.1 h ago (1040/1040 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-44239 | cbx_q10 | pregrt_ff_hold | 0.2 | repair_TNS best 34739.1 last 34739.1 rows 402 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_tile-79462 | hd_tile | 5_2_route | 0.1 | last meaningful line 0.0 h ago (246/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t66-3361118 | ot_s81sl_leaf__t66 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3928133 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (9484/9484 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2629334 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 1.7 | overflow best 0.4745 last 0.4745 rows 34 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | otc-11405-3872 | 11405 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-158434-25755 | 158434 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-184214-6912 | 184214 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-184891-12287 | 184891 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3575269-27600 | 3575269 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3887894-19217 | 3887894 | otrun | 0.5 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-91688-16490 | 91688 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3535611_short_72c0145581 | so_3535611_short_72c0145581 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-hd_lep0N-1665155 | hd_lep0N | port_bind | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1356885-7984 | 1356885 | drt | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1613302-19889 | 1613302 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1703943-2197 | 1703943 | transplant | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1710099-18234 | 1710099 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1712053-2266 | 1712053 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-2344235 | s2eco-dp_slw_sc_v1 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc14 | s81-pv4593e8e5-padeco-1210 | s81-pv4593e8e5-padeco | focused.otrun | 1.1 | last meaningful line 0.2 h ago (1391/1391 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_1383983_ff_19845 | so_1383983_ff_19845 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1383983_tt_19845 | so_1383983_tt_19845 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3534361 | kv3_hub_Wi | 2_1_floorplan | 0.8 | last meaningful line 0.5 h ago (139/139 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | kvcore-ot_qwen_tp8_pv_join_t__172.8x172.8_fR180_-1646243 | kvcore-ot_qwen_tp8_pv_join_t__172.8x172.8_fR180_ | generate_abstract | 2.1 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2098542-15740 | 2098542 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2684050-7234 | 2684050 | column.otrun | 1.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_sle_fe_v2-1852510 | s2eco-dp_sle_fe_v2 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_su_l1__cl5ea486db-1389248 | s2eco-dp_sle_su_l1 | route | 2.2 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__cla2a78701-1389792 | s2eco-dp_slw_su_l1 | route | 2.2 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_slw_su_l1__clcc9d0155-2371972 | s2eco-dp_slw_su_l1 | route | 1.5 | last meaningful line 0.0 h ago (402/402 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 6_1_fill | 9.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-2676897 | kv3_hgi_v5 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.4389 last 0.4389 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v6-2187679 | kv3_hgi_v6 | 5_2_route | 6.4 | drt_violations best 6453 last 6453 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-12919 | kv3_hgi_v7 | 5_2_route | 6.1 | drt_violations best 53747 last 53747 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3570926 | kv3_hub_Wo | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-2928068 | ot_s81sl_leaf__t11 | 5_2_route | 5.4 | drt_violations best 38013 last 38013 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-1193768 | ot_s81sl_leaf__t17 | 5_2_route | 5.9 | drt_violations best 6911 last 6911 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 9.5 | last meaningful line 5.3 h ago (1490/2498 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | physloop-cong-rep-3722234 | physloop-cong-rep | 5_1_grt | 8.1 | last meaningful line 1.5 h ago (345/351 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t1-2169148 | s2eco-dp_ot_s81sl_leaf__t1 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2941267_short_302238536c | so_2941267_short_302238536c | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3720432 | hd_lep0N_w | 5_2_route | 6.1 | drt_violations best 73 last 73 rows 20 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | abstract_exact | 10.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1062985-28801 | 1062985 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 5.2 | last meaningful line 5.0 h ago (66/66 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2414416 | s2eco-dp_ot_s81sl_leaf__t37 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1289887_short_d783693353 | so_1289887_short_d783693353 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_925347_pg_97231 | so_925347_pg_97231 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_982025_short_37a26c4968 | so_982025_short_37a26c4968 | abstract_exact | 0.3 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-228766-5745 | 228766 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-3258903 | s2eco-dp_cbf_q00_s2 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2046483 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_1407323_ff_66784 | so_1407323_ff_66784 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (18/18 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_1407323_tt_66784 | so_1407323_tt_66784 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (18/18 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_197723_ff_60818 | so_197723_ff_60818 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_197723_tt_60818 | so_197723_tt_60818 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2936321_pg_30772 | so_2936321_pg_30772 | pg_check | 2.0 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | so_4154515_pg_26822 | so_4154515_pg_26822 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | so_578336_pg_97238 | so_578336_pg_97238 | pg_check | 0.3 | last meaningful line 0.2 h ago (35/35 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-253542 | col_h10_r2__t1 | 5_2_route | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-287660 | col_h9_r0_p5__t1 | 5_1_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-708247 | col_h9_r1__t1 | 5_2_route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1779376-16229 | 1779376 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1455800_pg_16763 | so_1455800_pg_16763 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-351515 | col_h9_r0_p1__t1 | 4_1_cts | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-405780 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3876148 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-360338 | col_h9_r0_p3__t1 | 4_1_cts | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p6__t1__pv082a7609-3480523 | col_h9_r0_p6__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-192742-6203 | 192742 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2687412-105 | 2687412 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3455421-2933 | 3455421 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | coord-pv91095415-native-short-1210 | coord-pv91095415-native-short | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-914905 | col_h9_r1__t1 | 5_1_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1701228-2955 | 1701228 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-208628-28595 | 208628 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1661999_short_c733c0d798 | so_1661999_short_c733c0d798 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1686214_short_13d9303283 | so_1686214_short_13d9303283 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1777213 | col_h10_r0_p4__t1 | 5_1_grt | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2093855 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3373006 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3329186 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2934924 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-121055 | col_h9_r2__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1022032-2114 | 1022032 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-267125-15502 | 267125 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-4034204-32194 | 4034204 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-59098-19428 | 59098 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-828869-23110 | 828869 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-865845-16073 | 865845 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-982270-10573 | 982270 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_514554_short_6be730b5e5 | so_514554_short_6be730b5e5 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3765433-22603 | 3765433 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3766764-12703 | 3766764 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3769140-21456 | 3769140 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1190848-9633 | 1190848 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1269145-24763 | 1269145 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-476361-16860 | 476361 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-961224-25804 | 961224 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1224017_short_b162a9693e | so_1224017_short_b162a9693e | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1303377_short_199d17ced6 | so_1303377_short_199d17ced6 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1311446_short_8b57bd0e89 | so_1311446_short_8b57bd0e89 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 10.3 | drt_violations best 114 last 180 rows 26 | before-window best 84747, window best 114 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3040645 | ot_s81sl_leaf__t65 | 5_2_route | 7.1 | drt_violations best 47529 last 47529 rows 1 | before-window best 47529, window best 47529 | PROGRESS: drt_violations: active iteration at 13366 < best completed total 47529 (in-itera |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 10.9 | last meaningful line 6.7 h ago (1532/2540 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 10.9 | last meaningful line 1.6 h ago (1533/2538 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-3930398 | s2eco-dp_cbn_q01 | s2close.queue | 6.6 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (3.59 cores), quiet 6.52 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 9.3 | last meaningful line 0.2 h ago (181/181 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 19.3 | drt_violations best 65165 last 65165 rows 1 | before-window best 65165, window best 65165 | PROGRESS: drt_violations: active iteration at 31254 < best completed total 65165 (in-itera |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 16.3 | drt_violations best 51771 last 51771 rows 3 | before-window best 226104, window best 51771 | PROGRESS: drt_violations improved 77.1 % in window |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | 5_2_route | 7.6 | drt_violations best 54 last 54 rows 27 | before-window best 102600, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 6.3 | last meaningful line 6.3 h ago (62/62 lines) | PROGRESS: computing (0.99 cores), quiet 6.25 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 13.1 | drt_violations best 24 last 24 rows 7 | before-window best 46795, window best 24 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_2_route | 9.6 | last meaningful line 0.2 h ago (320/321 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | abstract_exact | 12.4 | last meaningful line 0.9 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | otc-3571927-19763 | 3571927 | session | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1017368 | col_h9_r1__t1 | 4_2_tapbal_grt | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1065743-16899 | 1065743 | s2close.queue | 7.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 11.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3077069-6638 | 3077069 | s2close.queue | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3915543-8844 | 3915543 | s2close.queue | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_hd_host_e-1655180 | s2eco-dp_hd_host_e | s2close.queue14 | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 12.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 48.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 48.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1054266-651 | 1054266 | s2close.queue | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1401646-5076 | 1401646 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1441423-18760 | 1441423 | session | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2458889-21287 | 2458889 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2500742-21462 | 2500742 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-dpkit-ot_s81sl_leaf__t11-2928068-1544038 | ap-render-dpkit-ot_s81sl_leaf__t11-2928068 | 5_2_route | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-private-grt-kit-2918082 | private-grt-kit | 5_1_grt | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2981877-11162 | 2981877 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_cbn_q00__cld7bf7197-1890062 | s2eco-dp_cbn_q00 | - | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-3120724 | s2eco-dp_ot_s81sl_leaf__t42 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3339246 | s2eco-dp_ot_s81sl_leaf__t51 | - | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-591678 | s2eco-dp_ot_s81sl_leaf__t58 | - | 7.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2632013 | s2eco-dp_ot_s81sl_leaf__t60 | - | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2757984 | s2eco-dp_ot_s81sl_leaf__t60 | - | 6.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1806980 | s2eco-dp_slw_fe_v1 | - | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407-1601119 | ap-render-dpkit-ot_s81sl_leaf__t37-3500407 | s2close.queue | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-qc-cbx899h-rebound-3681861 | ap-render-qc-cbx899h-rebound | s2close.queue | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 1_2_yosys | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-746223 | ot_s81sl_leaf__t10 | 5_2_route | 7.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 10.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-1096496 | ot_s81sl_leaf__t21 | 5_1_grt | 5.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | 6_report | 8.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_3_place_gp | 9.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 10.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-805582 | ot_s81sl_leaf__t3 | port_bind | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-400442 | ot_s81sl_leaf__t32 | 3_3_place_gp | 7.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-52246 | ot_s81sl_leaf__t39 | 5_2_route | 8.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_1_grt | 8.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 10.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-416048 | ot_s81sl_leaf__t53 | 5_2_route | 8.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 11.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-2446291 | ot_s81sl_leaf__t59 | generate_abstract | 8.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-714051 | ot_s81sl_leaf__t74 | abstract_exact | 7.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_3_place_gp | 8.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-118292-23243 | 118292 | cl19-recovery-stage | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2905639-25915 | 2905639 | cl19-recovery-stage | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693309-9220 | 3693309 | pv387_merged_35 | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694064-19995 | 3694064 | pv387_merged_35 | 6.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-652688-26874 | 652688 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ppr-dpkit-ot_s81sl_leaf__t6-2756140-409901 | ppr-dpkit-ot_s81sl_leaf__t6-2756140 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_host_e-186520 | s2eco-dp_hd_host_e | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-1424064 | s2eco-dp_hd_spn_end | - | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_st_n3_turn-2997221 | s2eco-dp_hd_st_n3_turn | - | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 25.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 21.2 |  | PAUSED: Docker reports the container paused |  |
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
