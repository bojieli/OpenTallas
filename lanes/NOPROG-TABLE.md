# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 21:47 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 3, 'YOUNG': 62, 'NO-DATA': 28, 'KEEP': 36, 'PROGRESS': 6, 'PAUSED': 97, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 18.3 | last meaningful line 18.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 18.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 32.5 | overflow best 0.2268 last 0.5281 rows 3081 | before-window best 0.2268, window best 0.3737 | NO-PROGRESS: overflow best 0.3737 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 20.6 | last meaningful line 20.1 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 24.8 | overflow best 0.2186 last 0.4767 rows 1700 | before-window best 0.2186, window best 0.3563 | NO-PROGRESS: overflow best 0.3563 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_1_grt | 6.2 | grt rounds 1 overflow 5:2754 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-kv3_hg_v1p4-3333918 | kv3_hg_v1p4 | 5_1_grt | 1.5 | grt rounds 1 overflow 5:61469 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3328757 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 1.5 | grt rounds 2 overflow 5:28213 -> 10:16945 | GRT-LABEL: DESIGN-FAIL: overflow 16945 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 6.2 | drt_violations best 46624 last 46624 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1489781-10216 | 1489781 | s2close.queue | 2.3 | last meaningful line 2.3 h ago (15/15 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-2832609-10349 | 2832609 | place | 1.2 | repair_Remaining best 443626 last 443626 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-4181621-30871 | 4181621 | winroute | 0.1 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-1088547 | s2eco-dp_kv3_pc_v1 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-4017371 | s2eco-dp_ot_s81sl_leaf__t26 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-1579115 | s2eco-dp_ot_s81sl_leaf__t28 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-1405002 | s2eco-dp_ot_s81sl_leaf__t62 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | so_3657648_short_afb71bf6d5 | so_3657648_short_afb71bf6d5 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t12_2 | tiles_chainSb_tiles_t12_2 | drt | 0.1 | last meaningful line 0.0 h ago (782/782 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t19_21 | tiles_chainSb_tiles_t19_21 | drt | 0.4 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t22_16 | tiles_chainSb_tiles_t22_16 | drt | 0.2 | last meaningful line 0.0 h ago (478/478 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t23_22 | tiles_chainSb_tiles_t23_22 | drt | 0.1 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r889141819-3456336 | kv3_hg_v1__r889141819 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-3451524 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3447910 | kv3_hg_v1__r8dffc461a | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 16.5 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3434061 | ot_s81sl_leaf__t44 | 5_2_route | 1.4 | drt_violations best 35143 last 35143 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | postcts_gate_TT | 4.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 1.4 | repair_Remaining best 447242 last 447242 rows 91 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-3945766 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 0.7 | overflow best 0.8356 last 0.8356 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3372812 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.4 | overflow best 0.7082 last 0.7082 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | otc-3085571-27050 | 3085571 | 5_1_grt | 1.8 | last meaningful line 1.6 h ago (390/1405 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-3101239-5510 | 3101239 | 3_3_place_gp | 1.8 | overflow best 0.3062 last 0.4441 rows 157 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-3112153-192 | 3112153 | 3_3_place_gp | 1.8 | overflow best 0.2952 last 0.2959 rows 139 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-3313256-1255 | 3313256 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3313450-18873 | 3313450 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3315262-31407 | 3315262 | scan_otheavy | 1.5 |  | NO-DATA: empty log |  |
| epyc14 | otc-3374709-19685 | 3374709 | validate | 1.4 | last meaningful line 0.3 h ago (1316/1317 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 1.4 | repair_TNS best 928839 last 928839 rows 6 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-3499164-12349 | 3499164 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (335/336 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3976671-1927 | 3976671 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5958/5958 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_1104158_pg_39241 | so_1104158_pg_39241 | pg_check | 0.8 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-1992975 | slw_su_c | 5_2_route | 8.6 | drt_violations best 14472 last 14472 rows 3 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | ot-rb-2348943-0-digest | ot-rb-2348943-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-459428-28632 | 459428 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-718996-32058 | 718996 | - | 11.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-778439-19405 | 778439 | winroute | 0.0 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-84519-833 | 84519 | phase | 0.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_643336_ff_66456 | so_643336_ff_66456 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_643336_tt_66456 | so_643336_tt_66456 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t16_22 | tiles_chainSb_tiles_t16_22 | drt | 0.1 | last meaningful line 0.0 h ago (567/567 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_8 | tiles_chainSb_tiles_t16_8 | drt | 0.2 | last meaningful line 0.0 h ago (488/488 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_17 | tiles_chainSb_tiles_t19_17 | drt | 0.8 | last meaningful line 0.0 h ago (702/702 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t20_21 | tiles_chainSb_tiles_t20_21 | drt | 0.6 | last meaningful line 0.0 h ago (689/689 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t28_15 | tiles_chainSb_tiles_t28_15 | drt | 0.0 | last meaningful line 0.0 h ago (522/522 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t4_17 | tiles_chainSb_tiles_t4_17 | drt | 0.5 | last meaningful line 0.0 h ago (667/667 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2637441-4255 | 2637441 | stage2 | 0.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3792420-23431 | 3792420 | winroute | 0.1 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3793051-4699 | 3793051 | winroute | 0.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3802877-25917 | 3802877 | winroute | 0.0 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3815646-30851 | 3815646 | winroute | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3829703-19733 | 3829703 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-832007-32071 | 832007 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 8.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1689501 | s2eco-dp_ot_s81sl_leaf__t73 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2817027_ff_91506 | so_2817027_ff_91506 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (273/273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2817027_tt_91506 | so_2817027_tt_91506 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (273/273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3298512_pg_70140 | so_3298512_pg_70140 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3336307_short_7304e45794 | so_3336307_short_7304e45794 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3697988_ff_44419 | so_3697988_ff_44419 | sta | 0.2 | last meaningful line 0.0 h ago (904/904 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3697988_tt_44419 | so_3697988_tt_44419 | sta | 0.2 | last meaningful line 0.0 h ago (890/890 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3742628_ff_69545 | so_3742628_ff_69545 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3742628_tt_69545 | so_3742628_tt_69545 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t10_24 | tiles_chainSb_tiles_t10_24 | drt | 0.1 | last meaningful line 0.0 h ago (591/591 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t11_10 | tiles_chainSb_tiles_t11_10 | drt | 0.9 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t13_21 | tiles_chainSb_tiles_t13_21 | drt | 0.0 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t14_25 | tiles_chainSb_tiles_t14_25 | drt | 0.1 | last meaningful line 0.0 h ago (613/613 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t15_4 | tiles_chainSb_tiles_t15_4 | drt | 0.1 | last meaningful line 0.0 h ago (887/887 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t26_11 | tiles_chainSb_tiles_t26_11 | drt | 0.3 | last meaningful line 0.0 h ago (514/514 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 5_1_grt | 22.5 | last meaningful line 0.0 h ago (343/349 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | serdes_final_bind | 89.7 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_115377_short_5e65039630 | so_115377_short_5e65039630 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_174706_short_be220b0aff | so_174706_short_be220b0aff | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_174905_short_18f47304c3 | so_174905_short_18f47304c3 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_429985_pg_10138 | so_429985_pg_10138 | pg_check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_430125_ff_70429 | so_430125_ff_70429 | sta | 0.3 | last meaningful line 0.0 h ago (2233/2233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_430125_tt_70429 | so_430125_tt_70429 | sta | 0.3 | last meaningful line 0.0 h ago (2255/2255 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 21.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-sigcol-pv74ebbc00-3644247 | s2eco-sigcol-pv74ebbc00 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_569030_short_6238d9779d | so_569030_short_6238d9779d | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2453188-1508 | 2453188 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-817592-21171 | 817592 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_4077903_pg_64448 | so_4077903_pg_64448 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_414949_ff_70945 | so_414949_ff_70945 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_414949_tt_70945 | so_414949_tt_70945 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | otc-2689442-27717 | 2689442 | s2close.queue | 8.4 | last meaningful line 8.3 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | dpkit-kit-2851217 | kit | 5_2_route | 13.2 | drt_violations best 235 last 235 rows 4 | before-window best 61153, window best 235 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 18.2 | drt_violations best 115778 last 115778 rows 1 | before-window best 115778, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 18.5 | drt_violations best 115365 last 115365 rows 1 | before-window best 115365, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 18.2 | drt_violations best 112371 last 112371 rows 1 | before-window best 112371, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 18.7 | drt_violations best 120741 last 120741 rows 1 | before-window best 120741, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 48.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 68.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 36.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 29.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 34.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 32.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 37.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 29.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 49.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 30.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 50.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | acl-3208533 | acl | s2close.queue | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ap-render-dpkit-kv3_pv_v1n-1236197-3861182 | ap-render-dpkit-kv3_pv_v1n-1236197 | 4_1_cts | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ap-render-dpkit-kv3_pv_v4-1422608-3068079 | ap-render-dpkit-kv3_pv_v4-1422608 | 3_5_place_dp | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-cbf_q00_s2-2301298 | cbf_q00_s2 | 3_3_place_gp | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv-1422166 | kv3_pv | 3_5_place_dp | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 5_1_grt | 15.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1e-1069636 | kv3_pv_v1e | 5_1_grt | 15.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 15.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-1423799 | kv3_pv_v2 | 3_5_place_dp | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2ne-2894256 | kv3_pv_v2ne | 5_1_grt | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v4n-1182338 | kv3_pv_v4n | 5_1_grt | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_1_grt | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v5ne-1191431 | kv3_pv_v5ne | 4_1_cts | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_1_grt | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v6ne-1231755 | kv3_pv_v6ne | 4_1_cts | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_1_grt | 2.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_1_grt | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_1_grt | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ecstatic_hofstadter | ecstatic_hofstadter | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1717389-30479 | 1717389 | validate | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1730120-28796 | 1730120 | openroad | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1732988-31921 | 1732988 | openroad | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1774120-31183 | 1774120 | 5_1_grt | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1844792-23181 | 1844792 | 5_1_grt | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1854480-4773 | 1854480 | run | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2471289-27039 | 2471289 | run | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2482716-18522 | 2482716 | run | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2489026-25146 | 2489026 | winroute | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2516087-7230 | 2516087 | winroute | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2642231-4710 | 2642231 | apply | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2643659-3666 | 2643659 | winroute | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2675373-7271 | 2675373 | winroute | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2684313-12580 | 2684313 | 3_3_place_gp | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2790806-2233 | 2790806 | 3_3_place_gp | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2960797-15513 | 2960797 | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-76968-24501 | 76968 | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-76969-9143 | 76969 | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | ppr-dpkit-kv3_pv_v4e-669783-2701922 | ppr-dpkit-kv3_pv_v4e-669783 | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 24.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 70.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 28.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 24.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v4ne-3402325 | kv3_pv_v4ne | postplace_setup | 16.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5e-3575454 | kv3_pv_v5e | postplace_setup | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5n-3626616 | kv3_pv_v5n | postplace_setup | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v5ne-3681532 | kv3_pv_v5ne | postplace_setup | 16.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 70.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ppr-dpkit-kv3_pv_v4n-3472468-1682668 | ppr-dpkit-kv3_pv_v4n-3472468 | postplace_setup | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 51.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 54.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-2116748 | s2eco-dp_ot_s81sl_leaf__t39 | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2928923 | s2eco-dp_ot_s81sl_leaf__t51 | - | 9.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 44.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 47.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 69.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3348091 | s2eco-dp_slw_su_c | - | 8.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 19.5 | drt_violations best 3 last 3 rows 48 | before-window best 89889, window best 3 | END-EARLY: flat low plateau at 3 violations: route ends after the running iteration, ECO ne |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 22.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 19.5 |  | PAUSED: Docker reports the container paused |  |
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
