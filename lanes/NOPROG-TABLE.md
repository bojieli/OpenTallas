# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 07:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 88, 'NO-DATA': 20, 'KEEP': 2, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 49.4 | last meaningful line 24.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.7 | drt_violations best 3912 last 3912 rows 17 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (400/1419 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1408460-454 | 1408460 | short | 1.6 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 6.4 | last meaningful line 3.3 h ago (23/23 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 2.1 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-2453505-3955 | 2453505 | abstract_exact_cuts | 0.7 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_2538867_short_03b36765f7 | so_2538867_short_03b36765f7 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 6.8 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 3.7 | overflow best 0.7717 last 0.7717 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 156.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 2.5 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-237109-22706 | 237109 | beol_in | 0.2 | last meaningful line 0.0 h ago (1769/1769 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 1.8 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 0.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-448707-6678 | 448707 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 3.3 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 8.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 3.2 | overflow best 0.0997 last 0.0997 rows 41 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 5.3 | last meaningful line 0.8 h ago (1737/1738 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 156.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1281187-0-check | ot-rb-1281187-0-check | check | 1.2 | last meaningful line 0.1 h ago (2558/2558 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-2187269-16190 | 2187269 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2252422-31872 | 2252422 | short | 0.3 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2317163-31062 | 2317163 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2495256-16904 | 2495256 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 3.0 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 3.9 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 3.6 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 3.7 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 2.7 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | so_2488133_short_f3deb30def | so_2488133_short_f3deb30def | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2509432_ff_73148 | so_2509432_ff_73148 | sta | 0.0 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2509432_tt_73148 | so_2509432_tt_73148 | sta | 0.0 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2516950_tt_83238 | so_2516950_tt_83238 | sta | 0.0 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-581429 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-976514 | dsdv_slice_c1x_C__t4 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-702722 | dsdv_slice_c1x_C__t6 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-1534791-0-check | ot-rb-1534791-0-check | check | 0.6 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-1988301-0-check | ot-rb-1988301-0-check | check | 0.3 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-2353297-0-check | ot-rb-2353297-0-check | check | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | w | 0.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1624616-11121 | 1624616 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1970182-19601 | 1970182 | gds | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1972027-27440 | 1972027 | gds | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2048533-19917 | 2048533 | gds | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2231139-16055 | 2231139 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2311583-14521 | 2311583 | r1.cdrc | 0.1 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2322133-32390 | 2322133 | plan1 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-2362983-11013 | 2362983 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2367888-14274 | 2367888 | deck | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2379804-5593 | 2379804 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2382863-5967 | 2382863 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2389556-16911 | 2389556 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2414670-7755 | 2414670 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2420834-32041 | 2420834 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2706427-31713 | 2706427 | w | 2.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 2.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 2.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 2.2 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | merged_0 | 3.2 | last meaningful line 0.0 h ago (1334/1334 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 7.9 | last meaningful line 0.0 h ago (2101/2101 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | tt_setup_repair_grt | 7.9 | last meaningful line 0.0 h ago (729/729 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 7.9 | last meaningful line 0.1 h ago (2504/2510 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.3 | last meaningful line 0.3 h ago (1479/1479 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.7 | repair_Remaining best 429206 last 429206 rows 1391 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (3448/3448 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-2061498-0-check | ot-rb-2061498-0-check | check | 0.2 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1029060-21718 | 1029060 | deck | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 0.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | dk | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1847282-16547 | 1847282 | run | 2.7 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-2248641-9240 | 2248641 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-490860-440 | 490860 | route | 1.5 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | run | 1.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | run | 1.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 1.3 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | run | 3.3 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | postplace_setup | 3.0 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (457/457 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | merged_gds_drc | 12.9 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 12.4 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 6.6 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 58.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-1326552-11892 | 1326552 | short_new | 2.8 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-155871-26636 | 155871 | deck | 1.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 0.8 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3978144-27469 | 3978144 | deck | 1.4 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-636514-18968 | 636514 | plan1 | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | otc-793501-4226 | 793501 | deck | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | kit_views | 15.4 |  | NO-DATA: empty log |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 25.7 | last meaningful line 0.8 h ago (72/72 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_955882_short_c27381a8e8 | so_955882_short_c27381a8e8 | kit_views | 1.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 156.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 4.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 1.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | chk_plant | 0.7 | last meaningful line 0.2 h ago (119/119 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2680942-21739 | 2680942 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 2.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 2.4 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 2.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 1.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2420835-10463 | 2420835 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | abstract_exact_cuts | 13.4 | last meaningful line 3.5 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 7.9 | drt_violations best 769 last 769 rows 16 | before-window best 185159, window best 769 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 11.4 | last meaningful line 9.3 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 9.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 8.4 | last meaningful line 8.3 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 10.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.4 | grt_overflow best 0 last 198 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 3.2 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_2_tapbal_grt | 3.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
