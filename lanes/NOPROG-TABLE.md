# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 126, 'NO-DATA': 31, 'KEEP': 21, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 42.7 | last meaningful line 23.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.3 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 20.9 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:9346 -> 10:3649 | GRT-LABEL: DESIGN-FAIL: overflow 3649 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_4_place_resized | 4.8 | last meaningful line 0.1 h ago (780/780 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 6.6 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1579/1579 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-1019314-6903 | 1019314 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-1150053-17147 | 1150053 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1180985-16787 | 1180985 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1187388-11429 | 1187388 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1203563-18745 | 1203563 | deck | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1240462-11217 | 1240462 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-135448-23556 | 135448 | plant | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | otc-342860-23674 | 342860 | plant | 3.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-363345-9214 | 363345 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7682 last 0.7682 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | postcts_gate_FF | 1.1 | last meaningful line -0.0 h ago (13749/13749 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.6 | last meaningful line 0.7 h ago (1729/2742 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 150.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 4.6 | last meaningful line 2.5 h ago (646/646 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 3.6 | last meaningful line 1.5 h ago (646/646 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | run | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3969517-11178 | 3969517 | run | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | run | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4168917-18562 | 4168917 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4174033-25341 | 4174033 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | so_3571544_short_88fece03e6 | so_3571544_short_88fece03e6 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3684822_short_9caefad63b | so_3684822_short_9caefad63b | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4080522_ff_80469 | so_4080522_ff_80469 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_4080522_tt_80469 | so_4080522_tt_80469 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_1_floorplan | 0.5 | last meaningful line 0.3 h ago (111/111 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.3 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kqc-qfd_tile_nk_a0c_a0nksf-988967-lec | qfd_tile_nk_a0c_a0nksf | lec | 0.5 | LEC last write 0.0 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 149.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1225509-25353 | 1225509 | w | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1320893-9271 | 1320893 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1393819-15913 | 1393819 | tiled | 0.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1467003-5091 | 1467003 | deck | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1507937-13359 | 1507937 | deep | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 0.2 | LEC last write 0.0 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc14 | otc-1512326-21733 | 1512326 | tiled | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1612152-11387 | 1612152 | deep | 0.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1623204-32751 | 1623204 | deep | 0.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1627350-30673 | 1627350 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1636783-6909 | 1636783 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1684021-16802 | 1684021 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1736525-9390 | 1736525 | deep | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | w | 2.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | w | 2.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-376353-31811 | 376353 | merged_0 | 1.3 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-764410-22866 | 764410 | macros_only_19 | 0.9 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | w | 0.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | so_1388275_ff_77368 | so_1388275_ff_77368 | sta | 0.3 | last meaningful line 0.1 h ago (2804/2804 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1388275_tt_77368 | so_1388275_tt_77368 | sta | 0.3 | last meaningful line 0.0 h ago (2933/2933 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_1597975_ff_10474 | so_1597975_ff_10474 | sta | 0.1 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1597975_tt_10474 | so_1597975_tt_10474 | sta | 0.1 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1683651_tt_14375 | so_1683651_tt_14375 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1690492_tt_82502 | so_1690492_tt_82502 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.3 | last meaningful line 0.8 h ago (426/1439 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.0 | last meaningful line 0.7 h ago (428/1439 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | elated_mccarthy | elated_mccarthy | extract | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | hardcore_hofstadter | hardcore_hofstadter | extract | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | laughing_raman | laughing_raman | extract | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | optimistic_chebyshev | optimistic_chebyshev | extract | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-137061-1-check_digest | ot-rb-137061-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 1.8 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | ot-rb-367961-0-check | ot-rb-367961-0-check | check | 0.2 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-553642-0-check | ot-rb-553642-0-check | check | 0.0 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | run | 6.9 | last meaningful line 0.7 h ago (15/15 lines) | YOUNG: evidence 6.9 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | gds | 1.7 | last meaningful line 1.7 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | short | 1.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | short | 1.3 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | short | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 1.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-275949-32349 | 275949 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 3.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-386270-21307 | 386270 | check | 0.2 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-527255-5254 | 527255 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-591046-5460 | 591046 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-596263-29163 | 596263 | c1 | 0.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-605288-19808 | 605288 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2965775_short_c625ce53c3 | so_2965775_short_c625ce53c3 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3480882_pg_81577 | so_3480882_pg_81577 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3559271_pg_10021 | so_3559271_pg_10021 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3785150_short_a203536e1e | so_3785150_short_a203536e1e | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_424267_ff_15442 | so_424267_ff_15442 | sta | 0.1 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_424267_tt_15442 | so_424267_tt_15442 | sta | 0.1 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_572434_ff_11740 | so_572434_ff_11740 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_572434_tt_11740 | so_572434_tt_11740 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-kv3_pv-2680475 | kv3_pv | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.5404 last 0.5404 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.2054 last 0.2054 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6835 last 0.6835 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.644 last 0.644 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 6.8 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.6276 last 0.6276 rows 23 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 6.1 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (1455/1455 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 0.3 | LEC last write 0.1 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | lec | 0.5 | LEC last write 0.1 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc8 | ot-rb-3769838-0-check | ot-rb-3769838-0-check | check | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-4043267-0-check | ot-rb-4043267-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2764082-15586 | 2764082 | dk | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-3299532-11191 | 3299532 | deck | 0.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 3.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-3567950-1238 | 3567950 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3804859-8941 | 3804859 | obs | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3847829-755 | 3847829 | obs | 0.2 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3923989-15242 | 3923989 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-3968016-14737 | 3968016 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3979916-16568 | 3979916 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-4025098-30613 | 4025098 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-4056911-19199 | 4056911 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-4095973-8091 | 4095973 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-4099155-6025 | 4099155 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-4099160-26018 | 4099160 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_4033721_pg_44294 | so_4033721_pg_44294 | pg_check | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 2.7 | last meaningful line 2.6 h ago (4/4 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9583 last 0.9583 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 1.2 | overflow best 0.6269 last 0.6269 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 5.7 | last meaningful line 0.2 h ago (153422/153422 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 2.6 | last meaningful line 1.0 h ago (1605/1605 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 52.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2826268-0-check | ot-rb-2826268-0-check | check | 0.8 | last meaningful line 0.1 h ago (9166/9166 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3932556-17063 | 3932556 | obs | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3932748-7070 | 3932748 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2335674_short_00dbe49ff4 | so_2335674_short_00dbe49ff4 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2493991_short_374ebeb773 | so_2493991_short_374ebeb773 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3424260_ff_18582 | so_3424260_ff_18582 | sta | 0.4 | last meaningful line 0.1 h ago (1417/1417 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3424260_tt_18582 | so_3424260_tt_18582 | sta | 0.4 | last meaningful line 0.1 h ago (1659/1659 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3763054_ff_60970 | so_3763054_ff_60970 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3904343_tt_75393 | so_3904343_tt_75393 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-128542-0-check | ot-rb-128542-0-check | check | 1.1 | last meaningful line 0.1 h ago (89005/89005 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | ot-rb-1951540-1-check_digest | ot-rb-1951540-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1169062_short_3849d566e4 | so_1169062_short_3849d566e4 | scan | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.8 | overflow best 0.4908 last 0.8575 rows 184 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | hat_gate_after_FF | 6.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | hat_gate_after_TT | 6.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 4.3 | last meaningful line 0.7 h ago (1468/1469 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.9 | overflow best 0.2078 last 0.2078 rows 38 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 150.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3732578-0-check | ot-rb-3732578-0-check | check | 0.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2610590-8736 | 2610590 | run | 1.3 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-3104749-6687 | 3104749 | deck | 0.8 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | run | 0.3 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3754451-11471 | 3754451 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-3836971-6677 | 3836971 | deck | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2748648_short_8b57bd0e89 | so_2748648_short_8b57bd0e89 | scan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3293479_short_4ed2203f9e | so_3293479_short_4ed2203f9e | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3312289_short_70b1e85a41 | so_3312289_short_70b1e85a41 | - | 0.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | so_3457502_short_c075babafa | so_3457502_short_c075babafa | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3538152_short_3885ec8341 | so_3538152_short_3885ec8341 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3575367_short_d637d4c0ff | so_3575367_short_d637d4c0ff | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3638648_ff_15121 | so_3638648_ff_15121 | sta | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3638648_tt_15121 | so_3638648_tt_15121 | sta | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3677109_short_5306ee5ea9 | so_3677109_short_5306ee5ea9 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3832050_pg_54026 | so_3832050_pg_54026 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3862342_ff_70897 | so_3862342_ff_70897 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3862342_tt_70897 | so_3862342_tt_70897 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3290712_short_b630bf4472 | so_3290712_short_b630bf4472 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3433425_short_5d95e933b0 | so_3433425_short_5d95e933b0 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_734979_short_9f0ac1ebe6 | so_734979_short_9f0ac1ebe6 | scan | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 6.6 | last meaningful line 0.9 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 29.1 | last meaningful line 9.3 h ago (58026/58026 lines) | PROGRESS: computing (2.5 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 6.9 | last meaningful line 0.7 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 7.2 | last meaningful line 7.1 h ago (2/2 lines) | PROGRESS: computing (0.98 cores), quiet 7.1 h < 12 h: silence is not a stall while the CPU |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 7.2 | last meaningful line 7.1 h ago (2/2 lines) | PROGRESS: computing (0.99 cores), quiet 7.1 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 3.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 19.6 | last meaningful line 0.0 h ago (109/109 lines) | PROGRESS: log still growing |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 7.2 | last meaningful line 0.0 h ago (109/109 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 8.6 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 140514 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 18.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 25.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 17.6 | last meaningful line 11.0 h ago (66695/66695 lines) | PROGRESS: computing (2.32 cores), quiet 11.01 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.8 | last meaningful line 0.5 h ago (52084/52084 lines) | PROGRESS: log still growing |  |
