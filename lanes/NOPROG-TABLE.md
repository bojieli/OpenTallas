# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 2, 'YOUNG': 94, 'NO-DATA': 19, 'KEEP': 3, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 7.1 | drt_violations best 820 last 820 rows 15 | R5 iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y | DRT-BOX-STALL: iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | otc-235702-17672 | 235702 | drc | 48.7 | last meaningful line 24.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 26.9 | drt_violations best 3990 last 3990 rows 16 | before-window best 4030, window best 3990 | NO-PROGRESS: drt_violations best 3990 vs 4030 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | tt_setup_repair | 2.4 | repair_TNS best 65087.1 last 65087.1 rows 30 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-1369435-16427 | 1369435 | short | 2.8 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1408460-454 | 1408460 | short | 0.8 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 5.7 | last meaningful line 2.5 h ago (23/23 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | short | 2.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 1.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2347922-6338 | 2347922 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 6.0 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.9 | last meaningful line 0.5 h ago (2792/2792 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 156.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 1.8 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 1.0 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3754966-18475 | 3754966 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-808693-19536 | 808693 | short | 2.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-9304-10855 | 9304 | short | 3.2 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (1830/1830 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_5_place_dp | 5.0 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 4.6 | last meaningful line 0.7 h ago (1735/1736 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 155.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1281187-0-check | ot-rb-1281187-0-check | check | 0.4 | last meaningful line 0.1 h ago (2542/2542 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1019071-29524 | 1019071 | tiled | 0.7 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1346224-26670 | 1346224 | deck | 0.4 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1651454-7343 | 1651454 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1733978-17344 | 1733978 | ant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-1741262-24992 | 1741262 | plan4 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-2479187-1716 | 2479187 | short | 2.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 2.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 3.2 | last meaningful line 0.3 h ago (55/55 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 2.8 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 2.9 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 1.9 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dhq_lepseam_ctl_tt_1069358 | dhq_lepseam_ctl_tt_1069358 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-581429 | dsdv_slice_c1x_C__t1 | synth_odb_v | 0.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-976514 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-702722 | dsdv_slice_c1x_C__t6 | port_bind | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | net_load | 3.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1215691-0-check | ot-rb-1215691-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1061846-5999 | 1061846 | gen_lint_yosys | 0.1 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1109968-13701 | 1109968 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1147411-32271 | 1147411 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1186879-15302 | 1186879 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1208159-15697 | 1208159 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1220576-1502 | 1220576 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1221925-14529 | 1221925 | route | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1229740-13162 | 1229740 | r3.cdrc | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1260261-1356 | 1260261 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1492652-31489 | 1492652 | deck | 2.2 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | run | 1.6 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 1.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 1.5 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 1.5 | last meaningful line 0.6 h ago (19/19 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | run | 3.3 | last meaningful line 0.4 h ago (16/16 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-588961-18135 | 588961 | deck | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-643000-23565 | 643000 | short_in | 0.4 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-654420-17122 | 654420 | short_new | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-664833-2000 | 664833 | deck | 0.4 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-725145-13163 | 725145 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-766986-29423 | 766986 | deck | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | merged_2 | 2.5 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_3_place_gp | 1.0 | overflow best 0.648 last 0.648 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | hat_gate_before_TT | 7.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (2162/2162 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 7.2 | grt_hold_TNS best 5658.7 last 5658.73 rows 2 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (1455/1455 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.9 | overflow best 0.1991 last 0.1991 rows 37 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (54523/54523 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-0-check | ot-rb-1941800-0-check | check | 1.9 | last meaningful line 0.2 h ago (338/338 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-1029060-21718 | 1029060 | deck | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-1221369-22854 | 1221369 | ctl | 0.2 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1221370-30041 | 1221370 | ctl | 0.2 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1296753-13614 | 1296753 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1364721-31320 | 1364721 | flat | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1385289-15736 | 1385289 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 2.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-2017937-27365 | 2017937 | dk | 1.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-319884-6351 | 319884 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-422557-5932 | 422557 | short | 2.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-429058-14791 | 429058 | short_in | 0.7 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-490860-440 | 490860 | route | 0.7 | last meaningful line 0.1 h ago (369/369 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 0.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 0.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 0.6 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-682857-30639 | 682857 | short_new | 0.6 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 2.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.2 | overflow best 0.2664 last 0.3583 rows 271 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | abstract_exact | 12.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 11.7 | last meaningful line 0.3 h ago (424/425 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 5.8 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 58.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1326552-11892 | 1326552 | short_new | 2.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-155871-26636 | 155871 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 3.3 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3978144-27469 | 3978144 | deck | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 2.3 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | generate_abstract | 14.6 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 24.9 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1074443_short_fc65d57514 | so_1074443_short_fc65d57514 | generate_abstract | 0.3 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_955882_short_c27381a8e8 | so_955882_short_c27381a8e8 | generate_abstract | 0.4 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.7 | last meaningful line 0.5 h ago (485/1498 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_2_tapbal_grt | 2.6 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 156.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 4.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 0.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 1.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 1.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 1.5 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 0.9 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | pvso-uatt-sta | pvso-uatt-sta | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1165555-24811 | 1165555 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | sfcol3r_cts | sfcol3r_cts | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | generate_abstract | 12.6 | last meaningful line 0.2 h ago (65/65 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 10.6 | last meaningful line 8.5 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 7.6 | last meaningful line 7.5 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 9.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
