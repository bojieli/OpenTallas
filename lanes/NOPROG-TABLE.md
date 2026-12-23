# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 38, 'NO-DATA': 26, 'KEEP': 6, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 7.5 | drt_violations best 1879 last 1879 rows 15 | before-window best 30427, window best 1879 | R5 iteration 10 report: 2114 o | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 23.6 | drt_violations best 1662 last 1662 rows 16 | before-window best 1922, window best 1662 | R5 iteration 15 report: 1647 of | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 82.9 | last meaningful line 7.5 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.3 | grt rounds 12 overflow 6:10964 -> 7:7500 -> 8:10540 -> 9:8279 -> 10:7559 -> 11:6675 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.2 | grt rounds 13 overflow 7:5696 -> 8:7286 -> 9:5599 -> 10:4613 -> 11:4017 -> 12:3557 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 4.2 | last meaningful line 4.0 h ago (5/5 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 70.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-990603 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 19.9 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_ff_31035 | so_892249_ff_31035 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_tt_31035 | so_892249_tt_31035 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 4.8 | last meaningful line 2.5 h ago (359/363 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 11.4 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | postcts_gate_FF | 3.1 | last meaningful line -0.0 h ago (28089/28089 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 23.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 3.5 | last meaningful line 0.1 h ago (415/415 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 3.4 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | shorts | 4.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-313041-27221 | 313041 | route | 3.3 | last meaningful line 0.1 h ago (593/593 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-378490-22999 | 378490 | witness_parent | 0.2 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-447273-9100 | 447273 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-494541-16828 | 494541 | route | 3.2 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-648546-22567 | 648546 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 4.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 5.6 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 23.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-409946-7778 | 409946 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-432853-2099 | 432853 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_550c26c6ba | seamrev_550c26c6ba | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (337/341 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_3_place_gp | 0.4 | overflow best 0.5545 last 0.7053 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 4.1 | repair_Violations best 384 last 416 rows 151 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | ot-rb-95436-0-digest | ot-rb-95436-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3871716-3490 | 3871716 | abstract_exact | 0.5 | last meaningful line 0.4 h ago (11/11 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_dbfed72485 | seamrev_dbfed72485 | check | 0.2 | last meaningful line 0.2 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 4.1 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 8.5 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-2-check_digest | ot-rb-2877772-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-3-check_gaps | ot-rb-3396133-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-2-check_digest | ot-rb-3402092-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-2-check_digest | ot-rb-3623110-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 3.2 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-2562815-6067 | 2562815 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 3.1 | last meaningful line 0.1 h ago (505/505 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 2.9 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 2.6 | last meaningful line 0.2 h ago (531/531 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 0.7 | last meaningful line 0.5 h ago (43/43 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.6 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 5.5 | last meaningful line 0.3 h ago (404/405 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (87/87 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-151588-6797 | 151588 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-238346-27221 | 238346 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 0.1 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_7ed0070566 | seamrev_7ed0070566 | check | 0.5 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (10515/10515 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 23.7 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 32.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2001280-11044 | 2001280 | shorts | 4.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.6 | last meaningful line 6.0 h ago (70/70 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 8.0 | drt_violations best 33177 last 33177 rows 2 | before-window best 197275, window best 33177 | PROGRESS: drt_violations improved 83.2 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 16.9 | last meaningful line 0.0 h ago (1115/1115 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 5.6 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 24.6 | drt_violations best 754 last 1024 rows 21 | before-window best 754, window best 1024 | PROGRESS: drt_violations: falling inside the active iteration (1024 -> 999) |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 6.6 | last meaningful line 1.0 h ago (2897/2898 lines) | PROGRESS: log still growing |  |
