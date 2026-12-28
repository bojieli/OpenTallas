# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 07:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'NO-DATA': 20, 'YOUNG': 97, 'KEEP': 3, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 48.9 | last meaningful line 24.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.2 | drt_violations best 3990 last 3990 rows 16 | before-window best 4030, window best 3990 | NO-PROGRESS: drt_violations best 3990 vs 4030 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | kit_views | 12.9 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | hold_gate | 2.7 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | gunit_path_2621582 | gunit_path_2621582 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1369435-16427 | 1369435 | short | 3.0 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-1408460-454 | 1408460 | short | 1.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 5.9 | last meaningful line 2.8 h ago (23/23 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | short | 2.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 1.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2453505-3955 | 2453505 | kit_views | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_2538867_ff_56056 | so_2538867_ff_56056 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2538867_tt_56056 | so_2538867_tt_56056 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 6.3 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 3.2 | last meaningful line 0.8 h ago (2792/2792 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 156.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 2.0 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 1.3 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 0.2 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 2.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 7.7 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 2.7 | overflow best 0.4513 last 0.4737 rows 10 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_5_place_dp | 5.3 | last meaningful line 0.3 h ago (167/167 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 4.8 | last meaningful line 1.0 h ago (1735/1736 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 155.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1281187-0-check | ot-rb-1281187-0-check | check | 0.7 | last meaningful line 0.1 h ago (2548/2548 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | ot-rb-1989697-0-check | ot-rb-1989697-0-check | check | 0.0 | last meaningful line -0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1842753-20458 | 1842753 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1895518-17695 | 1895518 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1914052-15498 | 1914052 | short | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1988048-9916 | 1988048 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | run | 2.5 | last meaningful line 0.6 h ago (6/6 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | run | 3.4 | last meaningful line 0.6 h ago (6/6 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | rr_1948882_ff_94219 | rr_1948882_ff_94219 | sta | 0.0 | last meaningful line -0.0 h ago (342/342 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | rr_1949076_ff_58251 | rr_1949076_ff_58251 | sta | 0.0 | last meaningful line 0.0 h ago (6278/6278 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 3.1 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 3.2 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 2.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | so_1972692_short_084734b4b1 | so_1972692_short_084734b4b1 | scan | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dhq_lepseam_ctl_ff_1069358 | dhq_lepseam_ctl_ff_1069358 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dhq_lepseam_new_tt_1391313 | dhq_lepseam_new_tt_1391313 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-581429 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-976514 | dsdv_slice_c1x_C__t4 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-702722 | dsdv_slice_c1x_C__t6 | 2_1_floorplan | 0.6 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-1439612-0-check | ot-rb-1439612-0-check | check | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1484912-0-check | ot-rb-1484912-0-check | check | 0.1 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1497501-0-check | ot-rb-1497501-0-check | check | 0.1 | last meaningful line -0.0 h ago (205/205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1534791-0-check | ot-rb-1534791-0-check | check | 0.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1109968-13701 | 1109968 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1147411-32271 | 1147411 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1221925-14529 | 1221925 | route | 0.3 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | short | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1479294-24723 | 1479294 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1553820-30654 | 1553820 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1557622-27125 | 1557622 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1624616-11121 | 1624616 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1650334-23960 | 1650334 | base.cdrc | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1650472-10776 | 1650472 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 1.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 1.8 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 1.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 1.7 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | short | 3.5 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-643000-23565 | 643000 | short_in | 0.6 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-654420-17122 | 654420 | short_in | 0.6 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-766986-29423 | 766986 | deck | 0.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | merged_2 | 2.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_1602800_short_f175dbb19f | so_1602800_short_f175dbb19f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_3_place_gp | 1.2 | overflow best 0.0995 last 0.0995 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 7.4 | last meaningful line 0.1 h ago (2170/2170 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 7.4 | grt_hold_TNS best 5658.7 last 5658.7 rows 2 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (1460/1460 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.1 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.3 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1517606-0-check | ot-rb-1517606-0-check | check | 0.2 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-1-check_digest | ot-rb-1941800-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1029060-21718 | 1029060 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | dk | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1631516-17125 | 1631516 | ctl | 0.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1631517-26544 | 1631517 | ctl | 0.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1675727-22178 | 1675727 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 2.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-422557-5932 | 422557 | short | 3.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-490860-440 | 490860 | route | 1.0 | last meaningful line 0.1 h ago (375/375 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 0.9 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 0.9 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 0.8 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-682857-30639 | 682857 | short_new | 0.8 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 2.8 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_4_place_resized | 2.5 | last meaningful line 0.1 h ago (752/752 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | merged_gds_drc | 12.4 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 11.9 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 6.1 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 58.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1326552-11892 | 1326552 | short_in | 2.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-155871-26636 | 155871 | deck | 0.5 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3978144-27469 | 3978144 | deck | 0.9 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-562393-15501 | 562393 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 2.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | generate_abstract | 14.9 | last meaningful line 0.2 h ago (63/63 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 25.2 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_1074443_short_fc65d57514 | so_1074443_short_fc65d57514 | generate_abstract | 0.6 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_955882_short_c27381a8e8 | so_955882_short_c27381a8e8 | generate_abstract | 0.7 | last meaningful line 0.2 h ago (63/63 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.9 | last meaningful line 0.8 h ago (485/1504 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (301/301 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 156.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 4.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 0.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | p_new | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 2.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 1.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 1.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 1.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1312782-25451 | 1312782 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | sfcol3r_cts | sfcol3r_cts | 4_1_cts | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 7.4 | drt_violations best 769 last 769 rows 16 | before-window best 185159, window best 769 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 10.9 | last meaningful line 8.8 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 8.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 10.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_2_tapbal_grt | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
