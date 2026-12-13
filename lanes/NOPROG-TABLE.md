# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 72, 'NO-DATA': 33, 'KEEP': 42, 'PROGRESS': 11, 'PAUSED': 61}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 15.8 | last meaningful line 15.8 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 20.4 | drt_violations best 3123 last 3123 rows 12 | before-window best 224033, window best 3123 | R5 iteration 10 report: 1595  | DRT-BOX-STALL: iteration 10 report: 1595 of 3699 markers inside one 100 um box at x850 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 30.0 | overflow best 0.2268 last 0.4847 rows 2802 | before-window best 0.2268, window best 0.3737 | NO-PROGRESS: overflow best 0.3737 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 18.1 | last meaningful line 18.0 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 22.3 | overflow best 0.2186 last 0.4973 rows 1483 | before-window best 0.2186, window best 0.3542 | NO-PROGRESS: overflow best 0.3542 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 0.0 | grt rounds 2 overflow 5:35317 -> 10:22553 | GRT-LABEL: DESIGN-FAIL: overflow 22553 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1173434-21035 | 1173434 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-4032963-18338 | 4032963 | reroute | 4.6 | last meaningful line 0.0 h ago (3420/3420 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-1088547 | s2eco-dp_kv3_pc_v1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-4017371 | s2eco-dp_ot_s81sl_leaf__t26 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-4026369 | s2eco-dp_ot_s81sl_leaf__t54 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3965528_short_29fd9a45c8 | so_3965528_short_29fd9a45c8 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_4044692_ff_87276 | so_4044692_ff_87276 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_4044692_tt_87276 | so_4044692_tt_87276 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_4084269_short_1aed892290 | so_4084269_short_1aed892290 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_4176337_short_efffac1827 | so_4176337_short_efffac1827 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t14_26 | tiles_chainSb_tiles_t14_26 | drt | 0.2 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t16_19 | tiles_chainSb_tiles_t16_19 | drt | 0.5 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t18_18 | tiles_chainSb_tiles_t18_18 | drt | 0.3 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t5_13 | tiles_chainSb_tiles_t5_13 | drt | 0.1 | last meaningful line 0.1 h ago (376/376 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3705132 | dsdv_slice_lepw_mus_C__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1568103 | hd_lep0N | 5_2_route | 2.9 | last meaningful line 0.1 h ago (343/344 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (294/1301 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-1481776-11296 | 1481776 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2501383-14562 | 2501383 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-262095-10647 | 262095 | reroute | 4.5 | last meaningful line 0.0 h ago (2818/2818 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | otc-338388-7357 | 338388 | reroute | 4.4 | last meaningful line 0.0 h ago (5097/5097 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-3796621-24568 | 3796621 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3809250-9351 | 3809250 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3809251-30523 | 3809251 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3810126-13854 | 3810126 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1637708 | s2eco-dp_kv3_pc_v1 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v6n-3452838 | s2eco-dp_kv3_pv_v6n | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | tiles_chainSb_tiles_t17_12 | tiles_chainSb_tiles_t17_12 | drt | 0.7 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t17_24 | tiles_chainSb_tiles_t17_24 | drt | 0.8 | last meaningful line 0.0 h ago (730/730 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t19_11 | tiles_chainSb_tiles_t19_11 | drt | 0.7 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t19_14 | tiles_chainSb_tiles_t19_14 | drt | 0.4 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t8_21 | tiles_chainSb_tiles_t8_21 | drt | 0.3 | last meaningful line 0.1 h ago (593/593 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | 6_report | 29.2 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5825/5825 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2689442-27717 | 2689442 | s2close.queue | 5.9 | last meaningful line 5.8 h ago (14/14 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | otc-2718490-8710 | 2718490 | grt | 0.0 | last meaningful line 0.0 h ago (76/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2722062-21664 | 2722062 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2722113-30016 | 2722113 | grt | 0.0 | last meaningful line 0.0 h ago (76/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2735509-7666 | 2735509 | access | 0.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3170508-28040 | 3170508 | reroute | 5.3 | last meaningful line 0.0 h ago (4446/4446 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t58-2637569 | s2eco-dp_ot_s81sl_leaf__t58 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_2682256_ff_53785 | so_2682256_ff_53785 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_2682256_tt_53785 | so_2682256_tt_53785 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 13.4 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2n-2706902 | kv3_pv_v2n | 4_1_cts | 13.0 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 4_1_cts | 12.9 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (363/1376 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-669783 | kv3_pv_v4e | 4_1_cts | 11.9 | last meaningful line 0.1 h ago (7405/7405 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1265856-31151 | 1265856 | reroute | 4.6 | last meaningful line 0.0 h ago (3654/3654 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-595783-5710 | 595783 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-618955-6824 | 618955 | validate | 0.0 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-641424-8120 | 641424 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-668742-32765 | 668742 | truth | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3382852 | s2eco-dp_kv3_pc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | so_182591_ff_40357 | so_182591_ff_40357 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_182591_tt_40357 | so_182591_tt_40357 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_230617_ff_83547 | so_230617_ff_83547 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_230617_tt_83547 | so_230617_tt_83547 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-1992975 | slw_su_c | 5_2_route | 6.1 | last meaningful line 0.2 h ago (308/309 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-1533354-25169 | 1533354 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3520522-32619 | 3520522 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3520856-17202 | 3520856 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-718996-32058 | 718996 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc8 | so_3046446_ff_61353 | so_3046446_ff_61353 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3046446_tt_61353 | so_3046446_tt_61353 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_52259_short_afb71fc54f | so_52259_short_afb71fc54f | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_969475_ff_79720 | so_969475_ff_79720 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_969475_tt_79720 | so_969475_tt_79720 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t12_23 | tiles_chainSb_tiles_t12_23 | drt | 0.5 | last meaningful line 0.0 h ago (514/514 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t17_27 | tiles_chainSb_tiles_t17_27 | drt | 0.4 | last meaningful line 0.0 h ago (970/970 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_6 | tiles_chainSb_tiles_t19_6 | drt | 0.8 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t21_13 | tiles_chainSb_tiles_t21_13 | drt | 0.5 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t22_20 | tiles_chainSb_tiles_t22_20 | drt | 0.1 | last meaningful line 0.0 h ago (401/401 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t25_20 | tiles_chainSb_tiles_t25_20 | drt | 0.0 | last meaningful line 0.0 h ago (342/342 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4150931 | ot_s81sl_kv_leaf__t4 | 5_2_route | 3.7 | drt_violations best 36863 last 36863 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-3910139-26485 | 3910139 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3945224-25426 | 3945224 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-3238496 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_3195305_short_cecb192df3 | so_3195305_short_cecb192df3 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3556692_ff_85736 | so_3556692_ff_85736 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3556692_tt_85736 | so_3556692_tt_85736 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3784924_ff_7489 | so_3784924_ff_7489 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3784924_tt_7489 | so_3784924_tt_7489 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t14_5 | tiles_chainSb_tiles_t14_5 | drt | 0.2 | last meaningful line 0.0 h ago (780/780 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t15_21 | tiles_chainSb_tiles_t15_21 | drt | 0.4 | last meaningful line 0.0 h ago (1041/1041 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t16_17 | tiles_chainSb_tiles_t16_17 | drt | 0.7 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t18_16 | tiles_chainSb_tiles_t18_16 | drt | 0.7 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t6_18 | tiles_chainSb_tiles_t6_18 | drt | 0.4 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t8_19 | tiles_chainSb_tiles_t8_19 | drt | 0.1 | last meaningful line 0.0 h ago (544/544 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 18.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-130138 | s2eco-col_h10_r1__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3774665-592 | 3774665 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3699586_short_7e6edf9eeb | so_3699586_short_7e6edf9eeb | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-309173-30534 | 309173 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2778819-23863 | 2778819 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2881342_short_3c791bd40a | so_2881342_short_3c791bd40a | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1554251-4451 | 1554251 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3977969-6789 | 3977969 | winroute | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4012211-26786 | 4012211 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1071643-14096 | 1071643 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1549608 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3851746 | s2eco-dp_col_h9_r0_p2__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-754233 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | otc-1479570-22528 | 1479570 | reroute | 6.6 | last meaningful line 0.1 h ago (2995/2995 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_1_grt | 0.7 | grt_overflow best 0 last 644 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 4_1_cts | 13.1 | last meaningful line 0.2 h ago (69/69 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 4_1_cts | 13.4 | last meaningful line 0.2 h ago (74/74 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-2851217 | kit | 5_2_route | 10.7 | drt_violations best 61153 last 61153 rows 1 | before-window best 61153, window best 61153 | PROGRESS: drt_violations: active iteration at 18145 < best completed total 61153 (in-itera |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 17.0 | drt_violations best 89889 last 89889 rows 1 | before-window best 89889, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 15.7 | drt_violations best 115778 last 115778 rows 1 | before-window best 115778, window best 115778 | PROGRESS: drt_violations: active iteration at 61153 < best completed total 115778 (in-iter |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 16.0 | drt_violations best 115365 last 115365 rows 1 | before-window best 115365, window best 115365 | PROGRESS: drt_violations: active iteration at 61529 < best completed total 115365 (in-iter |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 15.7 | drt_violations best 112371 last 112371 rows 1 | before-window best 112371, window best 112371 | PROGRESS: drt_violations: active iteration at 67411 < best completed total 112371 (in-iter |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 16.2 | drt_violations best 120741 last 120741 rows 1 | before-window best 120741, window best 120741 | PROGRESS: drt_violations: active iteration at 82165 < best completed total 120741 (in-iter |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_2_route | 87.2 | drt_violations best 14674 last 14674 rows 2 | before-window best 93764, window best 14674 | PROGRESS: drt_violations improved 84.4 % in window |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 45.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 66.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 23.1 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 27.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 4_1_cts | 14.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 31.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 29.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 35.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 27.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 46.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 27.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 48.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 22.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 67.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 26.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | postplace_setup | 13.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | postplace_setup | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | postplace_setup | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | postplace_setup | 13.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 68.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | postplace_setup | 12.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 48.7 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 51.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2928923 | s2eco-dp_ot_s81sl_leaf__t51 | - | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 42.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 44.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 52.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 52.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 66.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_ctl-1257125 | s2eco-dp_hd_ctl | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3266844 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 7.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-1230665 | s2eco-dp_ot_s81sl_leaf__t41 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1689501 | s2eco-dp_ot_s81sl_leaf__t73 | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3348091 | s2eco-dp_slw_su_c | - | 6.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 20.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 20.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 17.0 |  | PAUSED: Docker reports the container paused |  |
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
