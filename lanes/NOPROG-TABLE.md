# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 18:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 2, 'YOUNG': 37, 'NO-DATA': 16, 'KEEP': 4, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 25.1 | drt_violations best 754 last 991 rows 22 | before-window best 754, window best 991 | NO-PROGRESS: drt_violations best 991 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 8.0 | drt_violations best 1867 last 1867 rows 16 | before-window best 30427, window best 1867 | R5 iteration 15 report: 1867 o | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 24.1 | drt_violations best 1662 last 1662 rows 16 | before-window best 1922, window best 1662 | R5 iteration 15 report: 1647 of | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 83.4 | last meaningful line 8.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.8 | grt rounds 13 overflow 7:7500 -> 8:10540 -> 9:8279 -> 10:7559 -> 11:6675 -> 12:5988 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.7 | grt rounds 14 overflow 8:7286 -> 9:5599 -> 10:4613 -> 11:4017 -> 12:3557 -> 13:3004 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 4.7 | last meaningful line 4.5 h ago (5/5 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 71.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-990603 | s2eco-dp_kv3_pc | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 20.4 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_pg_31035 | so_892249_pg_31035 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 5.3 | last meaningful line 3.0 h ago (359/363 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 11.9 | last meaningful line 0.1 h ago (514/516 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (326/327 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 24.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 4.0 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 3.9 | last meaningful line 0.2 h ago (472/472 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-494541-16828 | 494541 | route | 3.7 | last meaningful line 0.1 h ago (420/420 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 1.5 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | so_888256_tt_47406 | so_888256_tt_47406 | sta | 0.3 | last meaningful line 0.0 h ago (59682/59682 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_943484_ff_98443 | so_943484_ff_98443 | sta | 0.2 | last meaningful line 0.0 h ago (58498/58498 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_943484_tt_98443 | so_943484_tt_98443 | sta | 0.2 | last meaningful line 0.0 h ago (58522/58522 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_996824_ff_50899 | so_996824_ff_50899 | sta | 0.2 | last meaningful line 0.0 h ago (864/864 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_996824_tt_50899 | so_996824_tt_50899 | sta | 0.2 | last meaningful line 0.0 h ago (883/883 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 6.1 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 23.5 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_ad6e463408 | seamrev_ad6e463408 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (337/1348 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_3_place_gp | 0.9 | overflow best 0.084 last 0.1401 rows 429 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (1454/1511 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 4.6 | repair_Violations best 384 last 416 rows 151 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 6.1 | last meaningful line 1.9 h ago (1836/2843 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-3871716-3490 | 3871716 | abstract_exact | 1.0 | last meaningful line 0.9 h ago (11/11 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1111251-ins | s2eco-dp_kv3_io_ft_v1-1111251-ins | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_4fff7dd33d | seamrev_4fff7dd33d | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 9.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 3.7 | last meaningful line 0.1 h ago (473/473 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 3.6 | last meaningful line 0.1 h ago (558/558 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 3.4 | last meaningful line 0.1 h ago (565/565 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 3.1 | last meaningful line 0.1 h ago (586/586 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2582010_short_adffcef0cf | so_2582010_short_adffcef0cf | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 1.2 | last meaningful line 1.0 h ago (43/43 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.1 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.0 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.5 | last meaningful line 1.8 h ago (87/87 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | ot-rb-373620-0-check | ot-rb-373620-0-check | check | 0.4 | last meaningful line 0.0 h ago (4837/4837 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 0.6 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_1324e705ee | seamrev_1324e705ee | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.8 | last meaningful line 0.1 h ago (10962/10962 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 24.2 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 33.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 8.1 | last meaningful line 0.0 h ago (153/153 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 8.5 | drt_violations best 1362 last 1362 rows 4 | before-window best 197275, window best 1362 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.4 | last meaningful line 0.0 h ago (1127/1127 lines) | PROGRESS: log still growing |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 1.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 7.1 | last meaningful line 0.8 h ago (2899/2900 lines) | PROGRESS: log still growing |  |
