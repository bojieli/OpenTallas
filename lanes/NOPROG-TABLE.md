# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 2, 'YOUNG': 121, 'NO-DATA': 33, 'KEEP': 12, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 20.5 | last meaningful line 20.2 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 20.5 | last meaningful line 20.2 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 77.1 | last meaningful line 28.8 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 16.1 | drt_violations best 2446 last 2446 rows 8 | before-window best 238878, window best 2446 | R5 iteration 5 report: 3386 of | DRT-BOX-STALL: iteration 5 report: 3386 of 3550 markers inside one 100 um box at x450 y300 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-3598862 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 35.2 | drt_violations best 1652 last 3972 rows 21 | before-window best 1711, window best 1652 | R5 iteration 20 report: 3960 of | DRT-BOX-STALL: iteration 20 report: 3960 of 3972 markers inside one 100 um box at x500 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 5.8 | drt_violations best 145102 last 145102 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (1420/1420 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 63.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1730983-0-check | ot-rb-1730983-0-check | check | 1.0 | last meaningful line 0.1 h ago (11302/11302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | ot-rb-2157806-0-check | ot-rb-2157806-0-check | check | 0.7 | last meaningful line 0.2 h ago (15362/15362 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2056112-24354 | 2056112 | route | 0.8 | last meaningful line 0.1 h ago (408/408 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2360283-30943 | 2360283 | route | 0.6 | last meaningful line 0.1 h ago (374/374 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-2844981-6364 | 2844981 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3325985-31670 | 3325985 | wires | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbx_q10__cl89936551-3417603 | s2eco-dp_cbx_q10 | route | 2.2 | last meaningful line 0.1 h ago (495/495 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3821398 | s2eco-dp_kv3_pc | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 12.4 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_10127c4de9 | seamrev_10127c4de9 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | seamrev_6ee08d5937 | seamrev_6ee08d5937 | check | 0.1 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_bef5379c84 | seamrev_bef5379c84 | check | 0.3 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_c2d3e36829 | seamrev_c2d3e36829 | regrid2 | 0.8 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | seamrev_c7325111ec | seamrev_c7325111ec | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_f5349796e3 | seamrev_f5349796e3 | check | 0.6 | last meaningful line 0.5 h ago (123/123 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_2003275_ff_31588 | so_2003275_ff_31588 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2003275_tt_31588 | so_2003275_tt_31588 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2498312_pg_38229 | so_2498312_pg_38229 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2647765_ff_51169 | so_2647765_ff_51169 | sta | 0.4 | last meaningful line 0.0 h ago (2261/2261 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_2647765_tt_51169 | so_2647765_tt_51169 | sta | 0.4 | last meaningful line 0.0 h ago (2272/2272 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 6.5 | last meaningful line 2.0 h ago (61/61 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.6 | last meaningful line 2.0 h ago (72/72 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 3_3_place_gp | 3.9 | overflow best 0.5274 last 0.5408 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-2426608 | sle_su_l0 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.8 | last meaningful line 5.0 h ago (71/71 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 7.8 | last meaningful line 0.5 h ago (418/422 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 16.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1105503-1762 | 1105503 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2464237-23647 | 2464237 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-2777511 | s2eco-slw_su_l0 | route | 2.1 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-1461147 | s2eco-slw_su_l0 | route | 0.5 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | seamrev_1db30d8a3c | seamrev_1db30d8a3c | regrid2 | 1.0 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | seamrev_3ac71d75d3 | seamrev_3ac71d75d3 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_4a39ece55d | seamrev_4a39ece55d | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | seamrev_58f7fa0679 | seamrev_58f7fa0679 | check | 0.4 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | seamrev_5a4849fee7 | seamrev_5a4849fee7 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_5d8dc654e9 | seamrev_5d8dc654e9 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | seamrev_65d85dac0e | seamrev_65d85dac0e | check | 0.1 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_6ef45ffebe | seamrev_6ef45ffebe | check | 0.9 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | seamrev_d9828b208e | seamrev_d9828b208e | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_f4bb5725f5 | seamrev_f4bb5725f5 | check | 0.9 | last meaningful line 0.8 h ago (118/118 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_1654818_short_9d13c03eed | so_1654818_short_9d13c03eed | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1887648_ff_62160 | so_1887648_ff_62160 | sta | 0.5 | last meaningful line 0.0 h ago (2519/2519 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_206472_pg_6106 | so_206472_pg_6106 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | selrange | 0.5 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-hd_lep0N-1439670 | hd_lep0N | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (349/1368 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 9.4 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-2791723 | slw_su_l0 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 15.5 |  | NO-DATA: no log found |  |
| epyc14 | modest_herschel | modest_herschel | z11 | 0.4 | last meaningful line 0.0 h ago (5999/5999 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1688528-4562 | 1688528 | route | 5.9 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | otc-1716014-23531 | 1716014 | route | 5.8 | last meaningful line 0.1 h ago (475/475 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | otc-1999494-2840 | 1999494 | route | 0.7 | last meaningful line 0.0 h ago (434/434 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2250395-13535 | 2250395 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2481214-5315 | 2481214 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2555723-2294 | 2555723 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2699725-4677 | 2699725 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2722267-19727 | 2722267 | abs | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2738782-5638 | 2738782 | base.drc | 0.1 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2813304-22974 | 2813304 | base.drc | 0.1 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2842758-9223 | 2842758 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-sle_su_l1__cl5ea486db-1913125 | s2eco-sle_su_l1 | route | 0.7 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_6ae8630d92 | seamrev_6ae8630d92 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_87c7c9f2f6 | seamrev_87c7c9f2f6 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_a97d3eaec6 | seamrev_a97d3eaec6 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_ba27bc45c8 | seamrev_ba27bc45c8 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_c4fd0f7337 | seamrev_c4fd0f7337 | check | 0.0 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_dec4f25a63 | seamrev_dec4f25a63 | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1313343_ff_60760 | so_1313343_ff_60760 | sta | 1.4 | last meaningful line -0.0 h ago (75519/75519 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_1313343_tt_60760 | so_1313343_tt_60760 | sta | 1.4 | last meaningful line -0.0 h ago (44630/44630 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_1687059_short_ab7b162bc7 | so_1687059_short_ab7b162bc7 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2258024_pg_48483 | so_2258024_pg_48483 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2494541_ff_92238 | so_2494541_ff_92238 | sta | 0.3 | last meaningful line -0.0 h ago (12523/12523 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2494541_tt_92238 | so_2494541_tt_92238 | sta | 0.3 | last meaningful line -0.0 h ago (44738/44738 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | angry_joliot | angry_joliot | z9 | 0.6 | last meaningful line 0.1 h ago (6003/6003 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | busy_khorana | busy_khorana | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | competent_ptolemy | competent_ptolemy | normal | 0.8 | last meaningful line 0.0 h ago (6007/6007 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1104881 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | epic_boyd | epic_boyd | normal | 0.8 | last meaningful line 0.1 h ago (6005/6005 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | m11hi-nr34-rs_t6 | m11hi-nr34-rs_t6 | otrun | 0.6 | last meaningful line 0.3 h ago (161/161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1453030-25240 | 1453030 | parent | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1577548-16389 | 1577548 | route | 5.9 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1587127-18452 | 1587127 | route | 5.9 | last meaningful line 0.2 h ago (480/480 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 5.8 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | otc-896567-26344 | 896567 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | pipe_runs_t1_4 | pipe_runs_t1_4 | drt | 0.5 | last meaningful line 0.1 h ago (438/438 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | pipe_runs_t4_1_r2 | pipe_runs_t4_1_r2 | drt2 | 0.2 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_l0__cl7a55c676-2589544 | s2eco-sle_su_l0 | route | 5.3 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-slw_su_l0__cl1e5219ea-2599966 | s2eco-slw_su_l0 | route | 5.3 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | tiles_DIE-S81_tiles_a5b_r03_03_t5_5 | tiles_DIE-S81_tiles_a5b_r03_03_t5_5 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_DIE-S81_tiles_a5b_r03_03_t5_6 | tiles_DIE-S81_tiles_a5b_r03_03_t5_6 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_DIE-S81_tiles_a5b_r03_03_t5_7 | tiles_DIE-S81_tiles_a5b_r03_03_t5_7 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-3212029 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (17437/17437 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3807197-0-check | ot-rb-3807197-0-check | check | 0.1 | last meaningful line 0.0 h ago (5983/5983 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3824649-0-check | ot-rb-3824649-0-check | check | 0.1 | last meaningful line 0.0 h ago (5876/5876 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3350101-48 | 3350101 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-840432 | s2eco-dp_cbf_q01_s2 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_67ccd1af67 | seamrev_67ccd1af67 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | wizardly_hoover | wizardly_hoover | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.4 | last meaningful line 1.3 h ago (367/1380 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | selrange | 2.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 5_1_grt | 7.2 | last meaningful line 0.3 h ago (386/390 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__4-481849 | phy_bridge__4 | 5_2_route | 0.7 | drt_violations best 5541 last 5541 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-phy_bridge__6-177420 | phy_bridge__6 | 5_2_route | 0.9 | drt_violations best 2 last 2 rows 4 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-445699 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.7 | repair_Viol best 4033 last 4033 rows 152 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | ot-rb-1564508-0-check | ot-rb-1564508-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-265132-1-check | ot-rb-265132-1-check | check | 0.2 | last meaningful line 0.0 h ago (10417/10417 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-398697-0-check | ot-rb-398697-0-check | check | 0.8 | last meaningful line 0.0 h ago (15364/15364 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1553413-25701 | 1553413 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1566432-62 | 1566432 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1567343-10471 | 1567343 | base.drc | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1573964-16470 | 1573964 | abs | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1585201-22408 | 1585201 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1591474-20155 | 1591474 | wdef | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-344537-31110 | 344537 | route | 6.0 | last meaningful line 0.2 h ago (556/556 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | otc-479720-26751 | 479720 | route | 5.9 | last meaningful line 0.2 h ago (472/472 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dn_cbn5cc-3611825 | s2eco-dn_cbn5cc | route | 1.1 | last meaningful line 0.2 h ago (427/427 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-575613 | s2eco-first_kv_leaf_t5 | route | 0.5 | last meaningful line 0.0 h ago (434/434 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | seamrev_3168aa18bb | seamrev_3168aa18bb | check | 0.1 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_51d41969f2 | seamrev_51d41969f2 | check | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_aa31ebdb6b | seamrev_aa31ebdb6b | check | 0.6 | last meaningful line 0.5 h ago (128/128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_b4e5047947 | seamrev_b4e5047947 | check | 0.9 | last meaningful line 0.8 h ago (136/136 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_1402705_ff_10639 | so_1402705_ff_10639 | sta | 0.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1402705_tt_10639 | so_1402705_tt_10639 | sta | 0.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t57-2476933 | ot_s81sl_leaf__t57 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2749498 | slw_su_l0 | 5_2_route | 2.8 | drt_violations best 34430 last 34430 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2667301 | slw_su_l0 | 5_2_route | 2.9 | drt_violations best 34056 last 34056 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t5-1692461 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 16.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1622134-32360 | 1622134 | route | 6.4 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| intel3 | otc-1917139-4950 | 1917139 | route | 6.2 | last meaningful line 0.0 h ago (477/477 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel3 | otc-2077726-22282 | 2077726 | route | 6.0 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | otc-2157240-23140 | 2157240 | route | 6.0 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | otc-2655671-32322 | 2655671 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2668692-27814 | 2668692 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-3054001-19287 | 3054001 | route | 2.6 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2312760 | s2eco-dp_kv3_pc_v1 | - | 2.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 25.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-varB_coll_s-1921388 | s2eco-varB_coll_s | route | 0.5 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | s81columns1221_ca574_eco | s81columns1221_ca574_eco | - | 8.4 |  | NO-DATA: no log found |  |
| intel3 | s81columns1221_ca911s9_eco | s81columns1221_ca911s9_eco | - | 1.3 |  | NO-DATA: no log found |  |
| intel3 | seamrev_568c4f25cc | seamrev_568c4f25cc | check | 0.7 | last meaningful line 0.7 h ago (118/118 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_5fba7a5bcf | seamrev_5fba7a5bcf | check | 0.3 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_92b46146dc | seamrev_92b46146dc | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | seamrev_e367ae4738 | seamrev_e367ae4738 | check | 0.4 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_1391318_tt_10860 | so_1391318_tt_10860 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1532921-29571 | 1532921 | deck_pin | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177 | s2eco-dp_col_h9_r1__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-2325387-ins | s2eco-dp_col_h9_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2329810_ff_70303 | so_2329810_ff_70303 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2329810_tt_70303 | so_2329810_tt_70303 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 8.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_953704_ff_6551 | so_953704_ff_6551 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_953704_tt_6551 | so_953704_tt_6551 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-pass2-col_h9_r1__t1__cl49d7a23e__pva2370bfd | s2eco-pass2-col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3779609 | s2eco-dp_col_h10_r0_p1__t1 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-49470 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | headlep0n_tapbal | headlep0n_tapbal | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 6.3 | last meaningful line 0.2 h ago (559/559 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 6.1 | last meaningful line 0.2 h ago (496/496 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 17.1 | drt_violations best 754 last 2818 rows 18 | before-window best 791, window best 754 | PROGRESS: drt_violations improved 4.7 % in window |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 6.5 | last meaningful line 0.2 h ago (477/477 lines) | PROGRESS: log still growing |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 75.4 | last meaningful line 0.0 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
