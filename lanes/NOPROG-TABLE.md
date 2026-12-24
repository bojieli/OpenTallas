# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 137, 'NO-DATA': 44, 'KEEP': 1, 'PROGRESS': 16, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-kv3_hub_Wo-3172375 | kv3_hub_Wo | 5_2_route | 9.5 | drt_violations best 2603 last 2603 rows 8 | before-window best 104493, window best 2603 | R5 iteration 5 report: 3026 of | DRT-BOX-STALL: iteration 5 report: 3026 of 3222 markers inside one 100 um box at x-50 y650 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-850830 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:3001 -> 10:2176 | GRT-LABEL: DESIGN-FAIL: overflow 2176 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2355955 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 7.8 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-glue-445322 | glue | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (293/293 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1300616 | svc_hi_dsdv_svc_rs__t6_rs | 2_2_floorplan_macro | 0.3 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1761543-5656 | 1761543 | merged_0 | 3.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-574070-29625 | 574070 | macros_only_0 | 0.9 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-849039 | s2eco-dp_kv3_pv_v4n | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-sc1_eco_eco-2512542 | s2eco-sc1_eco_eco | route | 2.4 | last meaningful line 0.1 h ago (565/565 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | seamrev_2d3c8baa71 | seamrev_2d3c8baa71 | check | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_974b0a43f3 | seamrev_974b0a43f3 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_e1753549c5 | seamrev_e1753549c5 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1319293_ff_70382 | so_1319293_ff_70382 | sta | 0.3 | last meaningful line 0.1 h ago (990/990 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1319293_tt_70382 | so_1319293_tt_70382 | sta | 0.3 | last meaningful line 0.1 h ago (997/997 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc10 | so_448435_ff_6219 | so_448435_ff_6219 | sta | 1.0 | last meaningful line 0.0 h ago (99623/99623 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_448435_tt_6219 | so_448435_tt_6219 | sta | 1.0 | last meaningful line -0.0 h ago (93033/93033 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_518617_ff_31468 | so_518617_ff_31468 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_518617_tt_31468 | so_518617_tt_31468 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 49.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-349982-0-check | ot-rb-349982-0-check | check | 0.0 | last meaningful line 0.0 h ago (20868/20868 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-109353-1191 | 109353 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-14395-21376 | 14395 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-150904-2859 | 150904 | check | 0.1 | last meaningful line 0.0 h ago (20868/20868 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-15106-3650 | 15106 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-16026-24982 | 16026 | run | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-226538-24641 | 226538 | route_binding.54dc3460bb4bc0ba.router | 0.1 | last meaningful line 0.1 h ago (754/754 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-232862-22948 | 232862 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-271964-25553 | 271964 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-311053-3842 | 311053 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-358431-4745 | 358431 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-367782-7179 | 367782 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_phy_bridge__8_12-3520233-ins | s2eco-dp_phy_bridge__8_12-3520233-ins | s2close.queue | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | seamrev_1e11f9c0cb | seamrev_1e11f9c0cb | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | seamrev_5672071265 | seamrev_5672071265 | check | 0.1 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_8584383792 | seamrev_8584383792 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | seamrev_8df666e825 | seamrev_8df666e825 | check | 0.1 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_a7000f15bb | seamrev_a7000f15bb | check | 0.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_aa144b1773 | seamrev_aa144b1773 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_f785905f83 | seamrev_f785905f83 | check | 0.1 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_f82f0a7b1e | seamrev_f82f0a7b1e | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_189447_ff_31436 | so_189447_ff_31436 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_189447_tt_31436 | so_189447_tt_31436 | sta | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_211532_ff_90629 | so_211532_ff_90629 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_211532_tt_90629 | so_211532_tt_90629 | sta | 0.1 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3275503 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.8 h ago (136/136 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | selrange | 2.1 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-3394555 | dsdv_slice_c1x_C__t5 | selrange | 2.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 5.7 | last meaningful line 0.5 h ago (429/430 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3143501 | dsdv_slice_kv512_C__t1 | 5_1_grt | 11.2 | last meaningful line 0.4 h ago (1765/1851 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3154427 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 11.2 | last meaningful line 5.5 h ago (71/71 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-3281971 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.5 h ago (146/146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.31 last 0.31 rows 42 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.0 | overflow best 0.3028 last 0.3269 rows 107 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-114402 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.0 | repair_Remaining best 230056 last 230056 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-114491 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.0 | overflow best 0.867 last 0.867 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-2646702 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 2.8 | repair_Remaining best 412002 last 412002 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2718278 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.0 | overflow best 0.6364 last 0.6364 rows 27 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-2543761 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.6356 last 0.6356 rows 33 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.3 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1583751 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.0 | overflow best 0.8073 last 0.8073 rows 18 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 49.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3315537-7325 | 3315537 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-646975-601 | 646975 | deck_pin | 4.9 | last meaningful line 4.7 h ago (1/1 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-pv88_eco3-3350671 | s2eco-pv88_eco3 | route | 2.0 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v2_eco-1136897 | s2eco-slw_sc_v2_eco | route | 4.4 | last meaningful line 0.2 h ago (580/580 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | s81dsdvlive-iqcont2 | s81dsdvlive-iqcont2 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_691fc3d985 | seamrev_691fc3d985 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_f785905f83 | seamrev_f785905f83 | check | 0.9 | last meaningful line 0.8 h ago (133/133 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | so_2148402_ff_68191 | so_2148402_ff_68191 | sta | 3.3 | last meaningful line 1.3 h ago (18981/18981 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | so_2148402_tt_68191 | so_2148402_tt_68191 | sta | 3.3 | last meaningful line 0.8 h ago (19956/19956 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | so_3595728_ff_71478 | so_3595728_ff_71478 | sta | 1.8 | last meaningful line 0.1 h ago (109414/109414 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_3595728_tt_71478 | so_3595728_tt_71478 | sta | 1.8 | last meaningful line 0.1 h ago (109434/109434 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_3999116_ff_54903 | so_3999116_ff_54903 | sta | 1.4 | last meaningful line 0.2 h ago (1679/1679 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_3999116_tt_54903 | so_3999116_tt_54903 | sta | 1.4 | last meaningful line 0.2 h ago (1688/1688 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_771931_ff_68494 | so_771931_ff_68494 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_771931_tt_68494 | so_771931_tt_68494 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 0.8 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl19bb38ef-2605928 | slw_su_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | loving_stonebraker | loving_stonebraker | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-2000141-0-digest | ot-rb-2000141-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-2973903-0-check | ot-rb-2973903-0-check | check | 0.1 | last meaningful line 0.0 h ago (120726/120726 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2679302-19960 | 2679302 | stage1 | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2983773-12932 | 2983773 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3063629-5314 | 3063629 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-776839-16204 | 776839 | deck_pin | 3.8 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-772550 | s2eco-dp_kv3_io_ft | s2close.queue | 1.3 | last meaningful line 1.3 h ago (22/22 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_c_eco-651666 | s2eco-sle_su_c_eco | route | 3.3 | last meaningful line 0.2 h ago (548/548 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | seamrev_19d15de340 | seamrev_19d15de340 | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2973715_ff_23181 | so_2973715_ff_23181 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2973715_tt_23181 | so_2973715_tt_23181 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3059993_ff_67676 | so_3059993_ff_67676 | sta | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3059993_tt_67676 | so_3059993_tt_67676 | sta | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-1536641 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 8.9 | overflow best 0.1982 last 0.3277 rows 956 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 10.0 | last meaningful line 3.5 h ago (59/59 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1118294 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.1 | overflow best 0.2867 last 0.4631 rows 261 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1168773 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.1 | overflow best 0.2858 last 0.4165 rows 289 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-glue-2611313 | glue | generate_abstract | 3.0 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3893980 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-5334 | kv3_pv_v3 | 3_4_place_resized | 1.9 | repair_Remaining best 192234 last 192234 rows 190 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 34.5 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 1.9 | last meaningful line 0.5 h ago (740/741 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | ot-rb-3170190-0-check | ot-rb-3170190-0-check | check | 0.0 | last meaningful line 0.0 h ago (5867/5867 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2631060-20540 | 2631060 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-2938925-9214 | 2938925 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2986613-30575 | 2986613 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3171541-14169 | 3171541 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3175783-18983 | 3175783 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-cc_eco3-300814 | s2eco-cc_eco3 | route | 1.8 | last meaningful line 0.1 h ago (439/439 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | seamrev_d3bb22ef27 | seamrev_d3bb22ef27 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2202695_ff_98009 | so_2202695_ff_98009 | sta | 0.6 | last meaningful line 0.1 h ago (767/767 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2202695_tt_98009 | so_2202695_tt_98009 | sta | 0.6 | last meaningful line 0.0 h ago (681/681 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3003980_ff_28051 | so_3003980_ff_28051 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3003980_tt_28051 | so_3003980_tt_28051 | sta | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3082304_short_933bba025f | so_3082304_short_933bba025f | generate_abstract | 0.1 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-460250 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.9 | last meaningful line 2.5 h ago (368/1389 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2666695 | dsdv_slice_c3x_C__t1 | 5_1_grt | 13.6 | last meaningful line 4.8 h ago (393/1412 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1891626 | kv3_pv_v1n | 3_4_place_resized | 7.0 | last meaningful line 0.1 h ago (624/624 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-543081 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.9 | last meaningful line 0.0 h ago (1145/1145 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-3678242 | phy_bridge__8_12 | 6_report | 5.7 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3359057 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 0.6 | last meaningful line 0.2 h ago (626/626 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | ot-rb-523948-0-check | ot-rb-523948-0-check | check | 0.6 | last meaningful line 0.1 h ago (8097/8097 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3588779-19376 | 3588779 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-fc_eco3-3474315 | s2eco-fc_eco3 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-slw_su_l1__cla2a78701-4178299 | s2eco-slw_su_l1 | route | 1.1 | last meaningful line 0.0 h ago (490/490 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | seamrev_713c317b13 | seamrev_713c317b13 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_186111_short_1c4c884634 | so_186111_short_1c4c884634 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3587671 | kv3_hub_Eo | 3_5_place_dp | 4.6 | last meaningful line 0.5 h ago (146/146 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | ot-rb-1906592-0-check | ot-rb-1906592-0-check | check | 2.1 | last meaningful line 0.2 h ago (21429/21429 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | ot-rb-2600504-0-check | ot-rb-2600504-0-check | check | 1.9 | last meaningful line 0.2 h ago (15367/15367 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | ot-rb-2948109-2-check_digest | ot-rb-2948109-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1023273-4055 | 1023273 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1269957-19062 | 1269957 | check | 1.0 | last meaningful line 1.0 h ago (168/168 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1606218-21067 | 1606218 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-2156078-24490 | 2156078 | drc_truth | 0.7 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-2623770-27033 | 2623770 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-2750139-26206 | 2750139 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-31442-9464 | 31442 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-326684-5351 | 326684 | def | 1.3 | last meaningful line 0.9 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-3682836-31892 | 3682836 | deck_pin | 5.9 | last meaningful line 5.8 h ago (1/1 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | otc-3766335-12312 | 3766335 | landing | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3879555-27044 | 3879555 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3991567-11461 | 3991567 | landing | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-406958-15280 | 406958 | macros_only_1 | 1.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-431956-4673 | 431956 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-927252-27631 | 927252 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | otc-932237-3997 | 932237 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 1.0 | last meaningful line 0.2 h ago (201/201 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_2108148_short_1b25be8d6c | so_2108148_short_1b25be8d6c | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_344758_ff_64248 | so_344758_ff_64248 | sta | 1.3 | last meaningful line 0.3 h ago (2609/2609 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_344758_tt_64248 | so_344758_tt_64248 | sta | 1.3 | last meaningful line 0.3 h ago (2617/2617 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_406555_ff_80153 | so_406555_ff_80153 | sta | 1.3 | last meaningful line 0.0 h ago (2926/2926 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_406555_tt_80153 | so_406555_tt_80153 | sta | 1.3 | last meaningful line 0.1 h ago (3514/3514 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_478619_ff_65905 | so_478619_ff_65905 | sta | 1.3 | last meaningful line -0.0 h ago (40101/40101 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_478619_tt_65905 | so_478619_tt_65905 | sta | 1.3 | last meaningful line 0.5 h ago (806/806 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_1_grt | 1.4 | last meaningful line 0.7 h ago (379/1400 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 49.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-113412-2-check | ot-rb-113412-2-check | check | 0.7 | last meaningful line 0.1 h ago (432425/432425 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | ot-rb-1249644-0-check | ot-rb-1249644-0-check | check | 1.3 | last meaningful line 0.0 h ago (16623/16623 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | ot-rb-1896228-0-check | ot-rb-1896228-0-check | check | 0.9 | last meaningful line 0.0 h ago (3093/3093 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 0.9 | last meaningful line 0.2 h ago (11186/11186 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | ot-rb-4113416-0-check | ot-rb-4113416-0-check | check | 2.1 | last meaningful line 0.4 h ago (217028/217028 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | ot-rb-909484-0-check | ot-rb-909484-0-check | check | 1.5 | last meaningful line 0.4 h ago (333473/333473 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-612903-25873 | 612903 | dt | 1.6 | last meaningful line 0.1 h ago (27/27 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-970081-30614 | 970081 | merged_7 | 4.6 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | prd-s2eco-c79_eco3-629485 | s2eco-c79_eco3 | route | 1.6 | last meaningful line 0.1 h ago (429/429 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | prd-s2eco-pvdf_eco3-130512 | s2eco-pvdf_eco3 | route | 1.9 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031-ins | s2eco-sle_su_c_ecoC-2718031-ins | drv | 0.3 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-682059 | s2eco-sle_su_l0 | route | 1.5 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1611433 | s2eco-slw_su_l0 | route | 1.0 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | seamrev_88dc97d9fb | seamrev_88dc97d9fb | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_9df1bf02bb | seamrev_9df1bf02bb | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | so_1026730_ff_13316 | so_1026730_ff_13316 | so_i3 | 1.4 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_1026730_tt_13316 | so_1026730_tt_13316 | so_i3 | 1.4 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | check | 0.8 | last meaningful line 0.2 h ago (11186/11186 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | check | 0.8 | last meaningful line 0.2 h ago (11186/11186 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_964883_ff_47115 | so_964883_ff_47115 | sta | 1.4 | last meaningful line 0.3 h ago (2610/2610 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_964883_tt_47115 | so_964883_tt_47115 | sta | 1.4 | last meaningful line 0.3 h ago (2617/2617 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_cldd_ff10 | so_cldd_ff10 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-275126 | s2eco-dp_col_h10_r0_p4__t1 | k3_clk_d | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.8 | last meaningful line 0.0 h ago (1038/1038 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 15.8 | last meaningful line 9.0 h ago (1485/2496 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 16.3 | last meaningful line 9.0 h ago (1502/2517 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | otrun_rr | 7.1 | last meaningful line 0.7 h ago (3648/3649 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-392359 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 9.6 | overflow best 0.2153 last 0.339 rows 1049 | before-window best 0.2907, window best 0.2153 | PROGRESS: overflow improved 25.9 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 20.3 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best 128310 | PROGRESS: drt_violations: active iteration at 92338 < best completed total 128310 (in-iter |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 18.7 | drt_violations best 173647 last 173647 rows 1 | before-window best 173647, window best 173647 | PROGRESS: drt_violations: active iteration at 112440 < best completed total 173647 (in-ite |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | 5_2_route | 19.0 | drt_violations best 11 last 11 rows 9 | before-window best 131797, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-4005155 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 10.0 | overflow best 0.1973 last 0.2773 rows 717 | before-window best 0.2185, window best 0.1973 | PROGRESS: overflow improved 9.7 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3956230 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 10.0 | overflow best 0.1977 last 0.3146 rows 1044 | before-window best 0.2704, window best 0.1977 | PROGRESS: overflow improved 26.9 % in window |  |
| epyc8 | dpkit-kv3_hgi_v8-1301757 | kv3_hgi_v8 | 5_2_route | 9.0 | drt_violations best 45 last 131 rows 58 | before-window best 339788, window best 45 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-511996 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 17.5 | last meaningful line 13.2 h ago (1493/2512 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 14.3 | last meaningful line 5.1 h ago (11/11 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | otrun_grtw | 18.3 | last meaningful line 1.8 h ago (2863/2864 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-pvso_t2a | m11hi-nr34-pvso_t2a | otrun_rr | 9.3 | last meaningful line 2.0 h ago (1474/1475 lines) | PROGRESS: log still growing |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | otrun_rr | 7.1 | last meaningful line 0.1 h ago (1442/1443 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-hd_lep0N-656192 | hd_lep0N | 5_2_route | 18.8 | drt_violations best 6 last 6 rows 56 | before-window best 6, window best 6 | END-EARLY: flat low plateau at 6 violations: would end early (report mode) |  |
