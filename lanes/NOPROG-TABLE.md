# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 00:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 126, 'NO-DATA': 22, 'KEEP': 43, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 42.4 | last meaningful line 23.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.1 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 20.7 | drt_violations best 4030 last 4030 rows 15 | before-window best 4402, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:9346 -> 10:3649 | GRT-LABEL: DESIGN-FAIL: overflow 3649 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_4_place_resized | 4.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 6.4 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1576/1576 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | ot-canary-800553 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3360679-2-check_digest | ot-rb-3360679-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-657136-0-check | ot-rb-657136-0-check | check | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 0.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 3.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-621200-904 | 621200 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-661402-8911 | 661402 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-756357-32083 | 756357 | deck | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.2 h ago (352/352 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | postcts_gate_TT | 0.9 | last meaningful line 0.0 h ago (718/718 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.3 | last meaningful line 0.5 h ago (1729/2738 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 149.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1093081-28078 | 1093081 | run | 1.6 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 4.4 | last meaningful line 2.3 h ago (646/646 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 3.3 | last meaningful line 1.3 h ago (646/646 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | run | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3762613-21451 | 3762613 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3778920-23237 | 3778920 | run | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3811304-12899 | 3811304 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (19/19 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3571544_ff_12905 | so_3571544_ff_12905 | sta | 0.2 | last meaningful line 0.0 h ago (908/908 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3571544_tt_12905 | so_3571544_tt_12905 | sta | 0.2 | last meaningful line 0.0 h ago (942/942 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3684822_ff_87280 | so_3684822_ff_87280 | sta | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3684822_tt_87280 | so_3684822_tt_87280 | sta | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.4 last 0.4 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | kqc-qfd_tile_nk_a0c_a0nksf-988967-lec | qfd_tile_nk_a0c_a0nksf | lec | 0.2 | LEC last write 0.0 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 149.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1462389-0-check | ot-rb-1462389-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-1476014-0-check | ot-rb-1476014-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-1484044-0-check | ot-rb-1484044-0-check | check | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1102387-31346 | 1102387 | tiled | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1220106-16848 | 1220106 | tiled | 0.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1225509-25353 | 1225509 | short | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1228673-29432 | 1228673 | tiled | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1267911-32213 | 1267911 | gds | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1320893-9271 | 1320893 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1359151-26515 | 1359151 | deep | 0.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1393819-15913 | 1393819 | deep | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1436488-20200 | 1436488 | short | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1467003-5091 | 1467003 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1473799-3189 | 1473799 | fin_qkd_hr_core_queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1483426-20557 | 1483426 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 2.3 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 2.1 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-34569-16141 | 34569 | short | 1.3 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-376353-31811 | 376353 | macros_only_35 | 1.0 | last meaningful line -0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-764410-22866 | 764410 | landing | 0.7 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 0.7 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_1388275_ff_77368 | so_1388275_ff_77368 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1388275_tt_77368 | so_1388275_tt_77368 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | confident_maxwell | confident_maxwell | tiles3 | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (426/1437 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (428/1437 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 6.8 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-105935-0-check | ot-rb-105935-0-check | check | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-137061-0-check | ot-rb-137061-0-check | check | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 1.6 | last meaningful line 0.2 h ago (328/328 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | ot-rb-33032-0-check | ot-rb-33032-0-check | check | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | run | 6.6 | last meaningful line 0.6 h ago (15/15 lines) | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | so_v6.run | 1.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | w | 1.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-168785-8174 | 168785 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-207896-32573 | 207896 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | w | 1.1 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-220162-28906 | 220162 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | w | 0.9 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | w | 3.2 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-3145852-607 | 3145852 | deck | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3331590-15448 | 3331590 | gds | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3541175-32341 | 3541175 | base | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | w | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-40708-20516 | 40708 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4126275-552 | 4126275 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_174907_ff_71762 | so_174907_ff_71762 | nominal | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_174907_tt_71762 | so_174907_tt_71762 | nominal | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2965775_ff_64573 | so_2965775_ff_64573 | sta | 0.4 | last meaningful line 0.1 h ago (1467/1467 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 5.4 | last meaningful line 0.1 h ago (141544/141544 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | so_3559271_ff_10021 | so_3559271_ff_10021 | sta | 0.3 | last meaningful line 0.0 h ago (1180/1180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3559271_tt_10021 | so_3559271_tt_10021 | sta | 0.3 | last meaningful line 0.0 h ago (1442/1442 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3785150_ff_32994 | so_3785150_ff_32994 | sta | 0.2 | last meaningful line 0.0 h ago (45427/45427 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3785150_tt_32994 | so_3785150_tt_32994 | sta | 0.1 | last meaningful line 0.0 h ago (788/788 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2680475 | kv3_pv | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.3 h ago (448/448 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9459 last 0.9459 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9374 last 0.9423 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.968 last 0.9692 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9673 last 0.9673 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 6.6 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6771 last 0.6771 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.9 | overflow best 0.1 last 0.1 rows 43 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (1454/1454 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 0.0 | LEC last write -0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | lec | 0.2 | LEC last write 0.0 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc8 | ot-rb-3388037-1-check_digest | ot-rb-3388037-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3546815-0-check | ot-rb-3546815-0-check | check | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2764082-15586 | 2764082 | dk | 0.5 |  | NO-DATA: empty log |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3282859-29708 | 3282859 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3299532-11191 | 3299532 | deck | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 3.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-3383830-23026 | 3383830 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 3.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-3567950-1238 | 3567950 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-3624024-27301 | 3624024 | apply | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3631005-7442 | 3631005 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3705732-13722 | 3705732 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_2468786_short_326e7a0b8a | so_2468786_short_326e7a0b8a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2549727_short_7033f322dc | so_2549727_short_7033f322dc | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 2.5 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 0.9 | last meaningful line 0.2 h ago (231/231 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | postcts_gate_FF | 5.9 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 5.4 | last meaningful line -0.0 h ago (149274/149274 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (1605/1605 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 51.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2826268-0-check | ot-rb-2826268-0-check | check | 0.5 | last meaningful line 0.1 h ago (9160/9160 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3521033-25262 | 3521033 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3522361-16962 | 3522361 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3564479-15906 | 3564479 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2335674_short_00dbe49ff4 | so_2335674_short_00dbe49ff4 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2493991_pg_15021 | so_2493991_pg_15021 | pg_check | 0.1 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2803832_short_e6e483c246 | so_2803832_short_e6e483c246 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2975077_short_aa38994b87 | so_2975077_short_aa38994b87 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3424260_ff_18582 | so_3424260_ff_18582 | sta | 0.1 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3424260_tt_18582 | so_3424260_tt_18582 | sta | 0.1 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-128542-0-check | ot-rb-128542-0-check | check | 0.8 | last meaningful line 0.1 h ago (88999/88999 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | ot-rb-1537227-1-check_digest | ot-rb-1537227-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-38627-2-check_digest | ot-rb-38627-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1169062_short_3849d566e4 | so_1169062_short_3849d566e4 | scan | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.5 | overflow best 0.5234 last 0.9892 rows 96 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (2317/2351 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (2371/2377 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 4.0 | last meaningful line 0.5 h ago (1468/1469 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.7 | overflow best 0.4035 last 0.4035 rows 28 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 149.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2610590-8736 | 2610590 | gds | 1.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3104749-6687 | 3104749 | deck | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3587788-7595 | 3587788 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3590243-1948 | 3590243 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | gds | 2.9 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3323967_short_f17e610461 | so_3323967_short_f17e610461 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3359931_short_54ca50a025 | so_3359931_short_54ca50a025 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3479081_pg_56300 | so_3479081_pg_56300 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3714650_ff_24630 | so_3714650_ff_24630 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3714650_tt_24630 | so_3714650_tt_24630 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3116580_short_cf7e74ebb6 | so_3116580_short_cf7e74ebb6 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3316267_short_c43c2b4bd1 | so_3316267_short_c43c2b4bd1 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2748648_short_8b57bd0e89 | so_2748648_short_8b57bd0e89 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2897264_short_cac259c2d1 | so_2897264_short_cac259c2d1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2940157_short_fe0ee74f2c | so_2940157_short_fe0ee74f2c | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2962206_short_81c3c653fc | so_2962206_short_81c3c653fc | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3075053_short_da2efebb33 | so_3075053_short_da2efebb33 | scan | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | so_3094056_short_3411d51b7c | so_3094056_short_3411d51b7c | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3126932_short_0924f31c89 | so_3126932_short_0924f31c89 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3246433_pg_96545 | so_3246433_pg_96545 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3293479_pg_89088 | so_3293479_pg_89088 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3312289_tt_64576 | so_3312289_tt_64576 | - | 0.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | so_3457502_ff_66654 | so_3457502_ff_66654 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3457502_tt_66654 | so_3457502_tt_66654 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3538152_ff_71238 | so_3538152_ff_71238 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3538152_tt_71238 | so_3538152_tt_71238 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3575367_ff_94402 | so_3575367_ff_94402 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3575367_tt_94402 | so_3575367_tt_94402 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3638648_ff_15121 | so_3638648_ff_15121 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3638648_tt_15121 | so_3638648_tt_15121 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3677109_ff_30064 | so_3677109_ff_30064 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3677109_tt_30064 | so_3677109_tt_30064 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2783666_short_1ae3ac6465 | so_2783666_short_1ae3ac6465 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3065639_short_6ba0c1ce35 | so_3065639_short_6ba0c1ce35 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3161341_short_5cc4e0df2b | so_3161341_short_5cc4e0df2b | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3240936_pg_56255 | so_3240936_pg_56255 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3290712_ff_15750 | so_3290712_ff_15750 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3290712_tt_15750 | so_3290712_tt_15750 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3433425_ff_86601 | so_3433425_ff_86601 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3433425_tt_86601 | so_3433425_tt_86601 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_667028_short_9186940091 | so_667028_short_9186940091 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_734979_short_9f0ac1ebe6 | so_734979_short_9f0ac1ebe6 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 22.6 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | PROGRESS: drt_violations: falling inside the active iteration (1829 -> 1657) |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 6.3 | last meaningful line 0.7 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 28.8 | last meaningful line 9.0 h ago (58026/58026 lines) | PROGRESS: computing (1.39 cores), quiet 9.01 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 6.6 | last meaningful line 0.4 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 6.9 | last meaningful line 6.8 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.85 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 6.9 | last meaningful line 6.8 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 6.85 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 3.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 19.3 | last meaningful line 0.1 h ago (101/101 lines) | PROGRESS: log still growing |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 6.9 | last meaningful line 0.1 h ago (101/101 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 8.4 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 140514 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 18.7 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 25.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 17.3 | last meaningful line 10.8 h ago (66695/66695 lines) | PROGRESS: computing (2.32 cores), quiet 10.76 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.6 | last meaningful line 0.3 h ago (52084/52084 lines) | PROGRESS: log still growing |  |
