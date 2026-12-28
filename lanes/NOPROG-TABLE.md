# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 2, 'YOUNG': 96, 'NO-DATA': 12, 'KEEP': 2, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 6.6 | drt_violations best 820 last 820 rows 15 | R5 iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y | DRT-BOX-STALL: iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | otc-235702-17672 | 235702 | drc | 48.2 | last meaningful line 24.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 26.4 | drt_violations best 3990 last 3990 rows 16 | before-window best 4030, window best 3990 | NO-PROGRESS: drt_violations best 3990 vs 4030 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-1210282-0-check | ot-rb-1210282-0-check | check | 0.5 | last meaningful line 0.1 h ago (194432/194432 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1027645-23729 | 1027645 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1369435-16427 | 1369435 | short | 2.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1408460-454 | 1408460 | short | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 5.2 | last meaningful line 2.0 h ago (23/23 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | short | 2.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 0.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1637652_short_0b146448c0 | so_1637652_short_0b146448c0 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 5.5 | last meaningful line 0.5 h ago (492/493 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.2 h ago (2792/2792 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 155.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 1.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 0.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3158981-6774 | 3158981 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 2.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-9304-10855 | 9304 | short | 2.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 6.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.0 | overflow best 0.4833 last 0.4833 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 4.1 | last meaningful line 1.0 h ago (1733/1734 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 155.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1019071-29524 | 1019071 | deep | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1135662-26395 | 1135662 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1165202-22428 | 1165202 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1182958-8360 | 1182958 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2479187-1716 | 2479187 | short | 1.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 1.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-3042079-13310 | 3042079 | deck | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-615782-12012 | 615782 | tiled | 0.6 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 2.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-915710-28411 | 915710 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-980692-31753 | 980692 | deep | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 2.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 1.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (61795/61795 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | ot-rb-3176912-1-check | ot-rb-3176912-1-check | check | 0.4 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-3196324-1-check | ot-rb-3196324-1-check | check | 0.4 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-3853480-1-check_digest | ot-rb-3853480-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-4103786-0-check | ot-rb-4103786-0-check | check | 0.3 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-424151-0-check | ot-rb-424151-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-430247-0-check | ot-rb-430247-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-142174-29328 | 142174 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1492652-31489 | 1492652 | deck | 1.7 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-174078-8011 | 174078 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-203438-4426 | 203438 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 1.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 1.0 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 1.0 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 1.0 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-307523-776 | 307523 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | short | 2.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-4137270-23139 | 4137270 | deck | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-427046-28944 | 427046 | short | 2.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-455642-3917 | 455642 | plan4 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-455881-14599 | 455881 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | macros_only_2 | 2.0 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 5_1_grt | 6.7 | last meaningful line 0.0 h ago (312/329 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | tt_setup_repair_grt | 6.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1451/2128 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 6.7 | last meaningful line 0.0 h ago (2242/2242 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (1447/1447 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.4 | overflow best 0.4757 last 0.4757 rows 24 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (54473/54473 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-0-check | ot-rb-1941800-0-check | check | 1.4 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | ot-rb-3902870-0-check | ot-rb-3902870-0-check | check | 0.8 | last meaningful line 0.0 h ago (11313/11313 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 1.5 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2017937-27365 | 2017937 | dk | 1.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-285998-16908 | 285998 | beol_new | 0.3 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-319884-6351 | 319884 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-422557-5932 | 422557 | short | 2.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-429058-14791 | 429058 | beol_new | 0.2 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-450588-3186 | 450588 | obs | 2.3 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-490860-440 | 490860 | route | 0.2 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-583969-6080 | 583969 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 0.1 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-682857-30639 | 682857 | chk_plant | 0.1 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-756064-22653 | 756064 | flat | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-777935-20860 | 777935 | parent | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 2.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.7 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1848396 | kv3_pv_v1n | 4_1_cts | 1.2 | last meaningful line 0.3 h ago (26322/26322 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | abstract_exact | 11.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 11.2 | last meaningful line 0.1 h ago (420/421 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 5.3 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5894 last 0.5894 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 57.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1064088-25978 | 1064088 | deck | 1.7 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1326552-11892 | 1326552 | beol_in | 1.5 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2378925-399 | 2378925 | lec | 1.0 | LEC last write 1.0 h ago | YOUNG: evidence 1.0 h < 6 h |  |
| epyc9 | otc-2851914-30096 | 2851914 | deck | 2.8 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 2.8 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-3978144-27469 | 3978144 | deck | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 1.8 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 6_report | 14.1 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 6_report | 24.4 | last meaningful line 0.3 h ago (168/168 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (468/484 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (254/254 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 155.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 3.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 1.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 1.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3589277_short_d42816505d | so_3589277_short_d42816505d | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | generate_abstract | 12.1 | last meaningful line 0.2 h ago (63/63 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 10.1 | last meaningful line 8.0 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 8 h < 12 h: silence is not a stall while the CPU work |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 7.1 | last meaningful line 7.0 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 9.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_1_cts | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
