# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 19:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 30, 'NO-DATA': 23, 'KEEP': 1, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 8.8 | drt_violations best 1862 last 5778 rows 18 | before-window best 30427, window best 1862 | R5 iteration 15 report: 1867 o | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 24.9 | drt_violations best 1662 last 11559 rows 18 | before-window best 1857, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 84.2 | last meaningful line 8.8 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.6 | grt rounds 15 overflow 9:8279 -> 10:7559 -> 11:6675 -> 12:5988 -> 13:5017 -> 14:4858 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 5.4 | last meaningful line 5.3 h ago (5/5 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 72.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-990603 | s2eco-dp_kv3_pc | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 21.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504-ins | s2eco-dp_kv3_pv_v5-2400504-ins | s2close.queue | 0.2 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 6.1 | last meaningful line 3.8 h ago (359/363 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 12.7 | last meaningful line 0.8 h ago (514/1523 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 5_2_route | 4.4 | drt_violations best 4266 last 4266 rows 3 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 24.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1381629-23247 | 1381629 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1395159-8055 | 1395159 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 4.8 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | otc-2012482-29085 | 2012482 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2026072-16358 | 2026072 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-214055-30544 | 214055 | route | 4.6 | last meaningful line 0.1 h ago (659/659 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-494541-16828 | 494541 | route | 4.4 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 2.2 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 6.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 6.8 | drt_violations best 33177 last 33177 rows 2 | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 24.3 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_fc8781bc5c | seamrev_fc8781bc5c | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (1512/1514 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.0 | last meaningful line 1.3 h ago (337/1354 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 1.3 | last meaningful line 0.2 h ago (416/416 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 2.5 | last meaningful line 0.5 h ago (1512/1514 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 5.4 | repair_Violations best 384 last 416 rows 151 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 6.8 | last meaningful line 2.6 h ago (1836/2843 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-2391013-ins | s2eco-dp_kv3_io_ft-2391013-ins | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1111251 | s2eco-dp_kv3_io_ft_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_bb8d51a663 | seamrev_bb8d51a663 | check | 0.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 9.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 3.8 | last meaningful line 0.0 h ago (792/792 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-3388301 | s2eco-dp_cbf_q01_s2 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3983280_ff_45049 | so_3983280_ff_45049 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3983280_tt_45049 | so_3983280_tt_45049 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 1.9 | last meaningful line 1.8 h ago (43/43 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 5.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.8 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.7 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.2 | last meaningful line 2.5 h ago (87/87 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 1.4 | last meaningful line 0.0 h ago (591/591 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | seamrev_1a04f9e51b | seamrev_1a04f9e51b | check | 0.1 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1414434_short_2d6ac1eb33 | so_1414434_short_2d6ac1eb33 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (11141/11141 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 24.9 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 34.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3614157-26108 | 3614157 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 9.2 | drt_violations best 41 last 41 rows 38 | before-window best 197275, window best 41 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 18.1 | last meaningful line 0.2 h ago (1166/1166 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 25.9 | drt_violations best 754 last 991 rows 22 | before-window best 754, window best 991 | PROGRESS: drt_violations: falling inside the active iteration (991 -> 880) |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | 5_1_grt | 7.8 | last meaningful line 6.3 h ago (1882/2899 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
