# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 22:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 28, 'NO-DATA': 19, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 28.9 | drt_violations best 754 last 7321 rows 26 | before-window best 754, window best 791 | NO-PROGRESS: drt_violations best 791 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 11.8 | drt_violations best 1855 last 1855 rows 21 | before-window best 2036, window best 1855 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 27.9 | drt_violations best 1662 last 11559 rows 18 | before-window best 1770, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 87.2 | last meaningful line 11.8 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 15.7 | grt rounds 13 overflow 7:29425 -> 8:16701 -> 9:13208 -> 10:11109 -> 11:10413 -> 12:9761 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 1_synth | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kqc-kit-1558052 | kit | 5_3_fillcell | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-1638615 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 75.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1583566-0-check | ot-rb-1583566-0-check | check | 0.1 | last meaningful line 0.0 h ago (11174/11174 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1612506-2812 | 1612506 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1634421-2238 | 1634421 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 24.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_e871be56a4 | seamrev_e871be56a4 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_edc3b03bc5 | seamrev_edc3b03bc5 | check | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1710272_ff_19057 | so_1710272_ff_19057 | sta | 0.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1710272_tt_19057 | so_1710272_tt_19057 | sta | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 27.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-934833 | s2eco-slw_su_l0 | route | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-934987 | s2eco-slw_su_l0 | route | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 27.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-dr-pvso_t2_rs | m11hi-nr34-dr-pvso_t2_rs | otrun_dr | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-2871903-0-check | ot-rb-2871903-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 1.6 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2829099-8076 | 2829099 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2886044-6266 | 2886044 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-sle_su_l1__cl5ea486db-2822671 | s2eco-sle_su_l1 | route | 0.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_98a6ec0ea8 | seamrev_98a6ec0ea8 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sle_ctssta_B | sle_ctssta_B | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | sle_ctssta_orig | sle_ctssta_orig | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-75837 | kv3_hub_Eo | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 4.3 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | 5_2_route | 0.7 | last meaningful line 0.1 h ago (334/335 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 5.5 | last meaningful line 3.5 h ago (1512/1516 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-2545808-12527 | 2545808 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | proof-a5e-FF-2516222 | proof-a5e-FF | tta_TT | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_2660412ca7 | seamrev_2660412ca7 | check | 0.1 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2291759_tt_96156 | so_2291759_tt_96156 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 12.8 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 4.9 | last meaningful line 4.8 h ago (43/43 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 8.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 6_report | 13.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.2 | last meaningful line 5.5 h ago (87/87 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | ot-rb-551499-0-check | ot-rb-551499-0-check | check | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_529415_ff_88367 | so_529415_ff_88367 | sta | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_529415_tt_88367 | so_529415_tt_88367 | sta | 0.0 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 9.5 | last meaningful line 0.3 h ago (366/1373 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 27.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 12.2 | drt_violations best 37 last 41 rows 62 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 21.1 | last meaningful line 0.1 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 9.8 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.7 | drt_violations best 5670 last 5670 rows 4 | before-window best 226404, window best 5670 | PROGRESS: drt_violations improved 97.5 % in window |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 37.1 | last meaningful line 4.2 h ago (20/20 lines) | PROGRESS: log still growing |  |
