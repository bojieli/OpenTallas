# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 58, 'NO-DATA': 37, 'KEEP': 46, 'PROGRESS': 7, 'PAUSED': 73}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 31.8 | drt_violations best 964 last 1532 rows 23 | before-window best 964, window best 1532 | NO-PROGRESS: drt_violations best 1532 vs 964 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc10 | acl-3852876 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3409780 | hd_lep0N | 5_2_route | 8.0 | drt_violations best 86 last 109 rows 28 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_tile-219150 | hd_tile | 4_1_cts | 1.1 | last meaningful line 0.5 h ago (2479/2480 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2440005 | kv3_pc_v1 | generate_abstract | 18.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-177322 | ot_s81sl_leaf__t60 | 5_2_route | 1.1 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1524279 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1524599 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.9 | last meaningful line 0.0 h ago (850/850 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1524606 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2970695 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.9 | overflow best 0.6474 last 0.6474 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2971300 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.9 | overflow best 0.6354 last 0.6354 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-1250669-219 | 1250669 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1289652-10985 | 1289652 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3472987-19001 | 3472987 | s2close.queue | 4.9 | last meaningful line 4.6 h ago (6/6 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | otc-962739-27359 | 962739 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-1645906 | s2eco-dp_kv3_hgi_v5 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t68-1109928 | s2eco-dp_ot_s81sl_leaf__t68 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1481556_short_015137fe79 | so_1481556_short_015137fe79 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1527632_pg_1835e54c14 | so_1527632_pg_1835e54c14 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_273316_short_6a3c7ed68f | so_273316_short_6a3c7ed68f | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_824054_ff_92906 | so_824054_ff_92906 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_824054_tt_92906 | so_824054_tt_92906 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1636451-4412 | 1636451 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1636452-26557 | 1636452 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t66-597347 | s2eco-dp_ot_s81sl_leaf__t66 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 8.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-3992021 | cbn_q00 | 5_2_route | 5.0 | drt_violations best 4732 last 4732 rows 3 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-hd_ctl-3211081 | hd_ctl | generate_abstract | 1.5 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1790231-29427 | 1790231 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | otc-236684-7371 | 236684 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3633197-8211 | 3633197 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc1__cl68f9248e__cle683a076-326331 | s2eco-dp_slw_hc1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_509093_short_392f3f3ad0 | so_509093_short_392f3f3ad0 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.9 | last meaningful line 0.0 h ago (660/660 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.3 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 0.7 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 1.1 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 1.1 | last meaningful line 0.1 h ago (710/710 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_20 | tiles_qc8r_tiles_t34_20 | drt | 1.1 | last meaningful line 0.0 h ago (1006/1006 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_21 | tiles_qc8r_tiles_t34_21 | drt | 0.4 | last meaningful line 0.1 h ago (579/579 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t34_22 | tiles_qc8r_tiles_t34_22 | drt | 1.1 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | vigilant_cannon | vigilant_cannon | drt | 1.4 | last meaningful line 0.0 h ago (716/716 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2454087 | kv3_pc_v1 | s2close.queue | 19.7 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t22-1684893 | ot_s81sl_leaf__t22 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1694180-17344 | 1694180 | gen_lint_yosys | 0.0 | last meaningful line -0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_coll_s-1330993 | s2eco-dp_coll_s | s2close.queue | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hub_Eo-1452538 | s2eco-dp_kv3_hub_Eo | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_sle_hc0__cl05696ed1-1458694 | s2eco-dp_sle_hc0 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_3598597_short_72bff9d57f | so_3598597_short_72bff9d57f | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t10_16 | tiles_chainSb_tiles_t10_16 | drt | 0.1 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t15_5 | tiles_chainSb_tiles_t15_5 | drt | 0.2 | last meaningful line 0.0 h ago (853/853 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t16_16 | tiles_chainSb_tiles_t16_16 | drt | 0.3 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t19_17 | tiles_chainSb_tiles_t19_17 | drt | 0.1 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t25_26 | tiles_chainSb_tiles_t25_26 | drt | 0.1 | last meaningful line 0.0 h ago (813/813 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t3_14 | tiles_chainSb_tiles_t3_14 | drt | 0.2 | last meaningful line 0.0 h ago (671/671 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t3_4 | tiles_chainSb_tiles_t3_4 | drt | 0.1 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t5_12 | tiles_chainSb_tiles_t5_12 | drt | 0.0 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t7_22 | tiles_chainSb_tiles_t7_22 | drt | 0.0 | last meaningful line 0.0 h ago (572/572 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t8_24 | tiles_chainSb_tiles_t8_24 | drt | 0.2 | last meaningful line 0.0 h ago (694/694 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t9_13 | tiles_chainSb_tiles_t9_13 | drt | 0.0 | last meaningful line -0.0 h ago (369/369 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chainSb_tiles_t9_18 | tiles_chainSb_tiles_t9_18 | drt | 0.0 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2135286 | kv3_hub_Wi | 5_1_grt | 1.8 | last meaningful line 1.0 h ago (386/1399 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1098471 | kv3_hub_Wo | 5_2_route | 3.1 | last meaningful line 0.5 h ago (429/430 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-2353397-4326 | 2353397 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3387224-21819 | 3387224 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | placekv-pvprobe-kv3_pv_v4ne-d12 | placekv-pvprobe-kv3_pv_v4ne-d12 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (168/168 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-793643 | s2eco-dp_slw_fe_v1 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (15/15 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | acl-564047 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-3891970 | hd_host_e | 5_1_grt | 1.0 | last meaningful line 0.9 h ago (259/1380 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-3924588 | hd_host_e | 5_2_route | 1.0 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2658678 | kv3_pc_v1 | 5_2_route | 19.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-730533 | ot_s81sl_leaf__t14 | 5_2_route | 4.3 | drt_violations best 47390 last 47390 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | ot-rb-180883-0-digest | ot-rb-180883-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-3559912-8554 | 3559912 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-398049-1772 | 398049 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-4100372-5029 | 4100372 | s2close.queue | 7.1 | last meaningful line 6.0 h ago (6/6 lines) | YOUNG: evidence 7.1 h < 7.5 h |  |
| epyc9 | otc-620376-27705 | 620376 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-640459-32145 | 640459 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-642278-20458 | 642278 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-4163036 | s2eco-dp_hd_spn_end | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-185332 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t57-376252 | s2eco-dp_ot_s81sl_leaf__t57 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_558600_ff_51832 | so_558600_ff_51832 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_558600_tt_51832 | so_558600_tt_51832 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-532763 | s2eco-dp_cbf_q00_s2 | - | 2.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t45-903535 | s2eco-dp_ot_s81sl_leaf__t45 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-292014 | s2eco-dp_serdes__t12 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | so_1004266_pg_6005 | so_1004266_pg_6005 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | so_2340946_pg_18095 | so_2340946_pg_18095 | pg_check | 0.4 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_423834_short_ebde2be48a | so_423834_short_ebde2be48a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2227431 | col_h10_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1777196 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2169662 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2230911 | col_h9_r1__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-861298-15895 | 861298 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 5_2_route | 22.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1364534-11585 | 1364534 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1520376-6961 | 1520376 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pva2e3974f-435810 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pva2793873-473633 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1561052_short_1cfaaeaefc | so_1561052_short_1cfaaeaefc | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-514691-21021 | 514691 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_511357_short_e09ed8e08b | so_511357_short_e09ed8e08b | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3850930 | col_h9_r0_p1__t1 | 4_1_cts | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-166988-5186 | 166988 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-304401-13523 | 304401 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_581099_short_b162a9693e | so_581099_short_b162a9693e | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_613821_short_2e14828af1 | so_613821_short_2e14828af1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-cbn_q00__cl622f65d2-3346655 | cbn_q00 | 5_2_route | 8.0 | drt_violations best 87 last 87 rows 12 | before-window best 67747, window best 87 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2456275 | kv3_pc_v1 | 5_2_route | 18.2 | drt_violations best 64884 last 64884 rows 1 | before-window best 64884, window best 64884 | PROGRESS: drt_violations: active iteration at 10447 < best completed total 64884 (in-itera |  |
| epyc10 | otc-3827557-15961 | 3827557 | s2close.queue | 7.7 | last meaningful line 6.8 h ago (50/50 lines) | PROGRESS: computing (0.99 cores), quiet 6.77 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 25.1 | last meaningful line 12.5 h ago (1418/2428 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2527837 | kv3_pc_v1 | 5_2_route | 19.6 | drt_violations best 68611 last 68611 rows 1 | before-window best 68611, window best 68611 | PROGRESS: drt_violations: active iteration at 24623 < best completed total 68611 (in-itera |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2683252 | kv3_pc_v1 | 5_2_route | 19.6 | drt_violations best 7241 last 7241 rows 2 | before-window best 67067, window best 7241 | PROGRESS: drt_violations improved 89.2 % in window |  |
| epyc8 | dpkit-kv3_pv_v12e-1196208 | kv3_pv_v12e | s2close.queue | 14.6 | last meaningful line 0.2 h ago (13/13 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pve-62349 | kv3_pve | 3_5_place_dp | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 19.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-501516 | s2eco-dp_kv3_pc | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t17-3303888 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-853683 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 32.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 64.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 63.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1631601-20499 | 1631601 | - | 12.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_hroot-2899983 | s2eco-dp_kv3_hroot | - | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 9.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t17-2330875 | s2eco-dp_ot_s81sl_leaf__t17 | - | 7.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 9.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf71da13a-3828513 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hg_v1p2-1482517 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hg_v3-1826963 | kv3_hg_v3 | 3_1_place_gp_skip_io | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 21.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1355726-3280 | 1355726 | s2close.queue | 10.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 21.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-477209-15552 | 477209 | s2close.queue | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | placekv-pvprobe-kv3_pv_v4ne-d20 | placekv-pvprobe-kv3_pv_v4ne-d20 | 3_5_place_dp | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | placekv-pvprobe-kv3_pv_v4ne-pd | placekv-pvprobe-kv3_pv_v4ne-pd | 3_3_place_gp | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 2.5 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-963816 | s2eco-dp_kv3_hgi_v7 | - | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-751705 | s2eco-dp_ot_s81sl_leaf__t11 | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7e-3878568 | kv3_pv_v7e | 4_1_cts | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-3738465 | kv3_pv_v8e | 3_5_place_dp | 7.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 6.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 20.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 8.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 4.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 41.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 36.7 |  | PAUSED: Docker reports the container paused |  |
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
