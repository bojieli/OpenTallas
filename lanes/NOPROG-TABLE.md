# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 89, 'NO-DATA': 22, 'KEEP': 3, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 49.7 | last meaningful line 24.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.9 | drt_violations best 3912 last 13238 rows 18 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 o | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (2117/2117 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1408460-454 | 1408460 | short | 1.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 6.7 | last meaningful line 3.5 h ago (23/23 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 2.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 0.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3452153-4260 | 3452153 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3629794-9927 | 3629794 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 7.0 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 3.9 | overflow best 0.7388 last 0.7388 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 157.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 2.8 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 2.0 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 0.9 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-588186-11870 | 588186 | short | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 3.5 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 8.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 3.5 | overflow best 0.0997 last 0.0997 rows 41 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2637217 | kv3_pv_v1n | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 5.6 | last meaningful line 1.0 h ago (1737/1738 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 156.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1281187-2-check_digest | ot-rb-1281187-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-2620945-1-check_digest | ot-rb-2620945-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-2714549-0-check | ot-rb-2714549-0-check | check | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-2758581-0-check | ot-rb-2758581-0-check | check | 0.0 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-2252422-31872 | 2252422 | short | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2613749-23140 | 2613749 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 3.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2686512-27437 | 2686512 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2781109-13893 | 2781109 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 3.8 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 3.9 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2619934 | dsdv_slice_c1x_C__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7974 last 0.7974 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2676397 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9762 last 0.9762 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | ot-rb-1534791-0-check | ot-rb-1534791-0-check | check | 0.8 | last meaningful line 0.2 h ago (320/320 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-2679566-1-check_digest | ot-rb-2679566-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-2698199-0-check | ot-rb-2698199-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2763170-0-check | ot-rb-2763170-0-check | check | 0.1 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2809970-0-check | ot-rb-2809970-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | short | 0.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1624616-11121 | 1624616 | deck | 0.8 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1970182-19601 | 1970182 | gds | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1972027-27440 | 1972027 | gds | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2414670-7755 | 2414670 | short | 0.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2513811-30997 | 2513811 | r1.cdrc | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2516171-6728 | 2516171 | det | 0.2 | last meaningful line 0.2 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2664781-27384 | 2664781 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2701275-7097 | 2701275 | r1.cdrc | 0.1 | last meaningful line 0.1 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 2.6 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-2789059-2712 | 2789059 | rr | 0.0 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2808929-8564 | 2808929 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2828144-4326 | 2828144 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2837445-4778 | 2837445 | core | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 2.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-2845788-26770 | 2845788 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 2.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 2.5 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | shorts | 3.5 |  | NO-DATA: empty log |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | hat_gate_after_TT | 8.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | tt_setup_measure_grt | 8.2 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | tt_setup_repair_grt | 8.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.6 | last meaningful line 0.5 h ago (1479/1479 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.9 | repair_Remaining best 325206 last 325206 rows 1495 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (3453/3453 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1524143-17145 | 1524143 | deck | 0.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | deck | 0.9 | last meaningful line 0.5 h ago (670/670 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 3.0 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2399187-20739 | 2399187 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2454917-16746 | 2454917 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-2578587-20164 | 2578587 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-490860-440 | 490860 | route | 1.7 | last meaningful line 0.1 h ago (441/441 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-515865-16931 | 515865 | short | 1.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-531366-1720 | 531366 | short | 1.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-660302-29320 | 660302 | obs | 1.6 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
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
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | kit_views | 15.6 |  | NO-DATA: empty log |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | generate_abstract | 25.9 | last meaningful line 0.2 h ago (74/74 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-2695613-30506 | 2695613 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_955882_short_c27381a8e8 | so_955882_short_c27381a8e8 | kit_views | 1.4 |  | NO-DATA: empty log |  |
| intel3 | dpkit-gunit__t1-2997641 | gunit__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_2_tapbal_grt | 3.4 | last meaningful line 0.1 h ago (71/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | tt_setup_repair | 3.6 | repair_Remaining best 274307 last 274307 rows 213 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2912959 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 157.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 5.1 | last meaningful line 0.7 h ago (46/46 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 1.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | chk_new | 1.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2680942-21739 | 2680942 | short | 0.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 2.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 2.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 2.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 1.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2440010-25513 | 2440010 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2441908-7711 | 2441908 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 13.6 | last meaningful line 2.8 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 8.1 | drt_violations best 769 last 769 rows 16 | before-window best 185159, window best 769 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 11.6 | last meaningful line 9.5 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 8.6 | last meaningful line 8.5 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 10.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
