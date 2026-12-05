# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 150, 'NO-DATA': 42, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 11}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 10.6 | last meaningful line 9.5 h ago (56/482 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc9 | dpkit-fast_route-3155014 | fast_route | tt_setup_repair | 3.3 | repair_TNS best 63725.8 last 63725.8 rows 59 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -311.48 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 6.6 | grt rounds 2 overflow 5:3471 -> 10:2813 | GRT-LABEL: DESIGN-FAIL: overflow 2813 at round 10 > 1000 |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:49460 -> 10:21005 | GRT-LABEL: DESIGN-FAIL: overflow 21005 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 7.8 | grt rounds 2 overflow 5:4739 -> 10:3458 | GRT-LABEL: DESIGN-FAIL: overflow 3458 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 6.2 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:61196 -> 10:38114 | GRT-LABEL: DESIGN-FAIL: overflow 38114 at round 10 > 1000 |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:43945 -> 10:30881 | GRT-LABEL: DESIGN-FAIL: overflow 30881 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | tt_setup_repair | 5.6 | repair_TNS best 107.882 last 107.882 rows 128 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | pregrt_ff_hold | 5.6 | repair_TNS best 122821 last 122821 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_2_route | 5.8 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | postcts_gate_FF | 1.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 5.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1b-1307329 | eco2-eco1b | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco49-3569777 | eco2-eco49 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco5r2-1005881 | eco2-eco5r2 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-fin-924834 | eco2-fin | 6_report | 0.7 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1229742-3961 | 1229742 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (7221/7221 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-1605685-18646 | 1605685 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2250845-14366 | 2250845 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (3753/3753 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | otc-3421337-22117 | 3421337 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (7221/7221 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-3436761-9490 | 3436761 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-479083-22685 | 479083 | 5_2_route | 1.0 | drt_violations best 102124 last 102124 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-923629-3152 | 923629 | detail-launch | 0.7 | last meaningful line 0.1 h ago (257/257 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (1290/1290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_786253_pg_88473 | so_786253_pg_88473 | pg_check | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1039853 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 5507.04 last 5507.04 rows 406 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_4_place_resized | 5.8 | last meaningful line 0.1 h ago (673/673 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_4_place_resized | 5.8 | last meaningful line 0.3 h ago (672/672 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 10.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | hat_gate_before_TT | 6.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (10246/10246 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-723902 | ot_s81sl_leaf__t12 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (10246/10246 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | postcts_gate_TT | 10.0 | last meaningful line 0.1 h ago (107569/107569 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | postcts_gate_TT | 10.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | postcts_gate_TT | 11.3 | last meaningful line -0.0 h ago (69947/69947 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 1.6 | last meaningful line 0.2 h ago (201/201 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1283620-28202 | 1283620 | detail-retry | 1.6 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-138005-25829 | 138005 | retry-route | 2.6 | last meaningful line 0.4 h ago (521/521 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-1394409-26166 | 1394409 | detail-launch | 1.4 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1859236-15355 | 1859236 | detail-launch | 0.8 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1919075-2618 | 1919075 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1998367-31442 | 1998367 | align-grt | 0.6 | last meaningful line 0.5 h ago (161/217 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1998556-9743 | 1998556 | detail-launch | 0.6 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 5.9 | grt_hold_TNS best 394.49 last 394.49 rows 11 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | otc-2385076-1026 | 2385076 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2397056-11286 | 2397056 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2423748-27493 | 2423748 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2457630-5385 | 2457630 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 3.8 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-579639-8268 | 579639 | drt | 2.2 | last meaningful line 0.2 h ago (296/296 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-818754-28110 | 818754 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1617661_pg_59698 | so_1617661_pg_59698 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 11.6 | last meaningful line 0.5 h ago (2356/3539 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-780335 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.7 | overflow best 0.759 last 0.8086 rows 105 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | hat_gate_after_TT | 2.1 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | 5_2_route | 3.3 | last meaningful line 0.1 h ago (265/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_2_route | 10.6 | last meaningful line 0.5 h ago (277/278 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_2_route | 11.5 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_2_route | 11.5 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | 4_1_cts | 1.4 | repair_Viol best 2488 last 2488 rows 182 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.2 | overflow best 0.2924 last 0.6664 rows 107 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | headpdn-sta-2177465-FF | headpdn-sta-2177465-FF | FF | 0.0 | last meaningful line 0.0 h ago (511/513 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1537549-17421 | 1537549 | drt-resume | 1.7 | last meaningful line 0.2 h ago (285/285 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1539320-27994 | 1539320 | inc | 1.7 | last meaningful line 1.0 h ago (230/247 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1620847-32297 | 1620847 | detail-launch | 1.7 | last meaningful line 0.1 h ago (358/358 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1756553-5796 | 1756553 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 1.6 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2055160-11966 | 2055160 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2195365-11651 | 2195365 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 5.9 | last meaningful line 5.8 h ago (58/98 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-2285270-32610 | 2285270 | 3_5_place_dp | 1.4 | last meaningful line 1.3 h ago (51/51 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2428035-2997 | 2428035 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (222/222 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2602978-26451 | 2602978 | 5_2_route | 2.8 | last meaningful line 0.7 h ago (293/294 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | 5_2_route | 3.6 | drt_violations best 67 last 67 rows 8 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | export-watch | 3.5 |  | NO-DATA: empty log |  |
| epyc7 | otc-761242-20810 | 761242 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-782040-22118 | 782040 | job | 0.5 | repair_Violations best 8 last 8 rows 121 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | otc-784045-29263 | 784045 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2314834_pg_14987 | so_2314834_pg_14987 | signoff | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t3-675428-3592529 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t3-675428 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 52.9 | last meaningful line 0.1 h ago (1168/1168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | tt_setup_repair_grt | 12.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 12.1 | last meaningful line 0.3 h ago (1290/2307 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (3520/3526 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 120491 last 120491 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2750889 | col_h9_r2__t1 | pregrt_ff_hold | 0.4 | repair_TNS best 160.081 last 160.081 rows 141 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3123572 | col_h9_r2__t1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3491713 | col_h9_r2__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-4140345 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 1.7 | last meaningful line 0.2 h ago (288/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2124719 | ot_s81sl_leaf__t53 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.ctl-324818 | r8c9.ctl | 3_3_place_gp | 1.5 | overflow best 0.7731 last 0.7731 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-r8c9.opt-424117 | r8c9.opt | 3_3_place_gp | 1.4 | overflow best 0.8172 last 0.8172 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8604/8604 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.1 | last meaningful line 1.0 h ago (49/49 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.0 | last meaningful line 1.0 h ago (50/50 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.9 | overflow best 0.1988 last 0.1988 rows 41 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.0 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3560328 | svc_hi_dsdv_svc_rs__t4 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (326/326 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 5.8 | last meaningful line 0.2 h ago (1383/1383 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | eco2-base-3023962 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-1291002-11868 | 1291002 | drt-resume | 1.1 | last meaningful line 0.2 h ago (285/285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-1676783-28066 | 1676783 | detail_retry | 1.0 | last meaningful line 0.1 h ago (297/297 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2361198-31735 | 2361198 | fresh_final | 0.6 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2546329-29541 | 2546329 | drt-resume | 0.5 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2645637-13635 | 2645637 | probe | 0.5 | last meaningful line 0.3 h ago (45/54 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2797101-14537 | 2797101 | probe | 0.4 | last meaningful line 0.3 h ago (45/53 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2952880-26372 | 2952880 | cor_g | 0.3 | last meaningful line 0.3 h ago (155/198 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3600965-16901 | 3600965 | insert | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3611472-20479 | 3611472 | fresh_final | 2.0 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 10.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 4.9 | last meaningful line 0.8 h ago (99/100 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | codex-g3-geometry-2937191 | codex-g3-geometry | direct | 0.7 | last meaningful line 0.2 h ago (150/150 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | pregrt_ff_hold | 5.7 | repair_TNS best 48027.7 last 48027.7 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 5.0 | last meaningful line 1.5 h ago (1306/1307 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 12.2 | repair_Remaining best 73386 last 73386 rows 197 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (178/178 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 5.7 | last meaningful line 0.3 h ago (55/55 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 3.3 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 5.6 | overflow best 0.5637 last 0.5637 rows 38 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (9539/9539 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3329951 | hd_lep0N | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3331929 | hd_lep0N | 3_3_place_gp | 0.4 | overflow best 0.7316 last 0.7316 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_2_tapbal_grt | 4.7 | last meaningful line 0.0 h ago (56/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 3.0 | last meaningful line 1.0 h ago (56/59 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2334242 | kv3_hg_v1p2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7412/7412 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | tt_setup_repair_grt | 7.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | tt_setup_repair | 7.3 | repair_TNS best 4452.67 last 4452.67 rows 641 | YOUNG: evidence 7.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763825 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.5 | last meaningful line 0.8 h ago (128/128 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2032718 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.4 | last meaningful line 0.5 h ago (128/128 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | pregrt_ff_hold | 4.8 | repair_TNS best 516805 last 516805 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | postcts_gate_FF | 11.9 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (9541/9541 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (9703/9703 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 12.1 | drt_violations best 104253 last 104253 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (9020/9020 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (3889/3889 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (8710/8710 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1468874 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.7 | repair_Remaining best 381241 last 381241 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2695095 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.8 | overflow best 0.7082 last 0.7333 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.3 | last meaningful line 0.8 h ago (87/87 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-1469131-31996 | 1469131 | early-fresh-launch | 1.7 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1742184-9764 | 1742184 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1860106-26685 | 1860106 | detail-retry | 1.5 | last meaningful line 0.1 h ago (247/247 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2061143-11545 | 2061143 | 5_2_route | 1.3 | last meaningful line 0.1 h ago (243/244 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2687956-17811 | 2687956 | detail-launch | 0.9 | last meaningful line 0.2 h ago (262/262 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2695921-31639 | 2695921 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3054768-5491 | 3054768 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 2.4 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-3789354-22909 | 3789354 | FF | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3938936-27776 | 3938936 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3945371-12836 | 3945371 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | codex-g3-geometry-2713743 | codex-g3-geometry | direct | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-1600674 | cbx_q10 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-1584651 | cbx_q10 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 5_2_route | 3.4 | drt_violations best 11741 last 11741 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 11.8 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 1.5 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1655006 | sle_ctl | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_hc2__cla3497502__cl16607c7a-1479398 | slw_hc2 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1179181-21324 | 1179181 | 3_3_place_gp | 1.2 | overflow best 0.0991 last 0.0991 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 5.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 4.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 4.8 | drt_violations best 149537 last 149537 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | otc-2093343-9648 | 2093343 | 2_1_floorplan | 0.4 | last meaningful line 0.3 h ago (255/255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2100204-15669 | 2100204 | detail | 0.5 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2202396-28893 | 2202396 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 4.1 | last meaningful line 0.4 h ago (253/253 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-2465583-420 | 2465583 | sle_su_l0__cl7a55c676__3cf01dd8e66d__lanes1104int.FF | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-2474885-13705 | 2474885 | sle_su_l0__cl7a55c676__3cf01dd8e66d__lanes1104int.FF | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-2522979-29707 | 2522979 | sle_su_l0__cl7a55c676__3cf01dd8e66d__lanes1104int.FF | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-2527837-3592 | 2527837 | sle_su_l0__cl7a55c676__3cf01dd8e66d__lanes1104int.FF | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-2644449-10505 | 2644449 | sle_su_l0__cl7a55c676__3cf01dd8e66d__lanes1104int.FF | 0.1 |  | NO-DATA: empty log |  |
| intel2 | otc-2645791-20879 | 2645791 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2682196-12954 | 2682196 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2682362-15881 | 2682362 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2700272-25863 | 2700272 | FF | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-665319-7204 | 665319 | detail | 1.6 | last meaningful line 0.2 h ago (297/297 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | route | 5.2 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | so_3966284_pg_50695 | so_3966284_pg_50695 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 19.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_1_grt | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-475606-8860 | 475606 | flow | 1.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-920930-18010 | 920930 | flow3 | 0.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | pregrt_ff_hold | 7.7 | repair_TNS best 0 last 0 rows 328 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 11.8 | drt_violations best 345 last 2641 rows 26 | before-window best 482, window best 345 | PROGRESS: drt_violations improved 28.4 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 11.2 | drt_violations best 258 last 3024 rows 26 | before-window best 545, window best 258 | PROGRESS: drt_violations improved 52.7 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 9.9 | drt_violations best 414112 last 414112 rows 3 | before-window best 698685, window best 414112 | PROGRESS: drt_violations improved 40.7 % in window |  |
| epyc7 | otc-2185199-31224 | 2185199 | spread-grt | 0.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 12.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 231 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 12.2 | last meaningful line 0.0 h ago (3507/3507 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 5_1_grt | 6.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
