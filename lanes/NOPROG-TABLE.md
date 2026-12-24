# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 20:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 104, 'NO-DATA': 30, 'KEEP': 3, 'PROGRESS': 13, 'END-EARLY': 1}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-kv3_hub_Wo-3172375 | kv3_hub_Wo | 5_2_route | 9.2 | drt_violations best 3222 last 3222 rows 6 | before-window best 104493, window best 3222 | R5 iteration 5 report: 3026 of | DRT-BOX-STALL: iteration 5 report: 3026 of 3222 markers inside one 100 um box at x-50 y650 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1995788 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 17.3 | grt rounds 11 overflow 5:2767 -> 6:2677 -> 7:2594 -> 8:2548 -> 9:2176 -> 10:1995 | GRT-LABEL: DESIGN-FAIL: overflow 1995 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2355955 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 7.6 | last meaningful line 1.3 h ago (59/59 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-glue-445322 | glue | 3_3_place_gp | 0.8 | overflow best 0.2012 last 0.2012 rows 72 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1300616 | svc_hi_dsdv_svc_rs__t6_rs | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | hardcore_bhaskara | hardcore_bhaskara | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2748208-3-check_gaps | ot-rb-2748208-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1289108-17811 | 1289108 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1761543-5656 | 1761543 | macros_only_2 | 2.7 | last meaningful line 0.0 h ago (803/803 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-574070-29625 | 574070 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-849039 | s2eco-dp_kv3_pv_v4n | - | 5.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-sc1_eco_eco-2512542 | s2eco-sc1_eco_eco | route | 2.1 | last meaningful line 0.1 h ago (519/519 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | seamrev_2d3c8baa71 | seamrev_2d3c8baa71 | check | 0.2 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_3c0ecfd78c | seamrev_3c0ecfd78c | check | 0.4 | last meaningful line 0.4 h ago (154/154 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_61be5aa91a | seamrev_61be5aa91a | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_ec19c79e1a | seamrev_ec19c79e1a | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1319293_ff_70382 | so_1319293_ff_70382 | sta | 0.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1319293_tt_70382 | so_1319293_tt_70382 | sta | 0.1 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 9.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 9.9 |  | NO-DATA: no log found |  |
| epyc10 | so_448435_ff_6219 | so_448435_ff_6219 | sta | 0.8 | last meaningful line 0.1 h ago (1330/1330 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_448435_tt_6219 | so_448435_tt_6219 | sta | 0.8 | last meaningful line 0.1 h ago (1349/1349 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_518617_ff_31468 | so_518617_ff_31468 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_518617_tt_31468 | so_518617_tt_31468 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 49.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_phy_bridge__8_12-3520233-ins | s2eco-dp_phy_bridge__8_12-3520233-ins | s2close.queue | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_3475316_short_7896ec9040 | so_3475316_short_7896ec9040 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_4144134_pg_20951 | so_4144134_pg_20951 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-glue-3098567 | glue | generate_abstract | 4.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl19bb38ef-2605928 | slw_su_c | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-776839-16204 | 776839 | deck_pin | 3.6 | last meaningful line 3.5 h ago (1/1 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-772550 | s2eco-dp_kv3_io_ft | s2close.queue | 1.0 | last meaningful line 1.0 h ago (22/22 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_c_eco-651666 | s2eco-sle_su_c_eco | route | 3.0 | last meaningful line 0.2 h ago (546/546 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | seamrev_1af6831a8f | seamrev_1af6831a8f | check | 0.3 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_1931687_pg_79560 | so_1931687_pg_79560 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2000141_ff_21745 | so_2000141_ff_21745 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2000141_tt_21745 | so_2000141_tt_21745 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2536868_short_5338e98bb9 | so_2536868_short_5338e98bb9 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-1536641 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 8.6 | overflow best 0.1982 last 0.2488 rows 942 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 9.8 | last meaningful line 3.3 h ago (59/59 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1118294 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.9 | overflow best 0.2867 last 0.3145 rows 227 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1168773 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.9 | overflow best 0.2858 last 0.3041 rows 251 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-glue-2611313 | glue | 6_report | 2.8 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3893980 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-5334 | kv3_pv_v3 | 3_3_place_gp | 1.7 | overflow best 0.2603 last 0.2603 rows 36 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 34.3 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 1.6 | last meaningful line 0.3 h ago (738/739 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ot-rb-2122510-0-check | ot-rb-2122510-0-check | check | 0.4 | last meaningful line 0.0 h ago (6007/6007 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2230058-31476 | 2230058 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2631060-20540 | 2631060 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2803216-211 | 2803216 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-cc_eco3-300814 | s2eco-cc_eco3 | route | 1.5 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-sle_su_l1__cl5ea486db-3860726 | s2eco-sle_su_l1 | route | 1.8 | last meaningful line 0.1 h ago (673/673 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | seamrev_6a5c20489f | seamrev_6a5c20489f | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2202695_ff_98009 | so_2202695_ff_98009 | sta | 0.3 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2202695_tt_98009 | so_2202695_tt_98009 | sta | 0.3 | last meaningful line 0.2 h ago (397/397 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q00_s2-3782125 | cbf_q00_s2 | 5_1_grt | 1.3 | last meaningful line 0.7 h ago (374/1396 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-460250 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.7 | last meaningful line 2.3 h ago (368/1389 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2666695 | dsdv_slice_c3x_C__t1 | 5_1_grt | 13.3 | last meaningful line 4.5 h ago (393/1412 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1891626 | kv3_pv_v1n | 3_4_place_resized | 6.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-543081 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.6 | last meaningful line 0.0 h ago (1120/1120 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-3678242 | phy_bridge__8_12 | 5_2_route | 5.4 | drt_violations best 2977 last 2977 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3359057 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (17726/17726 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 0.3 | last meaningful line 0.0 h ago (621/621 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-3996212-2-check_digest | ot-rb-3996212-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-523948-0-check | ot-rb-523948-0-check | check | 0.4 | last meaningful line 0.0 h ago (8091/8091 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3588779-19376 | 3588779 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-fc_eco3-3474315 | s2eco-fc_eco3 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-slw_su_l1__cla2a78701-4178299 | s2eco-slw_su_l1 | route | 0.8 | last meaningful line 0.0 h ago (478/478 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | seamrev_713c317b13 | seamrev_713c317b13 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_b622076049 | seamrev_b622076049 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_186111_pg_66841 | so_186111_pg_66841 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3587671 | kv3_hub_Eo | 3_5_place_dp | 4.4 | last meaningful line 0.3 h ago (146/146 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-1906592-0-check | ot-rb-1906592-0-check | check | 1.9 | last meaningful line 0.4 h ago (21427/21427 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | ot-rb-2600504-0-check | ot-rb-2600504-0-check | check | 1.7 | last meaningful line 0.4 h ago (15365/15365 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | ot-rb-2948109-0-check | ot-rb-2948109-0-check | check | 1.6 | last meaningful line 0.0 h ago (6256/6256 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-1023273-4055 | 1023273 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-1070713-4188 | 1070713 | check | 0.8 | last meaningful line 0.8 h ago (126/126 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1269957-19062 | 1269957 | check | 0.8 | last meaningful line 0.8 h ago (168/168 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1583429-21083 | 1583429 | drc_truth | 0.7 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1606218-21067 | 1606218 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2156078-24490 | 2156078 | drc_truth | 0.5 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2623770-27033 | 2623770 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2633311-9134 | 2633311 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2750139-26206 | 2750139 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3069026-14960 | 3069026 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3077208-31023 | 3077208 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3200529-13004 | 3200529 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3238534-11696 | 3238534 | otdg2 | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-326684-5351 | 326684 | def | 1.1 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3325611-23605 | 3325611 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3447271-15633 | 3447271 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3682836-31892 | 3682836 | deck_pin | 5.6 | last meaningful line 5.5 h ago (1/1 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | otc-406958-15280 | 406958 | macros_only.clip | 1.0 |  | NO-DATA: empty log |  |
| intel2 | otc-431956-4673 | 431956 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-927252-27631 | 927252 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-932237-3997 | 932237 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 0.8 | last meaningful line 0.2 h ago (200/200 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_1886090_ff_70451 | so_1886090_ff_70451 | sta | 0.6 | last meaningful line 0.0 h ago (702/702 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_1886090_tt_70451 | so_1886090_tt_70451 | sta | 0.6 | last meaningful line 0.1 h ago (718/718 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2108148_short_1b25be8d6c | so_2108148_short_1b25be8d6c | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_344758_ff_64248 | so_344758_ff_64248 | sta | 1.1 | last meaningful line 0.0 h ago (2609/2609 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_344758_tt_64248 | so_344758_tt_64248 | sta | 1.1 | last meaningful line 0.0 h ago (2617/2617 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_406555_ff_80153 | so_406555_ff_80153 | sta | 1.0 | last meaningful line 0.2 h ago (2920/2920 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_406555_tt_80153 | so_406555_tt_80153 | sta | 1.0 | last meaningful line 0.2 h ago (3508/3508 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_478619_ff_65905 | so_478619_ff_65905 | sta | 1.0 | last meaningful line 0.3 h ago (794/794 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_478619_tt_65905 | so_478619_tt_65905 | sta | 1.0 | last meaningful line 0.3 h ago (806/806 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (379/1396 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 49.4 |  | NO-DATA: no log found |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | 5_1_grt | 6.9 | last meaningful line 4.8 h ago (418/1431 lines) | YOUNG: evidence 6.9 h < 7.5 h |  |
| intel3 | ot-rb-113412-2-check | ot-rb-113412-2-check | check | 0.5 | last meaningful line 0.0 h ago (432419/432419 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | ot-rb-1249644-0-check | ot-rb-1249644-0-check | check | 1.0 | last meaningful line 0.5 h ago (16498/16498 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | ot-rb-1896228-0-check | ot-rb-1896228-0-check | check | 0.6 | last meaningful line 0.0 h ago (3085/3085 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 0.6 | last meaningful line 0.1 h ago (11185/11185 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | ot-rb-4113416-0-check | ot-rb-4113416-0-check | check | 1.8 | last meaningful line 0.2 h ago (217028/217028 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | ot-rb-909484-0-check | ot-rb-909484-0-check | check | 1.2 | last meaningful line 0.2 h ago (333473/333473 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-2661029-2820 | 2661029 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2807928-4429 | 2807928 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-612903-25873 | 612903 | dt | 1.4 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-970081-30614 | 970081 | merged_5 | 4.4 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | prd-s2eco-c79_eco3-629485 | s2eco-c79_eco3 | route | 1.3 | last meaningful line 0.2 h ago (425/425 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | prd-s2eco-pvdf_eco3-130512 | s2eco-pvdf_eco3 | route | 1.7 | last meaningful line 0.2 h ago (431/431 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031-ins | s2eco-sle_su_c_ecoC-2718031-ins | drv | 0.1 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-682059 | s2eco-sle_su_l0 | route | 1.3 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1611433 | s2eco-slw_su_l0 | route | 0.7 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_0c9eead47e | seamrev_0c9eead47e | check | 0.1 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_9df1bf02bb | seamrev_9df1bf02bb | - | 0.8 |  | NO-DATA: no log found |  |
| intel3 | so_1026730_ff_13316 | so_1026730_ff_13316 | so_i3 | 1.1 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1026730_tt_13316 | so_1026730_tt_13316 | so_i3 | 1.1 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1296802_short_bf514065d8 | so_1296802_short_bf514065d8 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | check | 0.6 | last meaningful line 0.1 h ago (11185/11185 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | check | 0.6 | last meaningful line 0.1 h ago (11185/11185 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_276835_short_666e79b70e | so_276835_short_666e79b70e | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_4176682_short_c0c3f6b522 | so_4176682_short_c0c3f6b522 | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_964883_ff_47115 | so_964883_ff_47115 | sta | 1.2 | last meaningful line 0.1 h ago (2610/2610 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | so_964883_tt_47115 | so_964883_tt_47115 | sta | 1.2 | last meaningful line 0.1 h ago (2617/2617 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-275126 | s2eco-dp_col_h10_r0_p4__t1 | k3_clk_d | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-4068086 | s2eco-dp_col_h9_r0_p3__t1 | k3_clk_d | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_565398_short_c8675f6787 | so_565398_short_c8675f6787 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.5 | last meaningful line 0.0 h ago (1008/1008 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 15.5 | last meaningful line 8.8 h ago (1485/2496 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 16.1 | last meaningful line 8.8 h ago (1502/2517 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | otrun_rr | 6.9 | last meaningful line 0.5 h ago (3648/3649 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 18.4 | drt_violations best 173647 last 173647 rows 1 | before-window best 173647, window best 173647 | PROGRESS: drt_violations: active iteration at 112440 < best completed total 173647 (in-ite |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | 5_2_route | 18.7 | drt_violations best 12268 last 12268 rows 3 | before-window best 131797, window best 12268 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-4005155 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 9.7 | overflow best 0.1973 last 0.2795 rows 705 | before-window best 0.4885, window best 0.1973 | PROGRESS: overflow improved 59.6 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3956230 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 9.8 | overflow best 0.1977 last 0.3278 rows 1024 | before-window best 0.5872, window best 0.1977 | PROGRESS: overflow improved 66.3 % in window |  |
| epyc8 | dpkit-kv3_hgi_v8-1301757 | kv3_hgi_v8 | 5_2_route | 8.8 | drt_violations best 45 last 47 rows 52 | before-window best 339788, window best 45 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-511996 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 17.2 | last meaningful line 13.0 h ago (1493/2512 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 14.0 | last meaningful line 4.8 h ago (11/11 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | otrun_grtw | 18.0 | last meaningful line 1.5 h ago (2863/2864 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-pvso_t2a | m11hi-nr34-pvso_t2a | otrun_rr | 9.0 | last meaningful line 1.8 h ago (1474/1475 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-hd_lep0N-656192 | hd_lep0N | 5_2_route | 18.6 | drt_violations best 6 last 6 rows 56 | before-window best 6, window best 6 | END-EARLY: flat low plateau at 6 violations: would end early (report mode) |  |
