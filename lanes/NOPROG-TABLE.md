# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 08:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 92, 'NO-DATA': 27, 'KEEP': 1, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 49.9 | last meaningful line 24.3 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.3 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.2 | drt_violations best 3912 last 13238 rows 18 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 o | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (2132/2132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 2.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3452153-4260 | 3452153 | short | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3700691-21784 | 3700691 | short | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3887584-10257 | 3887584 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 7.3 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 4.2 | overflow best 0.6246 last 0.6246 rows 31 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 157.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1076862-25547 | 1076862 | rr | 0.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 3.0 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 1.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-588186-11870 | 588186 | short | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-993030-32463 | 993030 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 8.7 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_4_place_resized | 3.7 | last meaningful line 0.0 h ago (868/868 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2637217 | kv3_pv_v1n | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 5.8 | last meaningful line 1.3 h ago (1737/1738 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 156.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2714549-1-check_digest | ot-rb-2714549-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | otc-2252422-31872 | 2252422 | short | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2613749-23140 | 2613749 | deck | 0.4 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 3.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2863586-3824 | 2863586 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2936613-32000 | 2936613 | flat | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2938391-31640 | 2938391 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2941293-29211 | 2941293 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2958617-2015 | 2958617 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2990548-26546 | 2990548 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2994168-8562 | 2994168 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 4.1 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 4.2 | last meaningful line 1.3 h ago (75/75 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2619934 | dsdv_slice_c1x_C__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7081 last 0.7081 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2857651 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7799 last 0.7799 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2676397 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.752 last 0.7649 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2943762 | svc_lo_dsdv_svc_rs__t2 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1534791-0-check | ot-rb-1534791-0-check | check | 1.1 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ot-rb-3116078-0-check | ot-rb-3116078-0-check | check | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3216615-0-check | ot-rb-3216615-0-check | check | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | short | 1.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1624616-11121 | 1624616 | deck | 1.0 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1970182-19601 | 1970182 | gds | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1972027-27440 | 1972027 | gds | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2414670-7755 | 2414670 | short | 0.5 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2664781-27384 | 2664781 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 2.8 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 2.8 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-2862195-19099 | 2862195 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 2.7 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 2.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3075058-1161 | 3075058 | plan2 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3096744-15316 | 3096744 | rr | 0.1 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3184414-9912 | 3184414 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3241869-18060 | 3241869 | r1.cdrc | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3258785-13418 | 3258785 | rr | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3266035-24591 | 3266035 | core | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3267747-176 | 3267747 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-972688-2600 | 972688 | md2 | 3.7 |  | NO-DATA: empty log |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | postcts_gate_FF | 8.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 8.4 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | hat_gate_before_TT | 8.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2660076 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2664714 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.8 | last meaningful line 0.8 h ago (1479/1479 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 5.1 | last meaningful line 0.2 h ago (1904/1904 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (3458/3458 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 1.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | deck | 1.1 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 3.2 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-2454917-16746 | 2454917 | deck | 0.4 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2578587-20164 | 2578587 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-2743809-12990 | 2743809 | short | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-490860-440 | 490860 | route | 2.0 | last meaningful line 0.1 h ago (447/447 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 1.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 1.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 1.8 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t5-1234735-1364501 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | 5_2_route | 0.2 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (561/577 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | merged_gds_drc | 13.4 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 12.9 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 7.1 | drt_violations best 13479 last 13479 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.2 | overflow best 0.6101 last 0.8193 rows 243 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 0.3 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 59.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1312509-18064 | 1312509 | deck | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1326552-11892 | 1326552 | short_new | 3.3 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-1523647-16149 | 1523647 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-155871-26636 | 155871 | deck | 1.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-1561033-28695 | 1561033 | obs | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1569198-25269 | 1569198 | obs | 0.1 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 1.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-793501-4226 | 793501 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_1322416_short_552db02007 | so_1322416_short_552db02007 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | kit_views | 15.9 |  | NO-DATA: empty log |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 26.2 | last meaningful line 0.4 h ago (74/74 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3039881-14876 | 3039881 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_955882_short_c27381a8e8 | so_955882_short_c27381a8e8 | kit_views | 1.7 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-3210087 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-gunit__t1-2997641 | gunit__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_2_tapbal_grt | 3.7 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2912959 | svc_hi_dsdv_svc_rs__t6 | reg_fanout | 0.3 |  | NO-DATA: empty log |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (537/537 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 157.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 5.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 1.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | beol_in | 1.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2680942-21739 | 2680942 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 3.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 2.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 2.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 2.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | s81col-c3-pv8995e794-1885270-scan4 | s81col-c3-pv8995e794-1885270-scan4 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 13.9 | last meaningful line 0.1 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 6.9 | last meaningful line 2.3 h ago (13/13 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 8.4 | drt_violations best 738 last 1174 rows 18 | before-window best 185159, window best 738 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 11.9 | last meaningful line 9.8 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 9.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 8.9 | last meaningful line 8.8 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 8.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 11.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-1092676 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | tt_setup_repair | 3.9 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
