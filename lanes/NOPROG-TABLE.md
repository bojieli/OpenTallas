# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 56, 'NO-DATA': 46, 'KEEP': 45, 'PROGRESS': 4, 'PAUSED': 74}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 18.2 | last meaningful line 18.0 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL decides; never |
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 24.3 | drt_violations best 551 last 2140 rows 30 | before-window best 551, window best 2140 | NO-PROGRESS: drt_violations best 2140 vs 551 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 52.2 | overflow best 0.2497 last 0.3596 rows 18194 | before-window best 0.2497, window best 0.3351 | NO-PROGRESS: overflow best 0.3351 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 16.7 | last meaningful line 16.5 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 15.4 | last meaningful line 15.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2084665 | ot_s81sl_leaf__t29 | 5_1_grt | 1.3 | last meaningful line 0.8 h ago (319/1338 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t47-2426852 | ot_s81sl_leaf__t47 | generate_abstract | 7.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-2463567 | ot_s81sl_leaf__t52 | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (319/1334 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1884132 | ot_s81sl_leaf__t62 | abstract_exact | 10.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3279741-4196 | 3279741 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3911551-13979 | 3911551 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbf_q00__cl1b5a6458-1302362 | s2eco-dp_cbf_q00 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q00__cl622f65d2-1842152 | s2eco-dp_cbn_q00 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cld9ff4c40-3267118 | s2eco-dp_cbn_q01 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 10.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-1390938 | s2eco-dp_ot_s81sl_leaf__t71 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-3206302 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_2811346_short_6747ab3524 | so_2811346_short_6747ab3524 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2936842_ff_40759 | so_2936842_ff_40759 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_2936842_tt_40759 | so_2936842_tt_40759 | abstract_exact | 0.7 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_3794203_short_326e7a0b8a | so_3794203_short_326e7a0b8a | generate_abstract | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_84012_pg_50831 | so_84012_pg_50831 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_serdes-2797089 | hd_serdes | 5_2_route | 2.2 | drt_violations best 55341 last 55341 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2811829-342 | 2811829 | session | 2.2 | last meaningful line 0.2 h ago (407/407 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-3008127-16262 | 3008127 | session | 2.0 | last meaningful line 0.2 h ago (402/402 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-3047955-15842 | 3047955 | session | 2.0 | last meaningful line 0.2 h ago (393/393 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-3212815-25980 | 3212815 | session | 1.8 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3217297-22981 | 3217297 | session | 1.8 | last meaningful line 0.2 h ago (345/345 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3242594-2866 | 3242594 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3854637-22185 | 3854637 | session | 1.0 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3859473-31715 | 3859473 | session | 1.0 | last meaningful line 0.2 h ago (334/334 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-4131142-17368 | 4131142 | stage1 | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-4149728-28458 | 4149728 | session | 0.7 | last meaningful line 0.2 h ago (203/203 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-553062-22208 | 553062 | stage1 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-77099-7628 | 77099 | stage1 | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_spn_end-274934 | s2eco-dp_hd_spn_end | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 28.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | postcts_gate_TT | 2.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (1940/1940 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | pregrt_ff_hold | 1.3 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 5.2 | drt_violations best 86820 last 86820 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 5_2_route | 5.7 | drt_violations best 19147 last 19147 rows 2 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-979529 | slw_su_c | 6_report | 9.7 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2318595-18284 | 2318595 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-3347846-29412 | 3347846 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (12/12 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-2013144 | s2eco-dp_kv3_io_cor_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | s2wide_535615 | s2wide_535615 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | so_2485737_tt_59459 | so_2485737_tt_59459 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_2580358_ff_48746 | so_2580358_ff_48746 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_2580358_tt_48746 | so_2580358_tt_48746 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_2896597_ff_63761 | so_2896597_ff_63761 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_2896597_tt_63761 | so_2896597_tt_63761 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3645586 | kv3_pc_v1 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-3631367 | kv3_pc_v1 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3638226 | sle_ctl | 3_3_place_gp | 0.9 | overflow best 0.2285 last 0.4668 rows 413 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 14.5 | last meaningful line 0.8 h ago (1451/2455 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | qccg2_fix2_t16_19 | qccg2_fix2_t16_19 | drt_fix | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | qccg2_fix2_t17_19 | qccg2_fix2_t17_19 | drt_fix | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | qccg2_fix2_t19_19 | qccg2_fix2_t19_19 | drt_fix | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | qccg2_fix2_t21_19 | qccg2_fix2_t21_19 | drt_fix | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | qccg2_fix2_t24_19 | qccg2_fix2_t24_19 | drt_fix | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | qccg2_fix2_t25_19 | qccg2_fix2_t25_19 | drt_fix | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3404317 | sle_hc2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5543/5543 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-751158 | slw_su_c | 6_report | 15.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 4.0 | overflow best 0.2993 last 0.5423 rows 164 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-1138345-31253 | 1138345 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1208554-11438 | 1208554 | s81.t.serdes__t16 | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1577976-22414 | 1577976 | session | 0.3 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1653978-30662 | 1653978 | s81.t.serdes__t1__clb45db5be | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1785406-6410 | 1785406 | session | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4048982-25495 | 4048982 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_1456082_ff_42806 | so_1456082_ff_42806 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_1456082_tt_42806 | so_1456082_tt_42806 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_1702623_ff_54578 | so_1702623_ff_54578 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | so_1702623_tt_54578 | so_1702623_tt_54578 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | agitated_mestorf | agitated_mestorf | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_lep0N-2601628 | hd_lep0N | 6_report | 16.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1044182-29759 | 1044182 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3726100-24847 | 3726100 | s2close.queue | 4.7 | last meaningful line 4.5 h ago (11/11 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-616252-15880 | 616252 | - | 7.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-874419-1285 | 874419 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-994056-11777 | 994056 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-257259 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-1594780 | s2eco-dp_ot_s81sl_leaf__t10 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-4069116 | s2eco-dp_ot_s81sl_leaf__t10 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t14-3848189 | s2eco-dp_ot_s81sl_leaf__t14 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl2456157b-1159096 | s2eco-dp_ot_s81sl_leaf__t24 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t39-2883085 | s2eco-dp_ot_s81sl_leaf__t39 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | so_1019857_ff_64000 | so_1019857_ff_64000 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1019857_tt_64000 | so_1019857_tt_64000 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_946970_ff_77542 | so_946970_ff_77542 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_946970_tt_77542 | so_946970_tt_77542 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 3_3_place_gp | 3.6 | overflow best 0.2983 last 0.7545 rows 427 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-703900 | ot_s81sl_leaf__t8 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (748/748 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t45-3164608 | s2eco-dp_ot_s81sl_leaf__t45 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-273788 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_128187_ff_74353 | so_128187_ff_74353 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_128187_tt_74353 | so_128187_tt_74353 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_521431_ff_45160 | so_521431_ff_45160 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_521431_tt_45160 | so_521431_tt_45160 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | tender_bardeen | tender_bardeen | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-103832 | col_h9_r0_p1__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-571097-5477 | 571097 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-62469-9643 | 62469 | abstract_exact | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc1b82625-3794501 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc382fb14-330672 | s2eco-dp_col_h9_r1__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_462537_short_7e6edf9eeb | so_462537_short_7e6edf9eeb | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_530717_short_156f113ff0 | so_530717_short_156f113ff0 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2628663 | col_h9_r0_p3__t1 | 5_2_route | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1988678_short_a31e6a0076 | so_1988678_short_a31e6a0076 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1020716 | col_h9_r1__t1 | 5_2_route | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1045559-6687 | 1045559 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_740371_pg_32648 | so_740371_pg_32648 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_752680_pg_46577 | so_752680_pg_46577 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1662807-29111 | 1662807 | s2close.queue | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3190925-165 | 3190925 | abstract_exact | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_4102347_ff_63473 | so_4102347_ff_63473 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_4102347_tt_63473 | so_4102347_tt_63473 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc13 | cm_armA_merge | cm_armA_merge | route | 9.0 | last meaningful line 2.5 h ago (81/82 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | 5_2_route | 16.7 | drt_violations best 10009 last 10009 rows 2 | before-window best 87395, window best 10009 | PROGRESS: drt_violations improved 88.5 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 12.3 | overflow best 0.2183 last 0.5446 rows 1185 | before-window best 0.2968, window best 0.2183 | PROGRESS: overflow improved 26.4 % in window |  |
| epyc8 | otc-3735207-29142 | 3735207 | STAGE1_ADVISORY | 16.4 | last meaningful line 1.4 h ago (14/14 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 27.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 27.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 27.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 40.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-881825 | s2eco-dp_kv3_pc | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 25.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t53__clb66fa5cb-253889 | s2eco-dp_ot_s81sl_leaf__t53 | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t60-252830 | s2eco-dp_ot_s81sl_leaf__t60 | - | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 3_5_place_dp | 9.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 7.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 26.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 26.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 27.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 26.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 27.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 27.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 5.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 9.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 20.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 22.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 3_5_place_dp | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 3_5_place_dp | 16.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 84.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 84.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 22.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 29.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 29.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 29.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 41.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 42.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 22.7 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 25.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 23.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 24.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 27.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 4_1_cts | 16.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 16.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 16.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 18.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 26.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 26.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 40.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 22.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 28.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 27.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 22.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 25.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 61.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 57.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-1711061 | s2eco-dp_col_h9_r1__t1 | - | 6.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 8.6 |  | PAUSED: Docker reports the container paused |  |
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
