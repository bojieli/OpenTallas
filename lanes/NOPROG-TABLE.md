# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 111, 'NO-DATA': 22, 'KEEP': 2, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 50.2 | last meaningful line 24.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.4 | drt_violations best 3912 last 13238 rows 18 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 o | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (2211/2234 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 1.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3452153-4260 | 3452153 | short | 0.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3700691-21784 | 3700691 | short | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-4175986-15939 | 4175986 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 7.5 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 4.4 | overflow best 0.4837 last 0.4837 rows 43 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 157.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1335213-21318 | 1335213 | rr | 0.1 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 1.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-588186-11870 | 588186 | short | 0.7 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-993030-32463 | 993030 | short | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_4_place_resized | 4.0 | last meaningful line 0.3 h ago (868/868 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2637217 | kv3_pv_v1n | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (26113/26113 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 6.1 | last meaningful line 1.0 h ago (1739/1740 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 157.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2252422-31872 | 2252422 | short | 1.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 3.7 | last meaningful line 0.1 h ago (73/73 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | otc-2938391-31640 | 2938391 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2990548-26546 | 2990548 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3091560-25968 | 3091560 | short | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3098767-24443 | 3098767 | short | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3158213-21418 | 3158213 | short | 0.1 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3210969-23091 | 3210969 | short | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3237636-7432 | 3237636 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 4.3 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 3.4 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2619934 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 0.6 | last meaningful line -0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2857651 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6907 last 0.6907 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2676397 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 0.6 | last meaningful line -0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3312868 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2943762 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1534791-1-check | ot-rb-1534791-1-check | check | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3646391-0-check | ot-rb-3646391-0-check | check | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3712250-0-check | ot-rb-3712250-0-check | check | 0.0 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | w | 1.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1624616-11121 | 1624616 | deck | 1.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-1970182-19601 | 1970182 | gds | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1972027-27440 | 1972027 | gds | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2414670-7755 | 2414670 | w | 0.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | w | 3.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 3.0 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2862195-19099 | 2862195 | deck | 0.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 3.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 3.0 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-3184414-9912 | 3184414 | deck | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3373824-30066 | 3373824 | r2.cdrc | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3394236-7360 | 3394236 | obs | 0.2 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3450095-3229 | 3450095 | deck | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3499604-32346 | 3499604 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3529879-20567 | 3529879 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3540198-19151 | 3540198 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3544329-27645 | 3544329 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3562117-5356 | 3562117 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3642204-16528 | 3642204 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3653778-31317 | 3653778 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3657736-646 | 3657736 | base.cdrc | 0.1 | last meaningful line 0.1 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3691746-15049 | 3691746 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3727375-17930 | 3727375 | base | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3728565-32657 | 3728565 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3740735-17160 | 3740735 | r1.cdrc | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3740955-6681 | 3740955 | rr | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | deck_pin | 4.0 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v1-2949482 | kv3_pv_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949989 | kv3_pv_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 8.7 | last meaningful line 0.2 h ago (403/1416 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 8.7 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2660076 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2664714 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.1 | last meaningful line 1.0 h ago (1479/1479 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (3463/3463 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | ot-rb-3023253-0-check | ot-rb-3023253-0-check | check | 0.1 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 1.4 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | dk | 1.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 3.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-2578587-20164 | 2578587 | deck | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2743809-12990 | 2743809 | short | 0.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-490860-440 | 490860 | route | 2.2 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 2.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 2.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 2.1 | last meaningful line 0.1 h ago (333/333 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (578/582 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 13.2 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 7.3 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.4 | overflow best 0.6101 last 0.768 rows 1377 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (1335/1335 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 59.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1312509-18064 | 1312509 | deck | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1523647-16149 | 1523647 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-1569198-25269 | 1569198 | obs | 0.3 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1711335-712 | 1711335 | lec | 0.2 | LEC last write 0.2 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc9 | otc-1867501-7103 | 1867501 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1915075-20478 | 1915075 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 1.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-793501-4226 | 793501 | deck | 1.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | so_1854861_tt_77176 | so_1854861_tt_77176 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_1859321_ff_91508 | so_1859321_ff_91508 | sta | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1859321_tt_91508 | so_1859321_tt_91508 | sta | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | abstract_exact_cuts | 16.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 26.4 | last meaningful line 0.6 h ago (74/74 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | ot-rb-3312311-0-check | ot-rb-3312311-0-check | check | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3039881-14876 | 3039881 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3298716-24514 | 3298716 | chk_new | 0.2 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3355447-8253 | 3355447 | p_new | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3505331-29286 | 3505331 | check | 0.0 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3380091_ff_67934 | so_3380091_ff_67934 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3380091_tt_67934 | so_3380091_tt_67934 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_955882_pg_31274 | so_955882_pg_31274 | abstract_exact_cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-3210087 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-gunit__t1-2997641 | gunit__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3449288 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 0.6 | last meaningful line 0.3 h ago (103/103 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (45445/45445 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 157.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 2.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | beol_in | 1.5 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2680942-21739 | 2680942 | short | 0.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3489384-14522 | 3489384 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3496870-5908 | 3496870 | deck | 0.1 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3619112-14616 | 3619112 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 3.4 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 3.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 3.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 2.4 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | s81col-c3-pvf1445dce-1857725-scan0 | s81col-c3-pvf1445dce-1857725-scan0 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-fit4 | s81col-c3-pv8995e794-1885270-fit4 | core4 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 14.1 | last meaningful line 0.4 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 7.2 | last meaningful line 2.5 h ago (13/13 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 8.6 | drt_violations best 738 last 1174 rows 18 | before-window best 185159, window best 738 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 12.1 | last meaningful line 10.0 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 10 h < 12 h: silence is not a stall while the CPU wor |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 9.1 | last meaningful line 9.0 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 11.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-1092676 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-street_stn__s_2N_L4__s_2N_x06-1909356 | street_stn__s_2N_L4__s_2N_x06 | 4_1_cts | 0.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_2_tapbal_grt | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | pregrt_ff_hold | 4.1 | last meaningful line 0.1 h ago (68/68 lines) | PROGRESS: log still growing |  |
