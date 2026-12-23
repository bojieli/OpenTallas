# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 18:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 42, 'NO-DATA': 27, 'KEEP': 6, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 7.3 | drt_violations best 1879 last 1879 rows 15 | before-window best 30427, window best 1879 | R5 iteration 10 report: 2114 o | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 23.4 | drt_violations best 1662 last 1662 rows 16 | before-window best 2145, window best 1662 | R5 iteration 15 report: 1647 of | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 82.7 | last meaningful line 7.3 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.1 | grt rounds 11 overflow 5:15260 -> 6:10964 -> 7:7500 -> 8:10540 -> 9:8279 -> 10:7559 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.0 | grt rounds 12 overflow 6:8014 -> 7:5696 -> 8:7286 -> 9:5599 -> 10:4613 -> 11:4017 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 3.9 | last meaningful line 3.8 h ago (5/5 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 70.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-925199-32033 | 925199 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-925200-19086 | 925200 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-928808-20089 | 928808 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 19.7 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_ff_31035 | so_892249_ff_31035 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_tt_31035 | so_892249_tt_31035 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 4.6 | last meaningful line 2.3 h ago (359/363 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 11.2 | last meaningful line 0.3 h ago (376/376 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | postcts_gate_TT | 2.9 | last meaningful line -0.0 h ago (49516/49516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 23.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 3.3 | last meaningful line 0.1 h ago (409/409 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 3.1 | last meaningful line 0.2 h ago (423/423 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | shorts | 4.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-313041-27221 | 313041 | route | 3.1 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-345252-25722 | 345252 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-494541-16828 | 494541 | route | 2.9 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 4.5 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 3.7 | last meaningful line 0.1 h ago (740/740 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 3.4 | last meaningful line 0.1 h ago (533/533 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 5.3 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 22.8 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | 5_1_grt | 5.6 | last meaningful line 5.0 h ago (1503/2524 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-106887-29392 | 106887 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-172262-28747 | 172262 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-3739535 | s2eco-dp_kv3_pv_v3n | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_550c26c6ba | seamrev_550c26c6ba | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (15129/15129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6719 last 0.6719 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3622557 | kv3_hub_Wo | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (13209/13209 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (15129/15129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 3.9 | repair_Violations best 384 last 416 rows 151 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-3871716-3490 | 3871716 | abstract_exact | 0.3 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_90c5ec3b09 | seamrev_90c5ec3b09 | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_95436_ff_24697 | so_95436_ff_24697 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_95436_tt_24697 | so_95436_tt_24697 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 3.8 | last meaningful line 0.1 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 8.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 2.7 | last meaningful line 0.1 h ago (21432/21432 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-3-check_gaps | ot-rb-3168230-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-2-check_digest | ot-rb-3396133-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-0-check | ot-rb-3402092-0-check | check | 2.4 | last meaningful line 0.2 h ago (21214/21214 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-0-check | ot-rb-3623110-0-check | check | 2.2 | last meaningful line 0.1 h ago (21213/21213 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 3.0 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 2.8 | last meaningful line 0.1 h ago (499/499 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 2.6 | last meaningful line 0.1 h ago (506/506 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 2.3 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 0.4 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.3 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 5.2 | last meaningful line 0.2 h ago (402/403 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.7 | last meaningful line 1.0 h ago (87/87 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3932073-32573 | 3932073 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-4151190-8898 | 4151190 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_7ed0070566 | seamrev_7ed0070566 | check | 0.2 | last meaningful line 0.2 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 23.4 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 32.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2001280-11044 | 2001280 | shorts | 4.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.4 | last meaningful line 5.8 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 7.7 | drt_violations best 33177 last 33177 rows 2 | before-window best 197275, window best 33177 | PROGRESS: drt_violations improved 83.2 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 16.6 | last meaningful line 0.0 h ago (1046/1046 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 5.3 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 24.4 | drt_violations best 754 last 1024 rows 21 | before-window best 754, window best 1024 | PROGRESS: drt_violations: falling inside the active iteration (1024 -> 999) |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 6.3 | last meaningful line 0.7 h ago (2897/2898 lines) | PROGRESS: log still growing |  |
