# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 08:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 108, 'NO-DATA': 29, 'KEEP': 3, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 50.4 | last meaningful line 24.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.7 | drt_violations best 3912 last 13238 rows 18 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 o | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | tt_setup_repair_grt | 4.2 | repair_Viol best 59 last 59 rows 36 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | otc-217909-14979 | 217909 | short | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-234649-15956 | 234649 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 1.4 | last meaningful line 0.8 h ago (16/16 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3700691-21784 | 3700691 | short | 0.7 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 7.8 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 4.7 | overflow best 0.2197 last 0.2197 rows 54 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1469932 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 157.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1592822-16012 | 1592822 | rr | 0.1 | last meaningful line 0.0 h ago (754/754 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1652368-7076 | 1652368 | short | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 1.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-588186-11870 | 588186 | short | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-993030-32463 | 993030 | short | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 9.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p5-3423379 | kv3_hg_v1p5 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2637217 | kv3_pv_v1n | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (26190/26190 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 157.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3420448-0-check | ot-rb-3420448-0-check | check | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-3483703-0-check | ot-rb-3483703-0-check | check | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-2252422-31872 | 2252422 | run | 1.3 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3158213-21418 | 3158213 | run | 0.3 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3237636-7432 | 3237636 | gds | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3323668-31593 | 3323668 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3370148-19481 | 3370148 | short | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3411953-23160 | 3411953 | short | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 4.6 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 4.7 | last meaningful line 1.8 h ago (75/75 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 3.7 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2619934 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2857651 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2788 last 0.2788 rows 40 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2676397 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3312868 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2943762 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-3646391-0-check | ot-rb-3646391-0-check | check | 0.3 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-3780980-0-check | ot-rb-3780980-0-check | check | 0.2 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3833142-0-check | ot-rb-3833142-0-check | check | 0.2 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3918527-1-check_digest | ot-rb-3918527-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | short | 1.7 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1970182-19601 | 1970182 | gds | 1.3 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1972027-27440 | 1972027 | gds | 1.3 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2414670-7755 | 2414670 | short | 1.0 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 3.3 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 3.2 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-3394236-7360 | 3394236 | obs | 0.4 | last meaningful line 0.0 h ago (1930/1930 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3499604-32346 | 3499604 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3544329-27645 | 3544329 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3562117-5356 | 3562117 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3728565-32657 | 3728565 | short | 0.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3865354-7938 | 3865354 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | otc-3948881-24582 | 3948881 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4002409-12071 | 4002409 | r1.cdrc | 0.1 | last meaningful line 0.1 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4057487-8477 | 4057487 | deck | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4110170-21079 | 4110170 | deck | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4116470-16667 | 4116470 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4119217-18471 | 4119217 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4125718-19032 | 4125718 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4157521-2597 | 4157521 | r1.cdrc | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4176256-3449 | 4176256 | plant | 0.0 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | md2 | 4.2 |  | NO-DATA: empty log |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-3290240 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949482 | kv3_pv_v1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (17610/17610 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949989 | kv3_pv_v1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (17738/17738 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 8.9 | last meaningful line 0.0 h ago (2208/2208 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2660076 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (44353/44353 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2664714 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (43507/43507 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (1494/1494 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.6 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.8 | last meaningful line 0.2 h ago (3482/3482 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ot-rb-3023253-0-check | ot-rb-3023253-0-check | check | 0.4 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 1.7 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | dk | 1.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 3.7 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2578587-20164 | 2578587 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2743809-12990 | 2743809 | short | 0.6 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3363509-24899 | 3363509 | flat | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3392037-13537 | 3392037 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 2.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 2.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 2.3 | last meaningful line 0.1 h ago (337/337 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-1092676 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2091225 | kv3_hg_v1p2 | port_bind | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (578/1585 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 13.4 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__s_2N_L4__s_2N_x06-1909356 | street_stn__s_2N_L4__s_2N_x06 | 5_2_route | 0.3 | drt_violations best 948 last 948 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.7 | overflow best 0.3824 last 0.4506 rows 2106 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (1569/1569 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 59.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-1312509-18064 | 1312509 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1523647-16149 | 1523647 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1569198-25269 | 1569198 | obs | 0.6 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1711335-712 | 1711335 | lec | 0.4 | LEC last write 0.4 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| epyc9 | otc-1915075-20478 | 1915075 | deck | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2027436-16726 | 2027436 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2107628-2983 | 2107628 | obs | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 1.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-793501-4226 | 793501 | deck | 1.3 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | ppr-dpkit-svc_lo_dsdv_svc_rs__t5-1234735-1929497 | ppr-dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | tcl | 0.2 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1854861_ff_77176 | so_1854861_ff_77176 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1854861_tt_77176 | so_1854861_tt_77176 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | so_1859321_short_61cad74cb0 | so_1859321_short_61cad74cb0 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | abstract_exact_cuts | 16.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 26.7 | last meaningful line 0.9 h ago (74/74 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | ot-rb-3312311-1-check_digest | ot-rb-3312311-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3039881-14876 | 3039881 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-3298716-24514 | 3298716 | chk_new | 0.4 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3355447-8253 | 3355447 | chk_plant | 0.4 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3617215-16368 | 3617215 | dk | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3617217-712 | 3617217 | dk | 0.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_3380091_short_d272492bb9 | so_3380091_short_d272492bb9 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_955882_pg_31274 | so_955882_pg_31274 | abstract_exact_cuts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1__r88f4bfb40-3972149 | kv3_hg_v1__r88f4bfb40 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1__r8dffc461a-3964356 | kv3_hg_v1__r8dffc461a | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3449288 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.3 | repair_Viol best 6893 last 6893 rows 397 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (103/103 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.4 | last meaningful line 0.1 h ago (51743/51743 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 157.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3787573-0-check | ot-rb-3787573-0-check | check | 0.1 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 2.2 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | beol_in | 1.7 | last meaningful line 0.0 h ago (2003/2003 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2680942-21739 | 2680942 | short | 1.1 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-3489384-14522 | 3489384 | short | 0.3 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 3.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | otc-3767889-30223 | 3767889 | deck | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 3.4 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 3.2 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 2.6 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | s81col-c3-pvf1445dce-1857725-fit0 | s81col-c3-pvf1445dce-1857725-fit0 | core0 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv110cabb8-3985002-cbstart | s81col-c3-pv110cabb8-3985002-cbstart | coreblkstart | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-5 | s81col-c3-pv8995e794-1885270 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 14.4 | last meaningful line 0.6 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 7.4 | last meaningful line 2.8 h ago (13/13 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 8.9 | drt_violations best 738 last 1174 rows 18 | before-window best 185159, window best 738 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 12.4 | last meaningful line 10.3 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 10.25 h < 12 h: silence is not a stall while the CPU  |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 9.4 | last meaningful line 9.3 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 6.3 | last meaningful line 1.3 h ago (1739/1740 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 8.9 | grt_overflow best 0 last 7 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 11.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 7.6 | drt_violations best 13479 last 13479 rows 1 | before-window best 13479, window best 13479 | PROGRESS: drt_violations: active iteration at 3728 < best completed total 13479 (in-iterat |  |
| intel3 | dpkit-gunit__t1-2997641 | gunit__t1 | 3_5_place_dp | 0.8 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_2_tapbal_grt | 4.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | pregrt_ff_hold | 4.4 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
