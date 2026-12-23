# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 51, 'NO-DATA': 27, 'KEEP': 7, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 7.0 | drt_violations best 1879 last 1879 rows 15 | before-window best 30427, window best 1879 | R5 iteration 10 report: 2114 o | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 23.1 | drt_violations best 1662 last 1662 rows 16 | before-window best 2145, window best 1662 | R5 iteration 15 report: 1647 of | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 82.4 | last meaningful line 7.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 4.8 | grt rounds 11 overflow 5:15260 -> 6:10964 -> 7:7500 -> 8:10540 -> 9:8279 -> 10:7559 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.7 | grt rounds 12 overflow 6:8014 -> 7:5696 -> 8:7286 -> 9:5599 -> 10:4613 -> 11:4017 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 3.7 | last meaningful line 3.5 h ago (5/5 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 70.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-665795-23908 | 665795 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-669157-10556 | 669157 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3430495 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 19.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 4.3 | last meaningful line 2.0 h ago (359/361 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 10.9 | last meaningful line 0.2 h ago (375/375 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | postcts_gate_FF | 2.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.1 | last meaningful line 5.5 h ago (70/70 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | kind_ellis | kind_ellis | rip | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 23.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 3.0 | last meaningful line 0.2 h ago (405/405 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 2.9 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | deck_pin | 4.3 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | shorts | 3.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-313041-27221 | 313041 | route | 2.8 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-494541-16828 | 494541 | route | 2.7 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 3.5 | last meaningful line 0.1 h ago (464/464 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 3.1 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 3.4 | last meaningful line 0.0 h ago (686/686 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 5.1 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 22.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | 5_1_grt | 5.4 | last meaningful line 4.8 h ago (1503/2524 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-106887-29392 | 106887 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-131667-23925 | 131667 | truth | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-3739535 | s2eco-dp_kv3_pv_v3n | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_e42cda849d | seamrev_e42cda849d | check | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 4_1_cts | 0.9 | last meaningful line 0.3 h ago (14932/14932 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7442/7442 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-3622557 | kv3_hub_Wo | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (13209/13209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-3039976 | kv3_io_ft | abstract_exact | 3.0 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft_v1-3016431 | kv3_io_ft_v1 | abstract_exact | 3.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 3.4 | last meaningful line 2.8 h ago (2504/3523 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.7 | last meaningful line 0.3 h ago (14932/14932 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (442/444 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3871716-3490 | 3871716 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3900442-7006 | 3900442 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3919616-28301 | 3919616 | witness_parent | 0.0 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_90c5ec3b09 | seamrev_90c5ec3b09 | check | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_4_place_resized | 3.6 | last meaningful line 0.2 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 8.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 2.5 | last meaningful line 0.2 h ago (21428/21428 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-2-check_digest | ot-rb-3168230-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-0-check | ot-rb-3396133-0-check | check | 2.2 | last meaningful line 0.1 h ago (332428/332428 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-0-check | ot-rb-3402092-0-check | check | 2.2 | last meaningful line 0.2 h ago (21212/21212 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | ot-rb-3491980-3-check_gaps | ot-rb-3491980-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-0-check | ot-rb-3623110-0-check | check | 2.0 | last meaningful line 0.2 h ago (21209/21209 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1583067-31790 | 1583067 | trial_route | 0.3 | last meaningful line 0.2 h ago (223/223 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 2.7 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 2.6 | last meaningful line 0.1 h ago (495/495 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 2.4 | last meaningful line 0.2 h ago (502/502 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 2.1 | last meaningful line 0.1 h ago (525/525 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 0.2 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.1 | last meaningful line 0.5 h ago (404/405 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 5.0 | last meaningful line 0.3 h ago (400/401 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.5 | last meaningful line 0.8 h ago (87/87 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 6.1 | last meaningful line 0.5 h ago (2896/2896 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | otc-3307577-3218 | 3307577 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3932073-32573 | 3932073 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_2ed1f32047 | seamrev_2ed1f32047 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3829789_ff_38833 | so_3829789_ff_38833 | sta | 0.1 | last meaningful line -0.0 h ago (26465/26465 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3829789_tt_38833 | so_3829789_tt_38833 | sta | 0.1 | last meaningful line 0.0 h ago (1412/1412 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 23.2 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 32.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2001280-11044 | 2001280 | shorts | 4.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3518514_short_fadc83cba5 | so_3518514_short_fadc83cba5 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 7.5 | drt_violations best 33177 last 33177 rows 2 | before-window best 197275, window best 33177 | PROGRESS: drt_violations improved 83.2 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 16.4 | last meaningful line 0.0 h ago (1006/1006 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 5.1 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 24.1 | drt_violations best 754 last 1024 rows 21 | before-window best 754, window best 1024 | PROGRESS: drt_violations: falling inside the active iteration (1024 -> 999) |  |
