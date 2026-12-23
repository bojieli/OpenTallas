# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 18:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 2, 'YOUNG': 35, 'NO-DATA': 24, 'KEEP': 6, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 24.9 | drt_violations best 754 last 991 rows 22 | before-window best 754, window best 991 | NO-PROGRESS: drt_violations best 991 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 7.8 | drt_violations best 1867 last 1867 rows 16 | before-window best 30427, window best 1867 | R5 iteration 15 report: 1867 o | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 23.9 | drt_violations best 1662 last 1662 rows 16 | before-window best 1922, window best 1662 | R5 iteration 15 report: 1647 of | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 83.2 | last meaningful line 7.8 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.6 | grt rounds 13 overflow 7:7500 -> 8:10540 -> 9:8279 -> 10:7559 -> 11:6675 -> 12:5988 | GRT-LABEL: DESIGN-FAIL: overflow 7559 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.5 | grt rounds 14 overflow 8:7286 -> 9:5599 -> 10:4613 -> 11:4017 -> 12:3557 -> 13:3004 | GRT-LABEL: DESIGN-FAIL: overflow 4613 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 4.4 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 71.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-990603 | s2eco-dp_kv3_pc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 20.2 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_ff_31035 | so_892249_ff_31035 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_892249_tt_31035 | so_892249_tt_31035 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 5.1 | last meaningful line 2.8 h ago (359/363 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 5_2_route | 3.4 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 23.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 3.8 | last meaningful line 0.1 h ago (419/419 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 3.6 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-494541-16828 | 494541 | route | 3.4 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-927370-10922 | 927370 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399-ins | s2eco-dp_kv3_pv_v1-3460399-ins | s2close_sk | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 5.0 |  | NO-DATA: no log found |  |
| epyc13 | so_888256_ff_47406 | so_888256_ff_47406 | sta | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_888256_tt_47406 | so_888256_tt_47406 | sta | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 5.8 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 23.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-409946-7778 | 409946 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_59e88e04eb | seamrev_59e88e04eb | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1371/1371 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (337/1346 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 3_3_place_gp | 0.7 | overflow best 0.0994 last 0.0994 rows 121 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (387/401 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (1371/1371 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 4.4 | repair_Violations best 384 last 416 rows 151 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | ot-rb-95436-0-digest | ot-rb-95436-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3871716-3490 | 3871716 | abstract_exact | 0.8 | last meaningful line 0.6 h ago (11/11 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | seamrev_4fff7dd33d | seamrev_4fff7dd33d | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 8.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-3-check_gaps | ot-rb-2877772-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-3-check_gaps | ot-rb-3402092-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-3-check_gaps | ot-rb-3623110-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 3.5 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 3.3 | last meaningful line 0.1 h ago (552/552 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 3.1 | last meaningful line 0.1 h ago (561/561 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 2.8 | last meaningful line 0.1 h ago (582/582 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2582010_ff_37052 | so_2582010_ff_37052 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_2582010_tt_37052 | so_2582010_tt_37052 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 0.9 | last meaningful line 0.8 h ago (43/43 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.8 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 5.7 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.2 | last meaningful line 1.5 h ago (87/87 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | ot-rb-373620-0-check | ot-rb-373620-0-check | check | 0.2 | last meaningful line 0.0 h ago (4825/4825 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 0.4 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_1324e705ee | seamrev_1324e705ee | check | 0.2 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (10862/10862 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 23.9 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 33.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-872669-16176 | 872669 | witness_parent | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 11.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.9 | last meaningful line 6.3 h ago (70/70 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 8.2 | drt_violations best 18332 last 18332 rows 3 | before-window best 197275, window best 18332 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.1 | last meaningful line 0.1 h ago (1120/1120 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 5.8 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 6.8 | last meaningful line 0.5 h ago (2899/2900 lines) | PROGRESS: log still growing |  |
