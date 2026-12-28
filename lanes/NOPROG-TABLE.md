# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 120, 'NO-DATA': 34, 'KEEP': 20, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 43.4 | last meaningful line 23.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 29.1 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 21.7 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:9346 -> 10:3649 | GRT-LABEL: DESIGN-FAIL: overflow 3649 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 7.4 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (1598/1598 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | ot-canary-2310189 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 0.8 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 1.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1525703-12617 | 1525703 | deck | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | job2 | 0.4 |  | NO-DATA: empty log |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2098631-1950 | 2098631 | job2 | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-2178589-711 | 2178589 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2215881-30342 | 2215881 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2300880-14704 | 2300880 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2309271-20757 | 2309271 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-363345-9214 | 363345 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | busy_agnesi | busy_agnesi | w | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (367/377 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_3_place_gp | 1.8 | overflow best 0.0851 last 0.0958 rows 119 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (425/426 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.3 | last meaningful line 1.5 h ago (1729/2750 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 150.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 5.4 | last meaningful line 3.3 h ago (646/646 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 1.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 0.9 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-593612-6689 | 593612 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-692611-13818 | 692611 | short | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (19/19 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | so_251630_short_caac73d4b9 | so_251630_short_caac73d4b9 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_297087_short_eba5dfd8d8 | so_297087_short_eba5dfd8d8 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_313576_short_85075eb0b8 | so_313576_short_85075eb0b8 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4080522_ff_80469 | so_4080522_ff_80469 | sta | 0.8 | last meaningful line 0.2 h ago (102250/102250 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_4080522_tt_80469 | so_4080522_tt_80469 | sta | 0.8 | last meaningful line 0.2 h ago (102727/102727 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_536308_ff_20956 | so_536308_ff_20956 | sta | 0.3 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_536308_tt_20956 | so_536308_tt_20956 | sta | 0.4 | last meaningful line 0.0 h ago (6097/6097 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_693302_ff_34912 | so_693302_ff_34912 | sta | 0.3 | last meaningful line 0.0 h ago (30663/30663 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_693302_tt_34912 | so_693302_tt_34912 | sta | 0.3 | last meaningful line 0.0 h ago (30664/30664 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.5 h ago (112/112 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 3.1 | last meaningful line 0.6 h ago (148/148 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-1929080 | ot_s81sl_kv_leaf__t2 | 2_1_floorplan | 0.6 | repair_Viol best 5114 last 5114 rows 68 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.6 | overflow best 0.283 last 0.283 rows 35 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | kqc-qfd_tile_nk_a0c_a0nksf-988967-lec | qfd_tile_nk_a0c_a0nksf | lec | 1.2 | LEC last write 0.2 h ago | YOUNG: evidence 1.2 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 150.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2484744-0-check | ot-rb-2484744-0-check | check | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-2523324-0-check | ot-rb-2523324-0-check | check | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1225509-25353 | 1225509 | short | 1.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 1.0 | LEC last write 0.2 h ago | YOUNG: evidence 1.0 h < 6 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | parent_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-2333879-21197 | 2333879 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2392531-32755 | 2392531 | deep | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2458713-15699 | 2458713 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2482056-4848 | 2482056 | parent | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2491220-1511 | 2491220 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2513118-14135 | 2513118 | x | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2579428-26676 | 2579428 | ant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-2582447-2896 | 2582447 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2582546-25758 | 2582546 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2586267-22569 | 2586267 | new.FF | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2586268-7828 | 2586268 | dt3_22342baf8789 | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2586270-19281 | 2586270 | dt3_22342baf8789 | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2586272-23551 | 2586272 | new.FF | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 3.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 1.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | so_1388275_short_a7a7a8716e | so_1388275_short_a7a7a8716e | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1597975_short_b3c8238d20 | so_1597975_short_b3c8238d20 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1683651_short_2a88e45d32 | so_1683651_short_2a88e45d32 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1690492_short_0c1a5dd5ad | so_1690492_short_0c1a5dd5ad | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 0.3 | last meaningful line 0.2 h ago (2628/2628 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 0.3 | last meaningful line 0.1 h ago (2667/2667 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2400963_ff_5623 | so_2400963_ff_5623 | sta | 0.2 | last meaningful line 0.0 h ago (2562/2562 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2400963_tt_5623 | so_2400963_tt_5623 | sta | 0.2 | last meaningful line 0.0 h ago (2560/2560 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 4.0 | last meaningful line 1.5 h ago (426/1447 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.8 | last meaningful line 1.5 h ago (428/1447 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.8 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 0.6 | last meaningful line 0.5 h ago (38/38 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-1272985-1-check_digest | ot-rb-1272985-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1465022-0-check | ot-rb-1465022-0-check | check | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-553642-1-check | ot-rb-553642-1-check | check | 0.3 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1079392-6215 | 1079392 | deck | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1135693-13412 | 1135693 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-1221939-19341 | 1221939 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1551806-27873 | 1551806 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1588730-9345 | 1588730 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1588779-14483 | 1588779 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 2.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-1621687-19238 | 1621687 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-1634953-10482 | 1634953 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-221745-13258 | 221745 | short | 1.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 1.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 1.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-96308 | kv3_pv | 3_3_place_gp | 0.6 | overflow best 0.2068 last 0.2068 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 3_4_place_resized | 1.9 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 3_3_place_gp | 1.9 | overflow best 0.1953 last 0.1993 rows 124 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 3_4_place_resized | 1.9 | repair_Remaining best 47422 last 47422 rows 307 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.2744 last 0.2744 rows 42 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 6.9 | repair_Remaining best 330254 last 330254 rows 1492 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.2 | last meaningful line 0.3 h ago (1475/1475 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 1.0 | LEC last write 0.0 h ago | YOUNG: evidence 1.0 h < 6 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 0.5 | last meaningful line 0.1 h ago (322/322 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ot-rb-457112-1-check | ot-rb-457112-1-check | check | 0.2 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-643883-0-check | ot-rb-643883-0-check | check | 0.2 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1010601-11989 | 1010601 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1016429-4680 | 1016429 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1022392-25646 | 1022392 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1027383-25512 | 1027383 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 1.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3567950-1238 | 3567950 | deck | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 0.8 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 0.7 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-440874-14027 | 440874 | dk | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-799636-13393 | 799636 | deck | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-894687-6379 | 894687 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-947766-28135 | 947766 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-992630-30238 | 992630 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_10865_short_4c7eb3da32 | so_10865_short_4c7eb3da32 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_210774_short_4d1c9d6fb9 | so_210774_short_4d1c9d6fb9 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_294632_short_ae64fd1f67 | so_294632_short_ae64fd1f67 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_297243_ff_46258 | so_297243_ff_46258 | sta | 0.4 | last meaningful line 0.1 h ago (2604/2604 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_297243_tt_46258 | so_297243_tt_46258 | sta | 0.5 | last meaningful line 0.1 h ago (2993/2993 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_4094694_short_8ac5a3cc72 | so_4094694_short_8ac5a3cc72 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_512912_short_8a54ca49a9 | so_512912_short_8a54ca49a9 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 3.5 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_1_place_gp_skip_io | 1.9 | overflow best 0.5505 last 0.5505 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (425/426 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 6.4 | last meaningful line 0.2 h ago (1133/1133 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (741/741 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 3.3 | last meaningful line 1.8 h ago (1605/1605 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 52.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-414162-19964 | 414162 | check | 0.3 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-576728-6363 | 576728 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-577522-11779 | 577522 | ot_s81sl_egn.chain | 0.1 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-613162-8695 | 613162 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-636307-27958 | 636307 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-671381-24635 | 671381 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 0.3 | last meaningful line 0.0 h ago (1338/1338 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2819713_ff_48920 | so_2819713_ff_48920 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2819713_tt_48920 | so_2819713_tt_48920 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_4_place_resized | 3.5 | repair_Remaining best 198847 last 198847 rows 483 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 5.0 | last meaningful line 1.0 h ago (1470/1471 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 4.7 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 150.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3732578-2-check | ot-rb-3732578-2-check | check | 0.2 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-241344-25654 | 241344 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2610590-8736 | 2610590 | short | 2.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 1.0 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-365800-7769 | 365800 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-368410-23674 | 368410 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3988764-784 | 3988764 | short | 0.6 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_360414_short_ea7a4d551d | so_360414_short_ea7a4d551d | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_796580_ff_70665 | so_796580_ff_70665 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_796580_tt_70665 | so_796580_tt_70665 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_808773_ff_83164 | so_808773_ff_83164 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_808773_tt_83164 | so_808773_tt_83164 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_839890_ff_94591 | so_839890_ff_94591 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_839890_tt_94591 | so_839890_tt_94591 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_882319_ff_41592 | so_882319_ff_41592 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_882319_tt_41592 | so_882319_tt_41592 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-scan2 | s81col-c3-pv8995e794-1885270-scan2 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_140089_short_da759d5ef3 | so_140089_short_da759d5ef3 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_305381_tt_93443 | so_305381_tt_93443 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_310019_ff_88406 | so_310019_ff_88406 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_310019_tt_88406 | so_310019_tt_88406 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_4037049_short_100f1462a7 | so_4037049_short_100f1462a7 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 29.8 | last meaningful line 10.0 h ago (58026/58026 lines) | PROGRESS: computing (1.19 cores), quiet 10.01 h < 12 h: silence is not a stall while the C |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 3_5_place_dp | 1.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 7.6 | last meaningful line 0.1 h ago (58/58 lines) | PROGRESS: log still growing |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (2/2 lines) | PROGRESS: computing (0.98 cores), quiet 7.85 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 7.85 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 4.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 9.4 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 85975 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 19.7 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 26.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 18.3 | last meaningful line 11.8 h ago (66695/66695 lines) | PROGRESS: computing (2.37 cores), quiet 11.76 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (55204/55204 lines) | PROGRESS: log still growing |  |
