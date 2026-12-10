# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'NO-DATA': 29, 'YOUNG': 102, 'KEEP': 49, 'PROGRESS': 4, 'PAUSED': 50}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_1_grt | 8.1 | grt rounds 2 overflow 5:84799 -> 10:6166 | GRT-LABEL: DESIGN-FAIL: overflow 6166 at round 10 > 1000 |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:88486 -> 10:1971 | GRT-LABEL: DESIGN-FAIL: overflow 1971 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hub_Wi-2351573 | kv3_hub_Wi | 5_1_grt | 2.3 | grt rounds 2 overflow 5:11304 -> 10:5581 | GRT-LABEL: DESIGN-FAIL: overflow 5581 at round 10 > 1000 |  |
| epyc10 | colcredit_merge | colcredit_merge | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 3_3_place_gp | 0.7 | overflow best 0.3025 last 0.3379 rows 56 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (9837/9837 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-1652993 | ot_s81sl_leaf__t17 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4043/4043 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1554153 | ot_s81sl_leaf__t24 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1947020 | ot_s81sl_leaf__t44 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-1800401 | ot_s81sl_leaf__t60 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5792/5792 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3961138 | ot_s81sl_leaf__t65 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-1193411 | ot_s81sl_leaf__t71 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (318/1327 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2042395-11898 | 2042395 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-2874926 | s2eco-dp_cbn_q01 | s2close.queue | 2.0 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v5-2783398 | s2eco-dp_kv3_hgi_v5 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-1076498 | s2eco-dp_serdes__t1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_sle_hc2__cl9c4c4509__cl3edce1b8-1409317 | s2eco-dp_sle_hc2 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-694187 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (17/17 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_1209949_short_c3ea222820 | so_1209949_short_c3ea222820 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1942099_ff_20365 | so_1942099_ff_20365 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_1942099_tt_20365 | so_1942099_tt_20365 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2614571_pg_80461 | so_2614571_pg_80461 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-189187 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (2488/2489 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 1.3 | overflow best 0.1987 last 0.1987 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | so_1497530_ff_90669 | so_1497530_ff_90669 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1497530_tt_90669 | so_1497530_tt_90669 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_543945_pg_76673 | so_543945_pg_76673 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-308574-14015 | 308574 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-331312-5988 | 331312 | column | 0.3 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-670216 | s2eco-dp_hd_lep0N_w | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | so_309298_ff_43367 | so_309298_ff_43367 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_309298_tt_43367 | so_309298_tt_43367 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3135601_ff_11691 | so_3135601_ff_11691 | s2close.queue | 1.5 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_3135601_tt_11691 | so_3135601_tt_11691 | s2close.queue | 1.5 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_3726728_ff_83935 | so_3726728_ff_83935 | s2close.queue | 1.0 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3726728_tt_83935 | so_3726728_tt_83935 | s2close.queue | 1.0 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_m8o_t4_11 | tiles_qc8r_m8o_t4_11 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t12_19 | tiles_qc8r_tiles_t12_19 | drt | 0.7 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_20 | tiles_qc8r_tiles_t12_20 | drt | 0.8 | last meaningful line 0.1 h ago (515/515 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_21 | tiles_qc8r_tiles_t12_21 | drt | 0.9 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_22 | tiles_qc8r_tiles_t13_22 | drt | 0.7 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_19 | tiles_qc8r_tiles_t15_19 | drt | 0.8 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_21 | tiles_qc8r_tiles_t15_21 | drt | 0.9 | last meaningful line 0.0 h ago (826/826 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_22 | tiles_qc8r_tiles_t16_22 | drt | 0.6 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_21 | tiles_qc8r_tiles_t17_21 | drt | 0.9 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t17_22 | tiles_qc8r_tiles_t17_22 | drt | 0.8 | last meaningful line 0.0 h ago (571/571 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t1_10 | tiles_qc8r_tiles_t1_10 | drt | 0.1 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t21_19 | tiles_qc8r_tiles_t21_19 | drt | 0.3 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t21_22 | tiles_qc8r_tiles_t21_22 | drt | 0.3 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t24_19 | tiles_qc8r_tiles_t24_19 | drt | 0.7 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_19 | tiles_qc8r_tiles_t26_19 | drt | 0.7 | last meaningful line 0.0 h ago (721/721 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t26_22 | tiles_qc8r_tiles_t26_22 | drt | 0.6 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t27_20 | tiles_qc8r_tiles_t27_20 | drt | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t29_2 | tiles_qc8r_tiles_t29_2 | drt | 0.4 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t2_12 | tiles_qc8r_tiles_t2_12 | drt | 0.0 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t30_17 | tiles_qc8r_tiles_t30_17 | drt | 0.3 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t30_36 | tiles_qc8r_tiles_t30_36 | drt | 0.3 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t31_14 | tiles_qc8r_tiles_t31_14 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t31_24 | tiles_qc8r_tiles_t31_24 | drt | 0.3 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t35_24 | tiles_qc8r_tiles_t35_24 | drt | 0.3 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t37_5 | tiles_qc8r_tiles_t37_5 | drt | 0.1 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t40_34 | tiles_qc8r_tiles_t40_34 | drt | 0.3 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t40_7 | tiles_qc8r_tiles_t40_7 | drt | 0.3 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t41_12 | tiles_qc8r_tiles_t41_12 | drt | 0.2 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t46_7 | tiles_qc8r_tiles_t46_7 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | acl-134562 | acl | s2close.queue | 0.6 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | charming_chebyshev | charming_chebyshev | s2close.queue | 2.1 | last meaningful line 0.5 h ago (56/56 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3305439 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 1.3 | last meaningful line 0.2 h ago (354/355 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-440257-22934 | 440257 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-828015-24165 | 828015 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-1055028 | s2eco-dp_kv3_hgi_v4 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-hc_qkd_hr_core_tx__164_16x164_16-822451 | s2eco-hc_qkd_hr_core_tx__164_16x164_16 | s2close2 | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_809842_short_f51da401e9 | so_809842_short_f51da401e9 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t13_20 | tiles_qc8r_tiles_t13_20 | drt | 0.3 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_20 | tiles_qc8r_tiles_t15_20 | drt | 0.9 | last meaningful line 0.0 h ago (763/763 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t17_20 | tiles_qc8r_tiles_t17_20 | drt | 0.8 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t18_20 | tiles_qc8r_tiles_t18_20 | drt | 0.9 | last meaningful line 0.0 h ago (716/716 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t18_22 | tiles_qc8r_tiles_t18_22 | drt | 0.9 | last meaningful line 0.0 h ago (983/983 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t22_19 | tiles_qc8r_tiles_t22_19 | drt | 0.6 | last meaningful line 0.0 h ago (903/903 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t22_20 | tiles_qc8r_tiles_t22_20 | drt | 0.8 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t22_22 | tiles_qc8r_tiles_t22_22 | drt | 0.6 | last meaningful line 0.0 h ago (780/780 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t24_22 | tiles_qc8r_tiles_t24_22 | drt | 0.8 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t25_22 | tiles_qc8r_tiles_t25_22 | drt | 0.2 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t26_20 | tiles_qc8r_tiles_t26_20 | drt | 0.7 | last meaningful line 0.0 h ago (653/653 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | busy_hugle | busy_hugle | t53b | 1.3 | last meaningful line 1.3 h ago (144/144 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-2278839 | kv3_hub_Wi | 3_3_place_gp | 2.9 | overflow best 0.0995 last 0.0995 rows 47 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1541133 | kv3_pv_v12e | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (1384/1384 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.2 | overflow best 0.6416 last 0.6416 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-3331005-14498 | 3331005 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-1438119 | s2eco-dp_ot_s81sl_leaf__t42 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-2089380 | s2eco-dp_slw_st_a_v2 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2010173_pg_22978 | so_2010173_pg_22978 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2153385 | hd_lep0N_w | 5_2_route | 5.9 | drt_violations best 406 last 406 rows 10 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3862361 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.7 | overflow best 0.2997 last 0.4114 rows 94 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 4.9 | drt_violations best 46795 last 46795 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3500407 | ot_s81sl_leaf__t37 | 5_2_route | 4.8 | drt_violations best 44869 last 44869 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-52246 | ot_s81sl_leaf__t39 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t51-114693 | ot_s81sl_leaf__t51 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3882291 | ot_s81sl_leaf__t53 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 2.2 | last meaningful line 0.1 h ago (306/307 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-2446291 | ot_s81sl_leaf__t59 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3832223 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.7 | overflow best 0.3028 last 0.3994 rows 95 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-1087131-31211 | 1087131 | s2close.queue | 0.9 | last meaningful line 0.4 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_spn_end-344939 | s2eco-dp_hd_spn_end | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t12_22 | tiles_qc8r_tiles_t12_22 | drt | 0.7 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t13_19 | tiles_qc8r_tiles_t13_19 | drt | 0.6 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_22 | tiles_qc8r_tiles_t15_22 | drt | 0.7 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t17_19 | tiles_qc8r_tiles_t17_19 | drt | 0.8 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_19 | tiles_qc8r_tiles_t18_19 | drt | 0.7 | last meaningful line 0.0 h ago (788/788 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t18_21 | tiles_qc8r_tiles_t18_21 | drt | 0.6 | last meaningful line 0.1 h ago (642/642 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t22_21 | tiles_qc8r_tiles_t22_21 | drt | 0.6 | last meaningful line 0.0 h ago (589/589 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t24_21 | tiles_qc8r_tiles_t24_21 | drt | 0.3 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t26_21 | tiles_qc8r_tiles_t26_21 | drt | 0.6 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t27_19 | tiles_qc8r_tiles_t27_19 | drt | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t27_22 | tiles_qc8r_tiles_t27_22 | drt | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 5_2_route | 13.3 | drt_violations best 77999 last 77999 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | otc-2319486-17692 | 2319486 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-504546-24401 | 504546 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2139900 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t1-1891515 | s2eco-dp_ot_s81sl_leaf__t1 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | so_1369865_pg_33764 | so_1369865_pg_33764 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_1572505_ff_734 | so_1572505_ff_734 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_1572505_tt_734 | so_1572505_tt_734 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_4085190_pg_2408 | so_4085190_pg_2408 | pg_check | 0.5 | last meaningful line 0.3 h ago (34/34 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1647773_short_1d1dffa020 | so_1647773_short_1d1dffa020 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1812427_short_d98d25b7d3 | so_1812427_short_d98d25b7d3 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1910852_short_00efc9910a | so_1910852_short_00efc9910a | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_1938805_short_9a6d47c018 | so_1938805_short_9a6d47c018 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3633824-26594 | 3633824 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2398414_short_ccba8fb3b1 | so_2398414_short_ccba8fb3b1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-341469-30049 | 341469 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_813496_short_f4e6ccb6c8 | so_813496_short_f4e6ccb6c8 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2078381-4951 | 2078381 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2137527-28105 | 2137527 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2513523-13453 | 2513523 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3141353_pg_1962 | so_3141353_pg_1962 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_787714_pg_3663 | so_787714_pg_3663 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-296902-20700 | 296902 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3028348-32122 | 3028348 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3243072-20476 | 3243072 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-4186983-27426 | 4186983 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_134282_short_9c356b8913 | so_134282_short_9c356b8913 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2995689 | hd_lep0N | 5_1_grt | 2.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 13.2 | drt_violations best 51127 last 51127 rows 1 | before-window best 51127, window best 51127 | PROGRESS: drt_violations: active iteration at 40785 < best completed total 51127 (in-itera |  |
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 11.0 | drt_violations best 551 last 2066 rows 18 | before-window best 85179, window best 551 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 8.2 | overflow best 0.2497 last 0.3644 rows 2525 | before-window best 0.2976, window best 0.2497 | PROGRESS: overflow improved 16.1 % in window |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 11.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 5_2_route | 12.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 11.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | 5_2_route | 11.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | 5_2_route | 11.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2082677-31496 | 2082677 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3908676-29028 | 3908676 | s2close.queue | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_ctl-988109 | s2eco-dp_hd_ctl | - | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 40.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 40.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | so_761672_ff_23772 | so_761672_ff_23772 | s2close2 | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | so_761672_tt_23772 | so_761672_tt_23772 | s2close2 | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-2474885 | ot_s81sl_leaf__t21 | 3_5_place_dp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_1_place_gp_skip_io | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_1_place_gp_skip_io | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_2_place_iop | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_1_grt | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_1_place_gp_skip_io | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 3.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | 5_2_route | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-197488 | ot_s81sl_leaf__t6 | 3_3_place_gp | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-720232-378 | 720232 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 17.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 13.0 |  | PAUSED: Docker reports the container paused |  |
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
