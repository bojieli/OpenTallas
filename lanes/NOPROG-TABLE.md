# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 21:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-STUCK': 1, 'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'NO-DATA': 14, 'YOUNG': 9, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 8.3 | last meaningful line 6.0 h ago (359/1370 lines) | GRT-STUCK: GRT overflow flat/rising over 3 rounds (2:15243237 -> 3:15069187 -> 4:15265769;  | REPORT-ONLY: lane-own kit (HEAD-LEP0N decides; nev |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 11.0 | drt_violations best 1862 last 2148 rows 20 | before-window best 2114, window best 1862 | R5 iteration 15 report: 1867 of | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 27.1 | drt_violations best 1662 last 11559 rows 18 | before-window best 1791, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 86.4 | last meaningful line 11.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 14.9 | grt rounds 11 overflow 5:62341 -> 6:43523 -> 7:29425 -> 8:16701 -> 9:13208 -> 10:11109 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 8.8 | grt rounds 3 overflow 5:8734 -> 10:1801 -> 15:697 | GRT-LABEL: DESIGN-FAIL: overflow 1801 at round 10 > 1000 |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 74.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-304650-25888 | 304650 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309-ins | s2eco-dp_kv3_hgi_v8-664309-ins | s2close.queue | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 23.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 27.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 26.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 0.9 |  | NO-DATA: empty log |  |
| epyc14 | so_2224721_pg_86559 | so_2224721_pg_86559 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-75837 | kv3_hub_Eo | 3_3_place_gp | 1.0 | overflow best 0.084 last 0.0989 rows 439 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 3.6 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 4.7 | last meaningful line 2.7 h ago (1512/1516 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 7.6 | last meaningful line 4.0 h ago (442/1463 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-318332 | s2eco-dp_kv3_io_ft_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_0301c8802d | seamrev_0301c8802d | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 12.0 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 4.2 | last meaningful line 4.0 h ago (43/43 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 7.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.5 | last meaningful line 4.8 h ago (87/87 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 27.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 11.5 | drt_violations best 37 last 41 rows 62 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.4 | last meaningful line 0.8 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 9.1 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 13.1 | drt_violations best 41464 last 41464 rows 3 | before-window best 221889, window best 41464 | PROGRESS: drt_violations improved 81.3 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 28.1 | drt_violations best 754 last 876 rows 24 | before-window best 754, window best 876 | PROGRESS: drt_violations: falling inside the active iteration (876 -> 793) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.0 | drt_violations best 57590 last 57590 rows 2 | before-window best 226404, window best 57590 | PROGRESS: drt_violations improved 74.6 % in window |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 36.3 | last meaningful line 3.5 h ago (20/20 lines) | PROGRESS: log still growing |  |
