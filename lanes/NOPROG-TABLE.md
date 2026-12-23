# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 19:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 37, 'NO-DATA': 18, 'KEEP': 4, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 8.3 | drt_violations best 1862 last 5778 rows 18 | before-window best 30427, window best 1862 | R5 iteration 15 report: 1867 o | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 24.4 | drt_violations best 1662 last 1662 rows 17 | before-window best 1922, window best 1662 | R5 iteration 15 report: 1647 of | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 83.7 | last meaningful line 8.3 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.1 | grt rounds 14 overflow 8:10540 -> 9:8279 -> 10:7559 -> 11:6675 -> 12:5988 -> 13:5017 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 7.0 | grt rounds 15 overflow 9:5599 -> 10:4613 -> 11:4017 -> 12:3557 -> 13:3004 -> 14:2957 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 4.9 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 71.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-990603 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 20.7 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_short_78005bf44e | so_892249_short_78005bf44e | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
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
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 6.3 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 6.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 23.8 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_ad6e463408 | seamrev_ad6e463408 | check | 0.3 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (1495/1511 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.5 | last meaningful line 0.8 h ago (337/1350 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_3_place_gp | 1.2 | overflow best 0.084 last 0.0989 rows 439 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (1515/1521 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (1495/1511 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 4.9 | last meaningful line 1.3 h ago (442/1455 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 6.3 | last meaningful line 2.1 h ago (1836/2843 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | ot-rb-1423261-0-digest | ot-rb-1423261-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1111251 | s2eco-dp_kv3_io_ft_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_4fe9b3475e | seamrev_4fe9b3475e | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 9.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 4.0 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 3.8 | last meaningful line 0.0 h ago (566/566 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 3.6 | last meaningful line 0.1 h ago (569/569 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 3.3 | last meaningful line 0.1 h ago (590/590 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-3388301-ins | s2eco-dp_cbf_q01_s2-3388301-ins | s2close.queue | 0.1 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 1.4 | last meaningful line 1.3 h ago (43/43 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.3 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.2 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.7 | last meaningful line 2.0 h ago (87/87 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | ot-rb-373620-3-check_gaps | ot-rb-373620-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 0.9 | last meaningful line 0.1 h ago (525/525 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | seamrev_ddf89ce615 | seamrev_ddf89ce615 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (10989/10989 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 24.4 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 33.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 8.1 | last meaningful line 0.0 h ago (153/153 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 8.7 | drt_violations best 600 last 600 rows 7 | before-window best 197275, window best 600 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.6 | last meaningful line 0.0 h ago (1139/1139 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 25.4 | drt_violations best 754 last 991 rows 22 | before-window best 754, window best 991 | PROGRESS: drt_violations: falling inside the active iteration (991 -> 880) |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | 5_1_grt | 7.3 | last meaningful line 5.8 h ago (1882/2895 lines) | PROGRESS: log still growing |  |
