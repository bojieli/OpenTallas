# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 20:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 125, 'NO-DATA': 42, 'KEEP': 3, 'PROGRESS': 15, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-4005155 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 10.2 | overflow best 0.1973 last 0.2457 rows 735 | before-window best 0.1973, window best 0.2085 | NO-PROGRESS: overflow best 0.2085 vs 0.1973 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DSDV-DEAD decides;  |
| epyc9 | dpkit-kv3_hub_Wo-3172375 | kv3_hub_Wo | 5_2_route | 9.7 | drt_violations best 2414 last 2414 rows 9 | before-window best 104493, window best 2414 | R5 iteration 5 report: 3026 of | DRT-BOX-STALL: iteration 5 report: 3026 of 3222 markers inside one 100 um box at x-50 y650 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-850830 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 0.5 | grt rounds 2 overflow 5:3001 -> 10:2176 | GRT-LABEL: DESIGN-FAIL: overflow 2176 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2355955 | dsdv_slice_c1x_C__t9 | postplace_setup | 8.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-glue-445322 | glue | 3_5_place_dp | 1.3 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1761543-5656 | 1761543 | merged_0 | 3.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-574070-29625 | 574070 | macros_only_18 | 1.2 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-849039 | s2eco-dp_kv3_pv_v4n | - | 5.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-sc1_eco_eco-2512542 | s2eco-sc1_eco_eco | route | 2.6 | last meaningful line 0.1 h ago (569/569 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | so_1319293_pg_70382 | so_1319293_pg_70382 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 10.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 10.3 |  | NO-DATA: no log found |  |
| epyc10 | so_448435_short_9d9179322b | so_448435_short_9d9179322b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_518617_ff_31468 | so_518617_ff_31468 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | so_518617_tt_31468 | so_518617_tt_31468 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 49.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-349982-0-check | ot-rb-349982-0-check | check | 0.3 | last meaningful line 0.3 h ago (20868/20868 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-16026-24982 | 16026 | run | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-226538-24641 | 226538 | route_binding.54dc3460bb4bc0ba.router | 0.3 | last meaningful line 0.3 h ago (754/754 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-232862-22948 | 232862 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-358431-4745 | 358431 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-367782-7179 | 367782 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-463005-4655 | 463005 | regrid2 | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-611451-13705 | 611451 | regrid2 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-639412-1699 | 639412 | regrid2 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-640268-27803 | 640268 | w1 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-662544-20397 | 662544 | otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-677237-28719 | 677237 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-715376-7655 | 715376 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-715909-29987 | 715909 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-736755-17056 | 736755 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-736805-29376 | 736805 | parent | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_phy_bridge__8_12-3520233-ins | s2eco-dp_phy_bridge__8_12-3520233-ins | s2close.queue | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | seamrev_6dcc911986 | seamrev_6dcc911986 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | seamrev_a7000f15bb | seamrev_a7000f15bb | check | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | seamrev_d78a08cad1 | seamrev_d78a08cad1 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | seamrev_f785905f83 | seamrev_f785905f83 | check | 0.3 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_189447_ff_31436 | so_189447_ff_31436 | sta | 0.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_189447_tt_31436 | so_189447_tt_31436 | sta | 0.3 | last meaningful line 0.3 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_211532_ff_90629 | so_211532_ff_90629 | sta | 0.3 | last meaningful line -0.0 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_211532_tt_90629 | so_211532_tt_90629 | sta | 0.3 | last meaningful line -0.0 h ago (356/356 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_401186_ff_15092 | so_401186_ff_15092 | sta | 0.2 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_401186_tt_15092 | so_401186_tt_15092 | sta | 0.2 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_628345_ff_1704 | so_628345_ff_1704 | sta | 0.1 | last meaningful line -0.0 h ago (923/923 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_628345_tt_1704 | so_628345_tt_1704 | sta | 0.1 | last meaningful line 0.0 h ago (940/940 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3275503 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 1.0 h ago (136/136 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | selrange | 2.3 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-3394555 | dsdv_slice_c1x_C__t5 | selrange | 2.2 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 5.9 | last meaningful line 0.3 h ago (431/432 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3143501 | dsdv_slice_kv512_C__t1 | 5_1_grt | 11.5 | last meaningful line 0.6 h ago (1765/1947 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-3281971 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.7 h ago (146/146 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.3 | overflow best 0.7581 last 0.7581 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.3 | overflow best 0.2938 last 0.2938 rows 141 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-114402 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-114491 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.3 | overflow best 0.66 last 0.66 rows 30 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-2646702 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 3.0 | last meaningful line 0.0 h ago (495/495 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2718278 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.3 | overflow best 0.3448 last 0.3448 rows 37 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-2543761 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.1 | last meaningful line -0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.6 | last meaningful line 0.3 h ago (657/657 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1583751 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.2 | overflow best 0.747 last 0.747 rows 26 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 49.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-646975-601 | 646975 | shorts | 5.1 |  | NO-DATA: empty log |  |
| epyc14 | prd-s2eco-pv88_eco3-3350671 | s2eco-pv88_eco3 | route | 2.3 | last meaningful line 0.1 h ago (487/487 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v2_eco-1136897 | s2eco-slw_sc_v2_eco | route | 4.6 | last meaningful line 0.2 h ago (582/582 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | s81dsdvlive-iqcont2 | s81dsdvlive-iqcont2 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_691fc3d985 | seamrev_691fc3d985 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_f785905f83 | seamrev_f785905f83 | check | 1.1 | last meaningful line 1.0 h ago (133/133 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_2148402_ff_68191 | so_2148402_ff_68191 | sta | 3.6 | last meaningful line 1.5 h ago (18981/18981 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | so_2148402_tt_68191 | so_2148402_tt_68191 | sta | 3.6 | last meaningful line 1.0 h ago (19956/19956 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | so_3595728_ff_71478 | so_3595728_ff_71478 | sta | 2.0 | last meaningful line 0.3 h ago (109414/109414 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | so_3595728_tt_71478 | so_3595728_tt_71478 | sta | 2.0 | last meaningful line 0.3 h ago (109434/109434 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | so_3999116_ff_54903 | so_3999116_ff_54903 | sta | 1.6 | last meaningful line 0.3 h ago (1679/1679 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_3999116_tt_54903 | so_3999116_tt_54903 | sta | 1.6 | last meaningful line 0.3 h ago (1688/1688 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_771931_ff_68494 | so_771931_ff_68494 | sta | 0.3 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_771931_tt_68494 | so_771931_tt_68494 | sta | 0.3 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 1.0 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl19bb38ef-2605928 | slw_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-2000141-0-digest | ot-rb-2000141-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-2973903-0-check | ot-rb-2973903-0-check | check | 0.3 | last meaningful line 0.0 h ago (120875/120875 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2679302-19960 | 2679302 | stage1 | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2983773-12932 | 2983773 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3141850-16584 | 3141850 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-776839-16204 | 776839 | shorts | 4.1 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-772550 | s2eco-dp_kv3_io_ft | s2close.queue | 1.5 | last meaningful line 1.5 h ago (22/22 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_c_eco-651666 | s2eco-sle_su_c_eco | route | 3.5 | last meaningful line 0.2 h ago (550/550 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | seamrev_19d15de340 | seamrev_19d15de340 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2973715_ff_23181 | so_2973715_ff_23181 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2973715_tt_23181 | so_2973715_tt_23181 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_3059993_pg_67676 | so_3059993_pg_67676 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-1536641 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 9.1 | overflow best 0.1982 last 0.3189 rows 975 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 10.3 | last meaningful line 3.8 h ago (59/59 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1118294 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.4 | overflow best 0.2867 last 0.5109 rows 307 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1168773 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.4 | overflow best 0.2858 last 0.4201 rows 335 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-glue-2611313 | glue | stage1 | 3.3 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v8-1301757 | kv3_hgi_v8 | 5_3_fillcell | 9.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3893980 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.3 | last meaningful line 0.2 h ago (474/474 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-5334 | kv3_pv_v3 | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 34.8 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 2.1 | last meaningful line 0.8 h ago (740/741 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | ot-rb-3170190-0-check | ot-rb-3170190-0-check | check | 0.3 | last meaningful line 0.0 h ago (6001/6001 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2631060-20540 | 2631060 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-2938925-9214 | 2938925 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3209134-1535 | 3209134 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3480055-20188 | 3480055 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3545735-25064 | 3545735 | landing | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3630378-10037 | 3630378 | stage1 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-cc_eco3-300814 | s2eco-cc_eco3 | route | 2.0 | last meaningful line 0.1 h ago (485/485 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | seamrev_c59c0d7ced | seamrev_c59c0d7ced | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2202695_ff_98009 | so_2202695_ff_98009 | sta | 0.8 | last meaningful line 0.3 h ago (767/767 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_2202695_tt_98009 | so_2202695_tt_98009 | sta | 0.8 | last meaningful line 0.0 h ago (800/800 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_3003980_short_304bf9d5d4 | so_3003980_short_304bf9d5d4 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1891626 | kv3_pv_v1n | 3_4_place_resized | 7.3 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-543081 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.1 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-3678242 | phy_bridge__8_12 | generate_abstract | 5.9 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3359057 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (1311/1311 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 0.8 | last meaningful line 0.1 h ago (839/840 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3588779-19376 | 3588779 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_7742c18a0b | seamrev_7742c18a0b | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1245508_short_dc35db43dd | so_1245508_short_dc35db43dd | generate_abstract | 0.0 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1278298_ff_20766 | so_1278298_ff_20766 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1278298_tt_20766 | so_1278298_tt_20766 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | ap-ageom-kw-kv3-hub-Eo-dump-744450 | kv3-hub-Eo-dump | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-1906592-0-check | ot-rb-1906592-0-check | check | 2.4 | last meaningful line 0.2 h ago (21431/21431 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | ot-rb-2600504-0-check | ot-rb-2600504-0-check | check | 2.2 | last meaningful line 0.2 h ago (15369/15369 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | ot-rb-2948109-3-check_gaps | ot-rb-2948109-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1023273-4055 | 1023273 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1606218-21067 | 1606218 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2623770-27033 | 2623770 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2750139-26206 | 2750139 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-326684-5351 | 326684 | def | 1.6 | last meaningful line 1.1 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3682836-31892 | 3682836 | deck_pin | 6.1 | last meaningful line 6.0 h ago (1/1 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | otc-371561-23925 | 371561 | parent | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3991567-11461 | 3991567 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| intel2 | otc-406958-15280 | 406958 | macros_only_1 | 1.5 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-431956-4673 | 431956 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-685791-2272 | 685791 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-687011-8263 | 687011 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-692179-27930 | 692179 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-88359-25092 | 88359 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 1.3 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_344758_ff_64248 | so_344758_ff_64248 | sta | 1.6 | last meaningful line -0.0 h ago (31530/31530 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_344758_tt_64248 | so_344758_tt_64248 | sta | 1.6 | last meaningful line -0.0 h ago (45529/45529 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_406555_ff_80153 | so_406555_ff_80153 | sta | 1.5 | last meaningful line 0.3 h ago (2926/2926 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_406555_tt_80153 | so_406555_tt_80153 | sta | 1.5 | last meaningful line 0.3 h ago (3514/3514 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_478619_pg_65905 | so_478619_pg_65905 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1548/1554 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 49.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-113412-2-check | ot-rb-113412-2-check | check | 1.0 | last meaningful line 0.1 h ago (432567/432567 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | ot-rb-1249644-0-check | ot-rb-1249644-0-check | check | 1.5 | last meaningful line 0.1 h ago (16625/16625 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 1.1 | last meaningful line 0.0 h ago (11311/11311 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | ot-rb-4113416-0-check | ot-rb-4113416-0-check | check | 2.3 | last meaningful line 0.2 h ago (217030/217030 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | ot-rb-909484-0-check | ot-rb-909484-0-check | check | 1.7 | last meaningful line 0.1 h ago (333477/333477 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | otc-970081-30614 | 970081 | merged_7 | 4.9 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | prd-s2eco-c79_eco3-629485 | s2eco-c79_eco3 | route | 1.8 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | prd-s2eco-pvdf_eco3-130512 | s2eco-pvdf_eco3 | route | 2.2 | last meaningful line 0.2 h ago (437/437 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031-ins | s2eco-sle_su_c_ecoC-2718031-ins | drv | 0.6 | last meaningful line 0.5 h ago (35/35 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-682059 | s2eco-sle_su_l0 | route | 1.8 | last meaningful line 0.1 h ago (395/395 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1611433 | s2eco-slw_su_l0 | route | 1.2 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | seamrev_849d1ec1aa | seamrev_849d1ec1aa | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1026730_ff_13316 | so_1026730_ff_13316 | so_i3 | 1.6 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_1026730_tt_13316 | so_1026730_tt_13316 | so_i3 | 1.6 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | check | 1.1 | last meaningful line 0.0 h ago (11311/11311 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | check | 1.1 | last meaningful line 0.0 h ago (11311/11311 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_3553933_ff_42268 | so_3553933_ff_42268 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3553933_tt_42268 | so_3553933_tt_42268 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_964883_ff_47115 | so_964883_ff_47115 | sta | 1.7 | last meaningful line -0.0 h ago (102631/102631 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | so_964883_tt_47115 | so_964883_tt_47115 | sta | 1.7 | last meaningful line -0.0 h ago (109306/109306 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | so_cldd_ff10 | so_cldd_ff10 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-275126 | s2eco-dp_col_h10_r0_p4__t1 | k3_clk_d | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3233170_ff_34604 | so_3233170_ff_34604 | k3_clk_d | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3233170_tt_34604 | so_3233170_tt_34604 | k3_clk_d | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 16.0 | last meaningful line 0.0 h ago (1064/1064 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 16.0 | last meaningful line 9.3 h ago (1485/2496 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 16.6 | last meaningful line 9.3 h ago (1502/2517 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | otrun_rr | 7.4 | last meaningful line 0.5 h ago (3650/3651 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3154427 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 11.5 | last meaningful line 5.8 h ago (71/71 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-392359 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 9.9 | overflow best 0.2153 last 0.3199 rows 1081 | before-window best 0.2907, window best 0.2153 | PROGRESS: overflow improved 25.9 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 20.5 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best 128310 | PROGRESS: drt_violations: active iteration at 92338 < best completed total 128310 (in-iter |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 18.9 | drt_violations best 173647 last 173647 rows 1 | before-window best 173647, window best 173647 | PROGRESS: drt_violations: active iteration at 89546 < best completed total 173647 (in-iter |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | 5_2_route | 19.2 | drt_violations best 0 last 0 rows 11 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3956230 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 10.3 | overflow best 0.1977 last 0.3827 rows 1071 | before-window best 0.2591, window best 0.1977 | PROGRESS: overflow improved 23.7 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-511996 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 17.7 | last meaningful line 13.5 h ago (1493/2514 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 14.5 | last meaningful line 5.3 h ago (11/11 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | otrun_grtw | 18.5 | last meaningful line 2.0 h ago (2863/2864 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-pvso_t2a | m11hi-nr34-pvso_t2a | otrun_rr | 9.5 | last meaningful line 2.3 h ago (1474/1475 lines) | PROGRESS: log still growing |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | otrun_rr | 7.4 | last meaningful line 0.3 h ago (1442/1443 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-hd_lep0N-656192 | hd_lep0N | 5_2_route | 19.1 | drt_violations best 6 last 6 rows 56 | before-window best 6, window best - | END-EARLY: flat low plateau at 6 violations: would end early (report mode) |  |
