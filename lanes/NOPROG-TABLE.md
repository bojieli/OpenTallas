# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 63, 'NO-DATA': 30, 'KEEP': 50, 'PROGRESS': 7, 'PAUSED': 92}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | otc-1158383-20436 | 1158383 | merge | 12.9 | last meaningful line 12.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (DIE-S1-OTHERS decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 23.0 | overflow best 0.2268 last 0.4132 rows 2187 | before-window best 0.2268, window best 0.3789 | NO-PROGRESS: overflow best 0.3789 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 15.3 | overflow best 0.2186 last 0.4325 rows 921 | before-window best 0.2186, window best 0.2289 | NO-PROGRESS: overflow best 0.2289 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 5_2_route | 46.5 | drt_violations best 87379 last 87379 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1011357 | ot_s81sl_leaf__t2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-1043433 | ot_s81sl_leaf__t26 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-3993801-32352 | 3993801 | reroute | 1.1 | last meaningful line 0.1 h ago (1550/1550 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-680979-25779 | 680979 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-836237-23665 | 836237 | port | 0.1 | last meaningful line 0.0 h ago (543/544 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-1346980 | s2eco-dp_kv3_pc_v1 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3418448 | s2eco-dp_ot_s81sl_leaf__t47 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-2039652 | s2eco-dp_ot_s81sl_leaf__t54 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-2267015 | s2eco-dp_ot_s81sl_leaf__t71 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | so_2597627_pg_6939 | so_2597627_pg_6939 | abstract_exact | 1.8 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t4_12 | tiles_chainSb_tiles_t4_12 | drt | 0.8 | last meaningful line 0.0 h ago (726/726 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t4_13 | tiles_chainSb_tiles_t4_13 | drt | 0.7 | last meaningful line 0.1 h ago (457/457 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t4_22 | tiles_chainSb_tiles_t4_22 | drt | 0.8 | last meaningful line 0.1 h ago (687/687 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t6_3 | tiles_chainSb_tiles_t6_3 | drt | 0.1 | last meaningful line 0.0 h ago (640/640 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_serdes-3495263 | hd_serdes | abstract_exact | 4.0 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4099784 | kv3_pc_v1 | abstract_exact | 6.8 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3322798 | kv3_pc_v1 | abstract_exact | 7.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 7.3 h < 7.5 h |  |
| epyc13 | otc-1763777-30381 | 1763777 | reroute | 1.0 | last meaningful line 0.1 h ago (1837/1837 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2312001-9805 | 2312001 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2328091-14587 | 2328091 | reroute | 0.2 | last meaningful line 0.0 h ago (1434/1434 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2501383-14562 | 2501383 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-1628633 | s2eco-dp_ot_s81sl_leaf__t38 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1383588_pg_6588 | so_1383588_pg_6588 | pg_check | 0.8 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2039638_pg_88753 | so_2039638_pg_88753 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_2068080_ff_49449 | so_2068080_ff_49449 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_2068080_tt_49449 | so_2068080_tt_49449 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_2089301_pg_92255 | so_2089301_pg_92255 | abstract_exact | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_2160562_pg_23426 | so_2160562_pg_23426 | abstract_exact | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kit-2510217 | kit | 5_2_route | 3.8 | drt_violations best 277 last 277 rows 4 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | otc-780513-6466 | 780513 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | so_1139097_ff_20007 | so_1139097_ff_20007 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_1139097_tt_20007 | so_1139097_tt_20007 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_1567626_ff_5259 | so_1567626_ff_5259 | sta | 0.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1567626_tt_5259 | so_1567626_tt_5259 | sta | 0.1 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1584076 | kv3_pc_v1 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 13.4 | drt_violations best 224033 last 224033 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | kvlane_pc_2090706 | kvlane_pc_2090706 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1408056-4911 | 1408056 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3161275-5821 | 3161275 | reroute | 3.7 | last meaningful line 0.2 h ago (1534/1534 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-3307192-9899 | 3307192 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3414010-18766 | 3414010 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3425788-32320 | 3425788 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (245/245 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3478954-6705 | 3478954 | base | 0.9 | last meaningful line 0.5 h ago (72/72 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3965384-19929 | 3965384 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9229/9229 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-647369-14864 | 647369 | spread | 0.5 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-2940210 | s2eco-dp_kv3_pc_v1 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2579489 | s2eco-dp_kv3_pc_v1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc7 | so_1096872_short_f31d6b620b | so_1096872_short_f31d6b620b | stage1_kvlane | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | so_1217622_ff_67217 | so_1217622_ff_67217 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_1217622_tt_67217 | so_1217622_tt_67217 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-3380860 | cbn_q00 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kit-866362 | kit | 5_2_route | 3.7 | drt_violations best 65995 last 65995 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-675540 | kv3_pc_v1 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-3914848 | ot_s81sl_leaf__t39 | 5_2_route | 2.4 | drt_violations best 48243 last 48243 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-1166179 | ot_s81sl_leaf__t8 | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (293/1298 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-1281181 | slw_su_c | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2224090 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.4 | overflow best 0.6534 last 0.6534 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | ot-rb-443453-0-digest | ot-rb-443453-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-396492-24969 | 396492 | reroute | 2.0 | last meaningful line 0.2 h ago (1569/1569 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-718996-32058 | 718996 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2928923 | s2eco-dp_ot_s81sl_leaf__t51 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t4_24 | tiles_chainSb_tiles_t4_24 | drt | 0.0 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t4_6 | tiles_chainSb_tiles_t4_6 | drt | 0.1 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t4_7 | tiles_chainSb_tiles_t4_7 | drt | 0.7 | last meaningful line 0.0 h ago (683/683 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t5_10 | tiles_chainSb_tiles_t5_10 | drt | 0.2 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t5_24 | tiles_chainSb_tiles_t5_24 | drt | 0.5 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t7_9 | tiles_chainSb_tiles_t7_9 | drt | 0.1 | last meaningful line 0.0 h ago (558/558 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | abstract_exact | 35.3 | last meaningful line 1.7 h ago (7/7 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-2871445-12458 | 2871445 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 17.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 17.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-23051 | s2eco-dp_slw_su_c | s2close.queue | 5.2 | last meaningful line 5.0 h ago (124/124 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | so_3742505_ff_25020 | so_3742505_ff_25020 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (197/197 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | so_3742505_tt_25020 | so_3742505_tt_25020 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (197/197 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | so_3743963_short_639d24fc68 | so_3743963_short_639d24fc68 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t3_20 | tiles_chainSb_tiles_t3_20 | drt | 0.7 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t3_21 | tiles_chainSb_tiles_t3_21 | drt | 0.2 | last meaningful line 0.0 h ago (565/565 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t4_10 | tiles_chainSb_tiles_t4_10 | drt | 0.8 | last meaningful line 0.0 h ago (693/693 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t5_20 | tiles_chainSb_tiles_t5_20 | drt | 0.5 | last meaningful line 0.0 h ago (485/485 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t5_9 | tiles_chainSb_tiles_t5_9 | drt | 0.2 | last meaningful line 0.0 h ago (528/528 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_e7sb_fix_t8_13 | tiles_e7sb_fix_t8_13 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | affectionate_agnesi | affectionate_agnesi | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 8.7 | last meaningful line 1.2 h ago (447/448 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 9.0 | last meaningful line 1.2 h ago (447/448 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 8.7 | last meaningful line 1.2 h ago (448/449 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 9.2 | last meaningful line 1.0 h ago (447/448 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_2_route | 80.2 | last meaningful line 0.5 h ago (346/347 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2248918 | s2eco-col_h10_r1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_422331_short_a5cccc5e68 | so_422331_short_a5cccc5e68 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2379456-29558 | 2379456 | apply | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv0713a75a-321283 | s2eco-col_h10_r1__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14-1474315 | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2416396_short_156f113ff0 | so_2416396_short_156f113ff0 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r0_p4__t1__pvcc166a6d-83747 | s2eco-col_h10_r0_p4__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1632034 | s2eco-col_h10_r2__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3742907 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-399979 | col_h10_r0_p4__t1 | abstract_exact | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-395862 | col_h10_r0_p4__t1 | abstract_exact | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1407612-20574 | 1407612 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3345120 | s2eco-col_h9_r0_p2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-4027926 | s2eco-col_h9_r0_p4__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_4006129_short_214e368fed | so_4006129_short_214e368fed | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2675876 | col_h10_r0_p4__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-743981-27417 | 743981 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-270375-18719 | 270375 | s2close.queue | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1114281 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3567280 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1055949 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 9.0 | last meaningful line 0.6 h ago (314/314 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 12.8 | drt_violations best 73 last 122 rows 54 | before-window best 99, window best 73 | PROGRESS: drt_violations improved 26.3 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2622874 | kv3_pc_v1 | abstract_exact | 10.0 | last meaningful line 0.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 8.8 | last meaningful line 8.8 h ago (11/11 lines) | PROGRESS: computing (0.98 cores), quiet 8.76 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | otc-125574-2830 | 125574 | drt | 10.5 | last meaningful line 5.8 h ago (344/344 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 11.1 | last meaningful line 11.0 h ago (8/8 lines) | PROGRESS: computing (1 cores), quiet 11.01 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 10.0 | drt_violations best 89889 last 89889 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 38.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 59.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv799da6f8-3343355 | s2eco-col_h10_r1__t1 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-410417 | s2eco-dp_ot_s81sl_leaf__t28 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 16.1 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 26.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 22.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 20.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 4_1_cts | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 24.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 24.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 22.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | stage1 | 35.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 28.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 24.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 20.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 39.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 20.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 41.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv-484228 | kv3_pv | 4_1_cts | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1-985137 | kv3_pv_v1 | 4_1_cts | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12-1143970 | kv3_pv_v12 | 4_1_cts | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 4_1_cts | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 4_1_cts | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 3_5_place_dp | 6.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-2315044 | kv3_pv_v2 | 3_5_place_dp | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-2706902 | kv3_pv_v2n | 3_5_place_dp | 6.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 3_5_place_dp | 5.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v3n-583555 | kv3_pv_v3n | 3_5_place_dp | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4-621724 | kv3_pv_v4 | 3_5_place_dp | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4e-669783 | kv3_pv_v4e | 3_5_place_dp | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6e-515151 | kv3_pv_v6e | 3_5_place_dp | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6ne-531640 | kv3_pv_v6ne | postplace_setup | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8-542174 | kv3_pv_v8 | postplace_setup | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8e-555144 | kv3_pv_v8e | postplace_setup | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pve-564169 | kv3_pve | 3_5_place_dp | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 60.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 15.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | 3_5_place_dp | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5-3526159 | kv3_pv_v5 | 3_5_place_dp | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | 3_5_place_dp | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | 3_5_place_dp | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | 3_5_place_dp | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 61.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | postplace_setup | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 41.7 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 44.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 35.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kit-2851217 | kit | 5_2_route | 3.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 37.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 45.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 45.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 59.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-col_h10_r2__t1__clac068e56-818005 | s2eco-col_h10_r2__t1 | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-2367953 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_eng__t1-945000 | s2eco-dp_eng__t1 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_hd_ctl-203458 | s2eco-dp_hd_ctl | - | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-3238496 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-326987 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 5.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3266844 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2160523 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2508338 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-906701 | s2eco-dp_ot_s81sl_leaf__t41 | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2539221 | s2eco-dp_ot_s81sl_leaf__t73 | - | 3.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 13.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 13.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 10.0 |  | PAUSED: Docker reports the container paused |  |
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
