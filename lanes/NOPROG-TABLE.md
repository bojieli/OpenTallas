# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'NO-DATA': 18, 'YOUNG': 93, 'KEEP': 2, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 49.2 | last meaningful line 24.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.4 | drt_violations best 3912 last 3912 rows 17 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | kit_views | 13.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1408460-454 | 1408460 | short | 1.3 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 6.2 | last meaningful line 3.0 h ago (23/23 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 1.9 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-2453505-3955 | 2453505 | kit_views | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2538867_short_03b36765f7 | so_2538867_short_03b36765f7 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 6.5 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 3.4 | last meaningful line 0.0 h ago (2799/2799 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 156.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-183329-0-check | ot-rb-183329-0-check | check | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-158962-810 | 158962 | rr | 0.0 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 2.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-186045-28124 | 186045 | chk_new | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 1.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 3.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 3.0 | overflow best 0.2048 last 0.2048 rows 35 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 5.1 | last meaningful line 0.5 h ago (1737/1738 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 156.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1281187-0-check | ot-rb-1281187-0-check | check | 0.9 | last meaningful line 0.1 h ago (2552/2552 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | ot-rb-2259245-0-check | ot-rb-2259245-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2046045-23704 | 2046045 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2187269-16190 | 2187269 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2252422-31872 | 2252422 | short | 0.0 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2278492-285 | 2278492 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 2.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 3.7 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 3.3 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 3.4 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 2.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | so_2273926_ff_52398 | so_2273926_ff_52398 | sta | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2273926_tt_52398 | so_2273926_tt_52398 | sta | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-581429 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.2 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-976514 | dsdv_slice_c1x_C__t4 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-702722 | dsdv_slice_c1x_C__t6 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1439612-1-check_digest | ot-rb-1439612-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1534791-0-check | ot-rb-1534791-0-check | check | 0.3 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-1685214-0-check | ot-rb-1685214-0-check | check | 0.2 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1813517-2-check_gaps | ot-rb-1813517-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1988301-0-check | ot-rb-1988301-0-check | check | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1312782-25451 | 1312782 | check | 0.5 | last meaningful line 0.4 h ago (116/116 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | short | 0.4 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1624616-11121 | 1624616 | deck | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1650334-23960 | 1650334 | base.cdrc | 0.3 | last meaningful line 0.2 h ago (107/107 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1753370-5158 | 1753370 | base.cdrc | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1851836-11789 | 1851836 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1867102-10037 | 1867102 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1970182-19601 | 1970182 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1972027-27440 | 1972027 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1973666-837 | 1973666 | dump | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2024151-6176 | 2024151 | exact | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 2.1 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 2.0 | last meaningful line 0.5 h ago (28/28 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 2.0 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 2.0 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | short | 3.8 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-643000-23565 | 643000 | short_in | 0.9 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-654420-17122 | 654420 | short_in | 0.9 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | md2 | 3.0 |  | NO-DATA: empty log |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 7.7 | last meaningful line 0.2 h ago (398/1415 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 7.7 | last meaningful line 0.1 h ago (2230/2266 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 7.7 | grt_hold_TNS best 5658.7 last 5658.73 rows 3 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (1479/1479 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.4 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (2820/2820 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-2-check_gaps | ot-rb-1941800-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1029060-21718 | 1029060 | deck | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | dk | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-1836826-19902 | 1836826 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 2.5 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-422557-5932 | 422557 | short | 3.4 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-490860-440 | 490860 | route | 1.2 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 1.2 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 1.2 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 1.1 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-682857-30639 | 682857 | short_new | 1.1 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 3.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (437/437 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | merged_gds_drc | 12.6 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 12.2 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 6.3 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 58.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1326552-11892 | 1326552 | short_in | 2.5 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-155871-26636 | 155871 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3978144-27469 | 3978144 | deck | 1.1 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-636514-18968 | 636514 | plan1 | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-793501-4226 | 793501 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | generate_abstract | 15.1 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 25.4 | last meaningful line 0.6 h ago (72/72 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_1074443_short_fc65d57514 | so_1074443_short_fc65d57514 | generate_abstract | 0.8 | last meaningful line 0.6 h ago (72/72 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_955882_short_c27381a8e8 | so_955882_short_c27381a8e8 | generate_abstract | 0.9 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 156.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 4.6 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 1.0 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | chk_plant | 0.5 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 2.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 2.2 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 2.0 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 1.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | sfcol3r_cts | sfcol3r_cts | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 7.6 | drt_violations best 769 last 769 rows 16 | before-window best 185159, window best 769 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 11.1 | last meaningful line 9.0 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 9 h < 12 h: silence is not a stall while the CPU work |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 8.1 | last meaningful line 8.0 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 10.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 2.7 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.2 | grt_overflow best 0 last 198 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 2.9 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
