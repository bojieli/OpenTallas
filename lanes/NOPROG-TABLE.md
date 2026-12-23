# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 32, 'NO-DATA': 26, 'KEEP': 4, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 8.5 | drt_violations best 1862 last 5778 rows 18 | before-window best 30427, window best 1862 | R5 iteration 15 report: 1867 o | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 24.6 | drt_violations best 1662 last 11559 rows 18 | before-window best 1857, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 83.9 | last meaningful line 8.5 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.3 | grt rounds 15 overflow 9:8279 -> 10:7559 -> 11:6675 -> 12:5988 -> 13:5017 -> 14:4858 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 7.2 | grt rounds 15 overflow 9:5599 -> 10:4613 -> 11:4017 -> 12:3557 -> 13:3004 -> 14:2957 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 5.2 | last meaningful line 5.0 h ago (5/5 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 71.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2287876-1993 | 2287876 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2287877-19750 | 2287877 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-990603 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 20.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 5.8 | last meaningful line 3.5 h ago (359/363 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 12.4 | last meaningful line 0.5 h ago (514/1521 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 5_2_route | 4.1 | drt_violations best 54602 last 54602 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 24.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1381629-23247 | 1381629 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1395159-8055 | 1395159 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-1556837-6338 | 1556837 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1596293-23997 | 1596293 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1644693-24458 | 1644693 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1765958-20104 | 1765958 | extract | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-20097-17850 | 20097 | route | 4.5 | last meaningful line 0.0 h ago (476/476 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 4.4 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-494541-16828 | 494541 | route | 4.2 | last meaningful line 0.1 h ago (473/473 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 2.0 | last meaningful line 1.8 h ago (5/5 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 5.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 6.6 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 24.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_fc8781bc5c | seamrev_fc8781bc5c | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 2.4 | last meaningful line 0.3 h ago (1512/1514 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.8 | last meaningful line 1.0 h ago (337/1352 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_4_place_resized | 1.4 | last meaningful line 0.2 h ago (508/508 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 1.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (1512/1514 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 5.1 | last meaningful line 1.5 h ago (442/1455 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 6.6 | last meaningful line 2.4 h ago (1836/2843 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | ot-rb-1423261-0-digest | ot-rb-1423261-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1111251 | s2eco-dp_kv3_io_ft_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_4fe9b3475e | seamrev_4fe9b3475e | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 9.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 4.1 | last meaningful line 0.1 h ago (735/735 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 3.9 | last meaningful line 0.1 h ago (573/573 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 3.6 | last meaningful line 0.1 h ago (596/596 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-3706663-8540 | 3706663 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-3388301 | s2eco-dp_cbf_q01_s2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 1.7 | last meaningful line 1.5 h ago (43/43 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.6 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.5 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.0 | last meaningful line 2.3 h ago (87/87 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 1.1 | last meaningful line 0.1 h ago (535/535 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | seamrev_ddf89ce615 | seamrev_ddf89ce615 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_1126231_short_b854f48db8 | so_1126231_short_b854f48db8 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.3 | last meaningful line 0.1 h ago (11114/11114 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 24.7 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 33.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-1541440-31966 | 1541440 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3614157-26108 | 3614157 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 9.0 | drt_violations best 41 last 41 rows 16 | before-window best 197275, window best 41 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.9 | last meaningful line 0.0 h ago (1157/1157 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 25.6 | drt_violations best 754 last 991 rows 22 | before-window best 754, window best 991 | PROGRESS: drt_violations: falling inside the active iteration (991 -> 880) |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 7.6 | last meaningful line 0.3 h ago (2903/2904 lines) | PROGRESS: log still growing |  |
