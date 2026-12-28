# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 138, 'NO-DATA': 23, 'KEEP': 12, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 42.9 | last meaningful line 23.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.6 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 21.2 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:9346 -> 10:3649 | GRT-LABEL: DESIGN-FAIL: overflow 3649 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 6.9 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (1598/1598 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | run | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | run | 0.9 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1367755-16250 | 1367755 | job | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1464943-28680 | 1464943 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1497436-27335 | 1497436 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1525703-12617 | 1525703 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1543585-493 | 1543585 | route | 0.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1582595-21958 | 1582595 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-363345-9214 | 363345 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_1_place_gp_skip_io | 1.3 | overflow best 0.0989 last 0.0989 rows 47 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 1.4 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.8 | last meaningful line 1.0 h ago (1729/2746 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 150.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 4.9 | last meaningful line 2.8 h ago (646/646 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 3.8 | last meaningful line 1.8 h ago (646/646 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 0.6 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-411789-19420 | 411789 | core | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-416206-11178 | 416206 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (19/19 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | so_201869_ff_11494 | so_201869_ff_11494 | sta | 0.1 | last meaningful line 0.0 h ago (980/980 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_201869_tt_11494 | so_201869_tt_11494 | sta | 0.1 | last meaningful line 0.0 h ago (991/991 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_251630_ff_67341 | so_251630_ff_67341 | sta | 0.1 | last meaningful line 0.0 h ago (547/547 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_251630_tt_67341 | so_251630_tt_67341 | sta | 0.1 | last meaningful line 0.0 h ago (547/547 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_276818_ff_20974 | so_276818_ff_20974 | sta | 0.1 | last meaningful line 0.0 h ago (687/687 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_276818_tt_20974 | so_276818_tt_20974 | sta | 0.1 | last meaningful line 0.0 h ago (687/687 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_297087_ff_50831 | so_297087_ff_50831 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_297087_tt_50831 | so_297087_tt_50831 | sta | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_313576_ff_94222 | so_313576_ff_94222 | sta | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_313576_tt_94222 | so_313576_tt_94222 | sta | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_349460_ff_78903 | so_349460_ff_78903 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_349460_tt_78903 | so_349460_tt_78903 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4080522_ff_80469 | so_4080522_ff_80469 | sta | 0.3 | last meaningful line 0.1 h ago (1734/1734 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_4080522_tt_80469 | so_4080522_tt_80469 | sta | 0.3 | last meaningful line 0.1 h ago (2211/2211 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_64104_ff_30995 | so_64104_ff_30995 | sta | 0.2 | last meaningful line 0.0 h ago (1102/1102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_64104_tt_30995 | so_64104_tt_30995 | sta | 0.2 | last meaningful line 0.0 h ago (1279/1279 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-1929080 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (521/521 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.1 | overflow best 0.637 last 0.637 rows 2 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | kqc-qfd_tile_nk_a0c_a0nksf-988967-lec | qfd_tile_nk_a0c_a0nksf | lec | 0.7 | LEC last write 0.0 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 149.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2027551-0-check | ot-rb-2027551-0-check | check | 0.0 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1225509-25353 | 1225509 | short | 0.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 0.5 | LEC last write 0.0 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc14 | otc-1636783-6909 | 1636783 | deck | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1736525-9390 | 1736525 | tiled | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1856577-31889 | 1856577 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1861841-6357 | 1861841 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2014166-26239 | 2014166 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2048163-3013 | 2048163 | short | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2048978-14420 | 2048978 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2050345-32094 | 2050345 | deep | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 2.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 2.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1388275_ff_77368 | so_1388275_ff_77368 | sta | 0.6 | last meaningful line -0.0 h ago (44928/44928 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1388275_tt_77368 | so_1388275_tt_77368 | sta | 0.6 | last meaningful line 0.0 h ago (87700/87700 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1597975_ff_10474 | so_1597975_ff_10474 | sta | 0.4 | last meaningful line 0.1 h ago (2102/2102 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_1597975_tt_10474 | so_1597975_tt_10474 | sta | 0.4 | last meaningful line 0.1 h ago (2434/2434 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_1683651_ff_14375 | so_1683651_ff_14375 | sta | 0.2 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1683651_tt_14375 | so_1683651_tt_14375 | sta | 0.3 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1690492_ff_82502 | so_1690492_ff_82502 | sta | 0.2 | last meaningful line 0.0 h ago (4456/4456 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1690492_tt_82502 | so_1690492_tt_82502 | sta | 0.3 | last meaningful line 0.1 h ago (5120/5120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (426/1441 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.3 | last meaningful line 1.0 h ago (428/1441 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.3 | last meaningful line 0.3 h ago (125/125 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 0.1 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-553642-0-check | ot-rb-553642-0-check | check | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | receipt_v6 | 1.9 |  | NO-DATA: empty log |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 1.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | short | 1.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | short | 0.5 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 1.4 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-386270-21307 | 386270 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 0.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-596263-29163 | 596263 | c1 | 0.3 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-605288-19808 | 605288 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-843350-16131 | 843350 | plan6 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-873583-22271 | 873583 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-929522-18973 | 929522 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-947885-30572 | 947885 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-960023-13836 | 960023 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3480882_short_f19dbf0c2d | so_3480882_short_f19dbf0c2d | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3559271_short_5ea954cdeb | so_3559271_short_5ea954cdeb | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_424267_pg_15442 | so_424267_pg_15442 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-96308 | kv3_pv | 3_1_place_gp_skip_io | 0.1 | overflow best 0.6099 last 0.6099 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 3_3_place_gp | 1.4 | overflow best 0.876 last 0.8768 rows 51 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 3_3_place_gp | 1.4 | overflow best 0.5796 last 0.5796 rows 78 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 3_3_place_gp | 1.4 | overflow best 0.8118 last 0.8118 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 3_3_place_gp | 1.4 | overflow best 0.8274 last 0.8486 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.5116 last 0.5116 rows 29 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 6.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (1458/1458 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 0.5 | LEC last write 0.1 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | lec | 0.7 | LEC last write 0.0 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc8 | ot-rb-118086-0-check | ot-rb-118086-0-check | check | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-4043267-1-check | ot-rb-4043267-1-check | check | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-138039-21767 | 138039 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-147366-29982 | 147366 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-15599-4001 | 15599 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-220691-2192 | 220691 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-227308-5747 | 227308 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-230114-24408 | 230114 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 0.9 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 3.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-3567950-1238 | 3567950 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3923989-15242 | 3923989 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4162947-20235 | 4162947 | deck | 0.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_10865_ff_12584 | so_10865_ff_12584 | sta | 0.2 | last meaningful line 0.1 h ago (568/568 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_10865_tt_12584 | so_10865_tt_12584 | sta | 0.2 | last meaningful line 0.1 h ago (598/598 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_210774_ff_74196 | so_210774_ff_74196 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_210774_tt_74196 | so_210774_tt_74196 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4094694_ff_14871 | so_4094694_ff_14871 | sta | 0.2 | last meaningful line 0.0 h ago (1469/1469 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_4094694_tt_14871 | so_4094694_tt_14871 | sta | 0.2 | last meaningful line 0.0 h ago (1543/1543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 3.0 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 3_1_place_gp_skip_io | 1.3 | overflow best 0.4703 last 0.4703 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 1.4 | overflow best 0.3097 last 0.3097 rows 32 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (417/418 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 5.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 2.8 | last meaningful line 1.3 h ago (1605/1605 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 52.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2826268-0-check | ot-rb-2826268-0-check | check | 1.0 | last meaningful line 0.1 h ago (9172/9172 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-111202-10335 | 111202 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-115437-28330 | 115437 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-4081997-15732 | 4081997 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2493991_short_374ebeb773 | so_2493991_short_374ebeb773 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3424260_short_101debc7fb | so_3424260_short_101debc7fb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3904343_ff_75393 | so_3904343_ff_75393 | sta | 0.2 | last meaningful line 0.1 h ago (491/491 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3904343_tt_75393 | so_3904343_tt_75393 | sta | 0.3 | last meaningful line 0.0 h ago (2320/2320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_4068810_ff_24217 | so_4068810_ff_24217 | sta | 0.1 | last meaningful line 0.0 h ago (1308/1308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_4068810_tt_24217 | so_4068810_tt_24217 | sta | 0.1 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_74291_ff_28795 | so_74291_ff_28795 | sta | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_74291_tt_28795 | so_74291_tt_28795 | sta | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-128542-2-check_digest | ot-rb-128542-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2314388-31843 | 2314388 | check | 0.0 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2082311_pg_35882 | so_2082311_pg_35882 | pg_check | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.0 | overflow best 0.2506 last 0.8112 rows 216 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | postcts_gate_FF | 6.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | postcts_gate_TT | 6.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 4.5 | last meaningful line 1.0 h ago (1468/1469 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 4.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 150.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3732578-0-check | ot-rb-3732578-0-check | check | 0.4 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-3928963-0-check | ot-rb-3928963-0-check | check | 0.2 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2610590-8736 | 2610590 | short | 1.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 0.5 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-4025363-12287 | 4025363 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvee6f8140-925601-scan0 | s81col-c3-pvee6f8140-925601-scan0 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3638648_short_980df6e7f6 | so_3638648_short_980df6e7f6 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3862342_short_f9a844c6fa | so_3862342_short_f9a844c6fa | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3763054_short_c292fe566a | so_3763054_short_c292fe566a | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_4037049_ff_83425 | so_4037049_ff_83425 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_4037049_tt_83425 | so_4037049_tt_83425 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 5.0 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 29.3 | last meaningful line 9.5 h ago (58026/58026 lines) | PROGRESS: computing (2.28 cores), quiet 9.51 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 7.1 | last meaningful line 0.9 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 7.4 | last meaningful line 7.3 h ago (2/2 lines) | PROGRESS: computing (0.99 cores), quiet 7.35 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 7.4 | last meaningful line 7.3 h ago (2/2 lines) | PROGRESS: computing (0.99 cores), quiet 7.35 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 4.0 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 8.9 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 93437 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 19.2 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 26.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 17.8 | last meaningful line 11.3 h ago (66695/66695 lines) | PROGRESS: computing (2.36 cores), quiet 11.26 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 7.1 | last meaningful line 0.1 h ago (55092/55093 lines) | PROGRESS: log still growing |  |
