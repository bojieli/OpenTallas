# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 02:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 102, 'NO-DATA': 42, 'KEEP': 6, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.3 | overflow best 0.2938 last 0.3349 rows 1313 | before-window best 0.2938, window best 0.3065 | NO-PROGRESS: overflow best 0.3065 vs 0.2938 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (M11-SVC-HI decides; nev |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1367185 | dsdv_slice_c1x_C__t10 | 1_2_yosys | 1.6 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1578078 | dsdv_slice_c3x_C__t1 | 2_1_floorplan | 1.5 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | reg_fanout | 22.0 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_fe_v2-4188269 | sle_fe_v2 | tt_setup_repair | 2.3 | repair_Remaining best 175884 last 175884 rows 167 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3318036 | slw_su_c | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3725290 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.1 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-1008497 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.4555 last 0.4555 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-3350331 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (914/914 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2249587 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_glue-3453812 | s2eco-dp_glue | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-3015819 | s2eco-dp_kv3_pv_v4n | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 16.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 16.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3809575_ff_72112 | so_3809575_ff_72112 | sta | 0.3 | last meaningful line 0.2 h ago (858/858 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3809575_tt_72112 | so_3809575_tt_72112 | sta | 0.3 | last meaningful line 0.0 h ago (1381/1381 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3834001_pg_9811 | so_3834001_pg_9811 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_3904159_ff_24294 | so_3904159_ff_24294 | sta | 0.3 | last meaningful line 0.0 h ago (1149/1149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3904159_tt_24294 | so_3904159_tt_24294 | sta | 0.3 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_4083231_ff_66348 | so_4083231_ff_66348 | sta | 0.2 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_4083231_tt_66348 | so_4083231_tt_66348 | sta | 0.2 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-glue-1648516 | glue | pregrt_ff_hold | 2.4 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-glue-1790887 | glue | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-2647035 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 55.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-4109654-0-check | ot-rb-4109654-0-check | check | 0.9 | last meaningful line 0.1 h ago (15364/15364 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1595485-18624 | 1595485 | macros_only_3 | 2.4 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-345601-15218 | 345601 | lb_1995_1995 | 0.5 | last meaningful line 0.5 h ago (160/160 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-358431-4745 | 358431 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3932285-12340 | 3932285 | run | 1.0 | last meaningful line 0.2 h ago (1429/1429 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-441538-1901 | 441538 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-454898-19292 | 454898 | run | 0.5 | last meaningful line 0.0 h ago (1277/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-466756-28733 | 466756 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-637582-18657 | 637582 | drc_truth | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-924964-24688 | 924964 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_glue_eco2c-3251964 | s2eco-dp_glue_eco2c | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t27-3581372 | s2eco-dp_ot_s81sl_leaf__t27 | route | 0.9 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-hd_tile-979070 | s2eco-hd_tile | route | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-sle_fe_v1__cl8210183c_eco-2828341 | s2eco-sle_fe_v1 | route | 1.6 | last meaningful line 0.2 h ago (408/408 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | so_1023953_ff_68319 | so_1023953_ff_68319 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1023953_tt_68319 | so_1023953_tt_68319 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3244977_ff_80030 | so_3244977_ff_80030 | sta | 1.4 | last meaningful line 0.3 h ago (110812/110812 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_3384750_short_820f1f9b99 | so_3384750_short_820f1f9b99 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_744367_ff_22211 | so_744367_ff_22211 | sta | 0.2 | last meaningful line 0.1 h ago (512/512 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_744367_tt_22211 | so_744367_tt_22211 | sta | 0.2 | last meaningful line 0.1 h ago (538/538 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_754461_ff_24603 | so_754461_ff_24603 | sta | 0.2 | last meaningful line 0.1 h ago (1055/1055 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_754461_tt_24603 | so_754461_tt_24603 | sta | 0.2 | last meaningful line 0.1 h ago (1076/1076 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-573247 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 8.3 | last meaningful line 0.5 h ago (447/448 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1032768 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1181925 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 0.7 | repair_Viol best 2845 last 2845 rows 839 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | 3_3_place_gp | 0.9 | overflow best 0.4653 last 0.4653 rows 56 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-hd_lep0N-1694053 | hd_lep0N | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 7.3 | last meaningful line 3.8 h ago (75/75 lines) | YOUNG: evidence 7.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 7.3 | last meaningful line 4.3 h ago (87/87 lines) | YOUNG: evidence 7.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 10.6 | last meaningful line 0.2 h ago (147/147 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | hgiw_cl42fix_A | hgiw_cl42fix_A | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fix_B | hgiw_cl42fix_B | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 55.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1053246-30306 | 1053246 | route | 0.8 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-170565-25749 | 170565 | macros_only_0 | 1.8 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | so_1699864_pg_35954 | so_1699864_pg_35954 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-886568 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 5.3 | overflow best 0.1995 last 0.1998 rows 711 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-303505 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9178 last 0.9227 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 6_report | 25.2 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-4091308 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.296 last 0.296 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1611529 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-765397 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 0.9 | overflow best 0.487 last 0.487 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-807953 | svc_hi_dsdv_svc_rs__t6_rs | 3_4_place_resized | 0.8 | repair_Remaining best 271597 last 271597 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-2162050-808 | 2162050 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3024788-28984 | 3024788 | macros_only_0 | 1.8 | last meaningful line 0.0 h ago (572/572 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-504991-26825 | 504991 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_lep0N-1632779 | s2eco-dp_hd_lep0N | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 5.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928-ins | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-1566928-ins | s2close.queue | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-945471 | s2eco-slw_su_l0 | route | 0.7 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-670919 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (503/503 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (15435/15435 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-1457263 | slw_fe_v1 | 3_3_place_gp | 0.7 | overflow best 0.2008 last 0.2008 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3344822 | slw_hc2 | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (9094/9094 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-1607656 | slw_su_c | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 40.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1546008-0-check | ot-rb-1546008-0-check | check | 0.6 | last meaningful line 0.0 h ago (11802/11802 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1263984-24998 | 1263984 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-2518418-20603 | 2518418 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3598866-5576 | 3598866 | macros_only_1 | 1.8 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_glue-107718 | s2eco-dp_glue | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2060572 | s2eco-dp_kv3_hgi_v8 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-stm_v3_eco20-2681372 | s2eco-stm_v3_eco20 | route | 2.2 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-1894312 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 5.5 | last meaningful line 1.0 h ago (83/83 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-1999812 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.5 | last meaningful line 0.0 h ago (847/847 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3659072 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.8 | last meaningful line 0.3 h ago (99/99 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 6.8 | last meaningful line 5.3 h ago (723/1744 lines) | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc9 | otc-1977115-25003 | 1977115 | run | 1.5 | last meaningful line 0.1 h ago (603/603 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2680690-24723 | 2680690 | run | 4.7 | last meaningful line 0.2 h ago (1505/1505 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-3386471-1913 | 3386471 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3400289-15962 | 3400289 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3784698-2104 | 3784698 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-4019838-24103 | 4019838 | shorts | 3.6 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_phy_bridge__8_12-2926174 | s2eco-dp_phy_bridge__8_12 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | dhp_m8free | dhp_m8free | run2 | 1.3 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3015117 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 1.2 | last meaningful line -0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-3677604-0-check | ot-rb-3677604-0-check | check | 1.0 | last meaningful line 0.3 h ago (15229/15229 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-859065-0-check | ot-rb-859065-0-check | check | 0.5 | last meaningful line 0.0 h ago (382754/382754 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1038193-27896 | 1038193 | run | 1.7 |  | NO-DATA: empty log |  |
| intel2 | otc-1439967-2780 | 1439967 | run | 1.6 | last meaningful line 0.1 h ago (1429/1429 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-1788843-3515 | 1788843 | run | 0.1 |  | NO-DATA: empty log |  |
| intel2 | otc-2767563-8435 | 2767563 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2790072-20991 | 2790072 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2793497-5165 | 2793497 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2829112-14797 | 2829112 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2844587-10669 | 2844587 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3000445-3835 | 3000445 | run | 1.2 |  | NO-DATA: empty log |  |
| intel2 | otc-326684-5351 | 326684 | merged_3 | 7.6 | last meaningful line -0.0 h ago (1343/1343 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-406958-15280 | 406958 | merged_3 | 7.5 | last meaningful line 0.0 h ago (896/896 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-964521-11363 | 964521 | drc_truth | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 1.0 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_1801384_short_fc92725ab1 | so_1801384_short_fc92725ab1 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1854725_ff_73860 | so_1854725_ff_73860 | sta | 1.5 | last meaningful line -0.0 h ago (30523/30523 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_2061392_ff_56293 | so_2061392_ff_56293 | sta | 1.5 | last meaningful line 0.2 h ago (85360/85360 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_3360882_short_0f32d7f298 | so_3360882_short_0f32d7f298 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3428496_ff_79437 | so_3428496_ff_79437 | sta | 1.1 | last meaningful line 0.2 h ago (2347/2347 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_3428496_tt_79437 | so_3428496_tt_79437 | sta | 1.1 | last meaningful line 0.2 h ago (2394/2394 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_4011044_short_19bb0b151d | so_4011044_short_19bb0b151d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_2_route | 7.6 | drt_violations best 85252 last 85252 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (6792/6792 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-phy_bridge__8_12-1835055 | phy_bridge__8_12 | 5_2_route | 1.5 | last meaningful line 0.3 h ago (344/345 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-slw_su_c__cl19bb38ef-1284501 | slw_su_c | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (8679/8679 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 3.1 | last meaningful line 0.8 h ago (1540/1540 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 55.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1029622-19770 | 1029622 | deck_pin | 2.0 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-1283673-4288 | 1283673 | route | 1.8 | last meaningful line 0.4 h ago (560/560 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2595682-22769 | 2595682 | route | 3.8 | last meaningful line 0.1 h ago (556/556 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | otc-2708971-24575 | 2708971 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | otc-3779111-11920 | 3779111 | route | 3.0 | last meaningful line 0.1 h ago (404/404 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | otc-564552-17001 | 564552 | - | 2.3 |  | NO-DATA: no log found |  |
| intel3 | otc-565028-11604 | 565028 | - | 2.3 |  | NO-DATA: no log found |  |
| intel3 | otc-618962-13006 | 618962 | - | 2.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031 | s2eco-sle_su_c_ecoC | route | 3.0 | last meaningful line 0.4 h ago (540/540 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3614773 | s2eco-slw_su_l0 | route | 3.0 | last meaningful line 0.0 h ago (588/588 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | seamrev_b42c8c9d97 | seamrev_b42c8c9d97 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1956522_short_e27a4a4b96 | so_1956522_short_e27a4a4b96 | scan | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0bab1162-2257630 | s2eco-dp_col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb7e88dd2-2988474 | s2eco-dp_col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1003032-1627 | 1003032 | landing | 0.0 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-919110-28577 | 919110 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-926977-14372 | 926977 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-939114-19579 | 939114 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 22.0 | last meaningful line 15.3 h ago (1485/2504 lines) | PROGRESS: computing (1.09 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 11.9 | drt_violations best 57951 last 57951 rows 2 | before-window best 218585, window best 57951 | PROGRESS: drt_violations improved 73.5 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 26.5 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 7.0 | last meaningful line 0.0 h ago (394/394 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 16.3 | last meaningful line 9.8 h ago (59/59 lines) | PROGRESS: computing (1.02 cores), quiet 9.75 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 8.1 | last meaningful line 0.9 h ago (1757/1758 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 20.5 | last meaningful line 11.3 h ago (11/11 lines) | PROGRESS: computing (1 cores), quiet 11.33 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | 5_1_grt | 13.4 | last meaningful line 11.3 h ago (418/1437 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
