# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'DRT-BOX-STALL': 1, 'YOUNG': 64, 'NO-DATA': 29, 'KEEP': 45, 'PROGRESS': 16, 'PAUSED': 72}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 13.3 | last meaningful line 13.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 17.9 | drt_violations best 5469 last 5469 rows 8 | before-window best 224033, window best 5469 | R5 iteration 5 report: 3204 of | DRT-BOX-STALL: iteration 5 report: 3204 of 6392 markers inside one 100 um box at x850 y300 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 27.5 | overflow best 0.2268 last 0.4341 rows 2532 | before-window best 0.2268, window best 0.3737 | NO-PROGRESS: overflow best 0.3737 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 15.6 | last meaningful line 15.5 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 19.8 | overflow best 0.2186 last 0.4813 rows 1274 | before-window best 0.2186, window best 0.3542 | NO-PROGRESS: overflow best 0.3542 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.1 h ago (564/564 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 3_3_place_gp | 1.2 | overflow best 0.1742 last 0.184 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1011357 | ot_s81sl_leaf__t2 | 5_2_route | 4.5 | drt_violations best 53413 last 53413 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-1043433 | ot_s81sl_leaf__t26 | 6_report | 7.2 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1089329-7968 | 1089329 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1479570-22528 | 1479570 | reroute | 4.1 | last meaningful line 0.1 h ago (2330/2330 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-2112595-11234 | 2112595 | stage1 | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-4032963-18338 | 4032963 | reroute | 2.1 | last meaningful line 0.1 h ago (2592/2592 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-410417 | s2eco-dp_ot_s81sl_leaf__t28 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-702521 | s2eco-dp_ot_s81sl_leaf__t47 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-679252 | s2eco-dp_ot_s81sl_leaf__t62 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc10 | so_3155318_pg_58018 | so_3155318_pg_58018 | pg_check | 1.4 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t11_21 | tiles_chainSb_tiles_t11_21 | drt | 0.6 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t17_25 | tiles_chainSb_tiles_t17_25 | drt | 0.1 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t20_8 | tiles_chainSb_tiles_t20_8 | drt | 0.1 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t5_12 | tiles_chainSb_tiles_t5_12 | drt | 0.1 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1568103 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (9499/9499 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1481776-11296 | 1481776 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1581135-8148 | 1581135 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1602653-13487 | 1602653 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1602740-12633 | 1602740 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2312001-9805 | 2312001 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2328091-14587 | 2328091 | reroute | 4.7 | last meaningful line 0.0 h ago (3711/3711 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-2501383-14562 | 2501383 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-262095-10647 | 262095 | reroute | 2.0 | last meaningful line 0.0 h ago (1447/1447 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-338388-7357 | 338388 | reroute | 1.9 | last meaningful line 0.0 h ago (2032/2032 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1637708 | s2eco-dp_kv3_pc_v1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v6n-3452838 | s2eco-dp_kv3_pv_v6n | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | so_1457790_ff_34432 | so_1457790_ff_34432 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_1457790_tt_34432 | so_1457790_tt_34432 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | tiles_chainSb_tiles_t10_19 | tiles_chainSb_tiles_t10_19 | drt | 0.0 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t11_14 | tiles_chainSb_tiles_t11_14 | drt | 0.5 | last meaningful line 0.0 h ago (625/625 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t11_9 | tiles_chainSb_tiles_t11_9 | drt | 0.5 | last meaningful line 0.0 h ago (587/587 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t15_19 | tiles_chainSb_tiles_t15_19 | drt | 0.3 | last meaningful line 0.0 h ago (879/879 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t6_11 | tiles_chainSb_tiles_t6_11 | drt | 0.1 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t9_16 | tiles_chainSb_tiles_t9_16 | drt | 0.5 | last meaningful line 0.0 h ago (541/541 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_FF | 26.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 6_report | 28.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | abstract_exact | 40.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1323826-13552 | 1323826 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2689442-27717 | 2689442 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (14/14 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-3170508-28040 | 3170508 | reroute | 2.8 | last meaningful line 0.0 h ago (1763/1763 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-3564580 | cbf_q00_s2 | 3_3_place_gp | 0.4 | overflow best 0.4363 last 0.4363 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1584076 | kv3_pc_v1 | abstract_exact | 6.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-484228 | kv3_pv | 5_1_grt | 11.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-2315044 | kv3_pv_v2 | 4_1_cts | 10.6 | last meaningful line 0.1 h ago (6959/6959 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-583555 | kv3_pv_v3n | 4_1_cts | 9.5 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4-621724 | kv3_pv_v4 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvlane_pcroute2_2839412 | kvlane_pcroute2_2839412 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1265856-31151 | 1265856 | reroute | 2.1 | last meaningful line 0.2 h ago (1458/1458 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3307192-9899 | 3307192 | - | 8.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3414010-18766 | 3414010 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3949051-15902 | 3949051 | apply | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3965384-19929 | 3965384 | 5_1_grt | 7.8 | last meaningful line 1.2 h ago (330/1343 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3382852 | s2eco-dp_kv3_pc_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2865731 | s2eco-dp_kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_2786393_pg_62397 | so_2786393_pg_62397 | abstract_exact | 0.7 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kit-866362 | kit | abstract_exact | 8.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-675540 | kv3_pc_v1 | abstract_exact | 6.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 6.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-1992975 | slw_su_c | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (294/1301 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1653445-10932 | 1653445 | reroute | 2.1 | last meaningful line 0.0 h ago (2170/2170 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-718996-32058 | 718996 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbn_q00__cld7bf7197-1243122 | s2eco-dp_cbn_q00 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_1038467_pg_79189 | so_1038467_pg_79189 | abstract_exact | 0.4 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1659488_short_a954227c1f | so_1659488_short_a954227c1f | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t11_19 | tiles_chainSb_tiles_t11_19 | drt | 0.0 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t12_5 | tiles_chainSb_tiles_t12_5 | drt | 0.2 | last meaningful line 0.0 h ago (687/687 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t17_23 | tiles_chainSb_tiles_t17_23 | drt | 0.3 | last meaningful line 0.0 h ago (465/465 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_12 | tiles_chainSb_tiles_t19_12 | drt | 0.6 | last meaningful line 0.0 h ago (725/725 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t4_8 | tiles_chainSb_tiles_t4_8 | drt | 0.2 | last meaningful line 0.0 h ago (510/510 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_21 | tiles_chainSb_tiles_t9_21 | drt | 0.2 | last meaningful line 0.0 h ago (605/605 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4150931 | ot_s81sl_kv_leaf__t4 | 5_2_route | 1.2 | last meaningful line 0.2 h ago (293/293 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1036294-19569 | 1036294 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1311038-31103 | 1311038 | run | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1692089-5100 | 1692089 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-2367953 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 22.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3348091 | s2eco-dp_slw_su_c | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1436755_tt_51118 | so_1436755_tt_51118 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2047613_short_775b869790 | so_2047613_short_775b869790 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t10_9 | tiles_chainSb_tiles_t10_9 | drt | 0.4 | last meaningful line 0.1 h ago (534/534 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t13_17 | tiles_chainSb_tiles_t13_17 | drt | 0.5 | last meaningful line 0.0 h ago (818/818 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t14_11 | tiles_chainSb_tiles_t14_11 | drt | 0.1 | last meaningful line 0.0 h ago (809/809 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t15_10 | tiles_chainSb_tiles_t15_10 | drt | 0.4 | last meaningful line 0.0 h ago (911/911 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t19_13 | tiles_chainSb_tiles_t19_13 | drt | 0.5 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t8_15 | tiles_chainSb_tiles_t8_15 | drt | 0.1 | last meaningful line 0.0 h ago (493/493 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_e7sb_fix_t22_3 | tiles_e7sb_fix_t22_3 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 16.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv799da6f8-3343355 | s2eco-col_h10_r1__t1 | - | 5.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-130138 | s2eco-col_h10_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1837480-27982 | 1837480 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1767246_short_7e6edf9eeb | so_1767246_short_7e6edf9eeb | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3742907 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3811895-13787 | 3811895 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3878858-26140 | 3878858 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-3348964 | s2eco-col_h9_r0_p4__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1441139-23153 | 1441139 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1554251-4451 | 1554251 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1492745_short_2e14828af1 | so_1492745_short_2e14828af1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1574702_short_b162a9693e | so_1574702_short_b162a9693e | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-269936 | s2eco-dp_col_h9_r0_p1__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1549608 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3851746 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-754233 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 13.5 | last meaningful line 0.2 h ago (378/378 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 17.3 | drt_violations best 73 last 119 rows 55 | before-window best 75, window best 73 | PROGRESS: drt_violations improved 2.7 % in window |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 25.9 | last meaningful line 0.4 h ago (279/280 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 24.8 | last meaningful line 0.0 h ago (1084/1084 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | generate_abstract | 29.2 | last meaningful line 0.4 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-985137 | kv3_pv_v1 | 4_1_cts | 11.0 | last meaningful line 0.1 h ago (95/95 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v12-1143970 | kv3_pv_v12 | 4_1_cts | 10.9 | last meaningful line 0.0 h ago (77/77 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-3161275-5821 | 3161275 | reroute | 8.2 | last meaningful line 0.0 h ago (5430/5430 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-396492-24969 | 396492 | reroute | 6.5 | last meaningful line 0.0 h ago (2693/2693 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-2851217 | kit | 5_2_route | 8.2 | drt_violations best 61153 last 61153 rows 1 | before-window best 61153, window best 61153 | PROGRESS: drt_violations: active iteration at 43580 < best completed total 61153 (in-itera |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 14.5 | drt_violations best 89889 last 89889 rows 1 | before-window best 89889, window best 89889 | PROGRESS: drt_violations: active iteration at 46112 < best completed total 89889 (in-itera |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 13.2 | drt_violations best 115778 last 115778 rows 1 | before-window best 115778, window best 115778 | PROGRESS: drt_violations: active iteration at 88455 < best completed total 115778 (in-iter |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 13.5 | drt_violations best 115365 last 115365 rows 1 | before-window best 115365, window best 115365 | PROGRESS: drt_violations: active iteration at 88331 < best completed total 115365 (in-iter |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 13.2 | drt_violations best 112371 last 112371 rows 1 | before-window best 112371, window best 112371 | PROGRESS: drt_violations: active iteration at 86388 < best completed total 112371 (in-iter |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 13.7 | drt_violations best 120741 last 120741 rows 1 | before-window best 120741, window best 120741 | PROGRESS: drt_violations: active iteration at 105518 < best completed total 120741 (in-ite |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_2_route | 84.7 | drt_violations best 93764 last 93764 rows 1 | before-window best 93764, window best 93764 | PROGRESS: drt_violations: active iteration at 53192 < best completed total 93764 (in-itera |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 43.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 63.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-3281660 | s2eco-dp_ot_s81sl_leaf__t54 | - | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 20.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 31.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 24.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 4_1_cts | 11.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 29.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 27.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 32.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 24.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 44.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 25.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 45.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 4_1_cts | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 4_1_cts | 10.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 3_5_place_dp | 10.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-2706902 | kv3_pv_v2n | 3_5_place_dp | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 3_5_place_dp | 10.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4e-669783 | kv3_pv_v4e | 3_5_place_dp | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6ne-531640 | kv3_pv_v6ne | postplace_setup | 11.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8e-555144 | kv3_pv_v8e | postplace_setup | 11.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pve-564169 | kv3_pve | 3_5_place_dp | 11.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 65.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 23.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 19.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | postplace_setup | 11.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5-3526159 | kv3_pv_v5 | postplace_setup | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | postplace_setup | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | postplace_setup | 11.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | postplace_setup | 11.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 65.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | postplace_setup | 9.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 46.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 49.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2928923 | s2eco-dp_ot_s81sl_leaf__t51 | - | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 39.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 42.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 50.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 50.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 64.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_ctl-1257125 | s2eco-dp_hd_ctl | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-3238496 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 6.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3266844 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2160523 | s2eco-dp_ot_s81sl_leaf__t12 | - | 7.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2508338 | s2eco-dp_ot_s81sl_leaf__t12 | - | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-1230665 | s2eco-dp_ot_s81sl_leaf__t41 | - | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 17.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 17.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 14.5 |  | PAUSED: Docker reports the container paused |  |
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
