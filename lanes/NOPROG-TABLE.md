# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 132, 'NO-DATA': 26, 'KEEP': 11, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 43.2 | last meaningful line 23.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.8 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 21.4 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:9346 -> 10:3649 | GRT-LABEL: DESIGN-FAIL: overflow 3649 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 7.1 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (1598/1598 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 0.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 1.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1367755-16250 | 1367755 | deck_wbq | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1525703-12617 | 1525703 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1879293-18302 | 1879293 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1901856-10001 | 1901856 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1952736-10812 | 1952736 | route | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1975468-8260 | 1975468 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-363345-9214 | 363345 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_3_place_gp | 1.6 | overflow best 0.5762 last 0.7198 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 1.6 | last meaningful line 0.2 h ago (421/422 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.1 | last meaningful line 1.2 h ago (1729/2748 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 150.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 5.1 | last meaningful line 3.0 h ago (646/646 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 0.8 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 0.6 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-593612-6689 | 593612 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-692611-13818 | 692611 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-814321-19296 | 814321 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (19/19 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | so_201869_ff_11494 | so_201869_ff_11494 | sta | 0.4 | last meaningful line 0.1 h ago (59895/59895 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_201869_tt_11494 | so_201869_tt_11494 | sta | 0.4 | last meaningful line 0.1 h ago (60355/60355 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_276818_ff_20974 | so_276818_ff_20974 | sta | 0.3 | last meaningful line 0.0 h ago (64989/64989 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_276818_tt_20974 | so_276818_tt_20974 | sta | 0.3 | last meaningful line 0.0 h ago (65054/65054 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_297087_pg_50831 | so_297087_pg_50831 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_349460_ff_78903 | so_349460_ff_78903 | sta | 0.3 | last meaningful line 0.1 h ago (55143/55143 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_349460_tt_78903 | so_349460_tt_78903 | sta | 0.3 | last meaningful line 0.1 h ago (55555/55555 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_4080522_ff_80469 | so_4080522_ff_80469 | sta | 0.6 | last meaningful line -0.0 h ago (93733/93733 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_4080522_tt_80469 | so_4080522_tt_80469 | sta | 0.6 | last meaningful line -0.0 h ago (52119/52119 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_536308_ff_20956 | so_536308_ff_20956 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_536308_tt_20956 | so_536308_tt_20956 | sta | 0.2 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_64104_ff_30995 | so_64104_ff_30995 | sta | 0.5 | last meaningful line 0.1 h ago (61111/61111 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_64104_tt_30995 | so_64104_tt_30995 | sta | 0.5 | last meaningful line 0.1 h ago (61288/61288 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_693302_ff_34912 | so_693302_ff_34912 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_693302_tt_34912 | so_693302_tt_34912 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_84895_short_64ca9989ec | so_84895_short_64ca9989ec | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.3 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.8 | last meaningful line 0.3 h ago (148/148 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-1929080 | ot_s81sl_kv_leaf__t2 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.3 | overflow best 0.6158 last 0.6278 rows 19 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | kqc-qfd_tile_nk_a0c_a0nksf-988967-lec | qfd_tile_nk_a0c_a0nksf | lec | 1.0 | LEC last write 0.2 h ago | YOUNG: evidence 1.0 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 150.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2118496-1-check_digest | ot-rb-2118496-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1225509-25353 | 1225509 | short | 1.0 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 0.7 | LEC last write 0.2 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 0.5 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1856577-31889 | 1856577 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-2050345-32094 | 2050345 | tiled | 0.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-2200876-7472 | 2200876 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | landing | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2250132-7906 | 2250132 | short | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2258377-22726 | 2258377 | wdef | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2290585-23513 | 2290585 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-2301098-24188 | 2301098 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2315595-30963 | 2315595 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 3.0 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 1.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | so_1388275_short_a7a7a8716e | so_1388275_short_a7a7a8716e | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1597975_ff_10474 | so_1597975_ff_10474 | sta | 0.6 | last meaningful line 0.0 h ago (81838/81838 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1597975_tt_10474 | so_1597975_tt_10474 | sta | 0.6 | last meaningful line 0.0 h ago (82170/82170 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1683651_ff_14375 | so_1683651_ff_14375 | sta | 0.5 | last meaningful line 0.0 h ago (3014/3014 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_1683651_tt_14375 | so_1683651_tt_14375 | sta | 0.6 | last meaningful line 0.0 h ago (72609/72609 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1690492_pg_82502 | so_1690492_pg_82502 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 0.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 0.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.8 | last meaningful line 1.3 h ago (426/1445 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.5 | last meaningful line 1.3 h ago (428/1443 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.6 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 0.4 | last meaningful line 0.3 h ago (38/38 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-1272985-0-check | ot-rb-1272985-0-check | check | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-553642-1-check | ot-rb-553642-1-check | check | 0.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1004189-18363 | 1004189 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1077003-20349 | 1077003 | drc | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | otc-1079392-6215 | 1079392 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1135693-13412 | 1135693 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1161227-31204 | 1161227 | c2 | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1221939-19341 | 1221939 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 2.1 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | short | 0.8 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 1.6 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 0.9 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 0.3 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-929522-18973 | 929522 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_1021148_short_31ec7f5a63 | so_1021148_short_31ec7f5a63 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-96308 | kv3_pv | 3_3_place_gp | 0.4 | overflow best 0.6631 last 0.6631 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 3_3_place_gp | 1.7 | overflow best 0.2715 last 0.2715 rows 105 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 3_3_place_gp | 1.7 | overflow best 0.1926 last 0.1974 rows 119 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 3_3_place_gp | 1.7 | overflow best 0.4863 last 0.4863 rows 84 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 3_3_place_gp | 1.7 | overflow best 0.4194 last 0.4194 rows 90 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.4402 last 0.4402 rows 35 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 6.6 | repair_Remaining best 597254 last 597254 rows 1225 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (1475/1475 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 0.8 | LEC last write 0.0 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | lec | 1.0 | LEC last write 0.0 h ago | YOUNG: evidence 1.0 h < 6 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 0.3 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-457112-0-check | ot-rb-457112-0-check | check | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-227308-5747 | 227308 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 1.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-337390-17727 | 337390 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-350124-20776 | 350124 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3567950-1238 | 3567950 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-385142-12431 | 385142 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3923989-15242 | 3923989 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-440874-14027 | 440874 | dk | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-474051-5384 | 474051 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-564009-17906 | 564009 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_10865_ff_12584 | so_10865_ff_12584 | sta | 0.4 | last meaningful line 0.1 h ago (66264/66264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_10865_tt_12584 | so_10865_tt_12584 | sta | 0.4 | last meaningful line 0.0 h ago (67158/67158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_210774_ff_74196 | so_210774_ff_74196 | sta | 0.3 | last meaningful line 0.0 h ago (1280/1280 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_210774_tt_74196 | so_210774_tt_74196 | sta | 0.3 | last meaningful line 0.0 h ago (1597/1597 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_294632_ff_27064 | so_294632_ff_27064 | sta | 0.2 | last meaningful line 0.0 h ago (1127/1127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_294632_tt_27064 | so_294632_tt_27064 | sta | 0.2 | last meaningful line 0.0 h ago (2150/2150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_297243_ff_46258 | so_297243_ff_46258 | sta | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_297243_tt_46258 | so_297243_tt_46258 | sta | 0.2 | last meaningful line 0.1 h ago (639/639 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_360414_tt_12740 | so_360414_tt_12740 | sta | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_4094694_pg_14871 | so_4094694_pg_14871 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_512912_pg_72087 | so_512912_pg_72087 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 3.2 | last meaningful line 3.1 h ago (4/4 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 3_3_place_gp | 1.6 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 1.7 | overflow best 0.3097 last 0.4974 rows 52 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (421/422 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 6.2 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 3.1 | last meaningful line 1.5 h ago (1605/1605 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 52.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-292836-14583 | 292836 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-296679-16320 | 296679 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-382929-9198 | 382929 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-406170-31153 | 406170 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3904343_pg_75393 | so_3904343_pg_75393 | pg_check | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_4068810_short_3de436490e | so_4068810_short_3de436490e | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_74291_pg_28795 | so_74291_pg_28795 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2663231-3093 | 2663231 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2663484-9806 | 2663484 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2082311_short_096b41004c | so_2082311_short_096b41004c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.3 | overflow best 0.1858 last 0.1982 rows 271 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 4.8 | last meaningful line 0.7 h ago (1470/1471 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 4.4 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 150.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3732578-1-check | ot-rb-3732578-1-check | check | 0.2 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-3928963-1-check_digest | ot-rb-3928963-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2610590-8736 | 2610590 | run | 1.8 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | run | 0.8 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | run | 0.4 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-49787-20048 | 49787 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-85756-18497 | 85756 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvee6f8140-925601-fit0 | s81col-c3-pvee6f8140-925601-fit0 | core0 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | timeall_col3_paths_pv6c1e320a_455575 | timeall_col3_paths_pv6c1e320a_455575 | paths | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | timeall_col3_paths_pvcc166a6d_454820 | timeall_col3_paths_pvcc166a6d_454820 | paths | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | timeall_col3_paths_pveda1ecc9_454157 | timeall_col3_paths_pveda1ecc9_454157 | paths | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_4037049_pg_83425 | so_4037049_pg_83425 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 5.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 29.6 | last meaningful line 9.8 h ago (58026/58026 lines) | PROGRESS: computing (2.47 cores), quiet 9.76 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 7.4 | last meaningful line 1.2 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 7.7 | last meaningful line 7.6 h ago (2/2 lines) | PROGRESS: computing (0.99 cores), quiet 7.6 h < 12 h: silence is not a stall while the CPU |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 7.7 | last meaningful line 7.6 h ago (2/2 lines) | PROGRESS: computing (0.98 cores), quiet 7.6 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 4.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_1_grt | 0.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 9.1 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 93437 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 19.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 26.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 18.1 | last meaningful line 11.5 h ago (66695/66695 lines) | PROGRESS: computing (2.36 cores), quiet 11.51 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 7.3 | last meaningful line 0.1 h ago (55144/55145 lines) | PROGRESS: log still growing |  |
