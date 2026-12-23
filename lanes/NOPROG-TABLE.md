# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 22:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-STUCK': 1, 'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'NO-DATA': 12, 'YOUNG': 8, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 8.6 | last meaningful line 6.3 h ago (359/1370 lines) | GRT-STUCK: GRT overflow flat/rising over 3 rounds (2:15243237 -> 3:15069187 -> 4:15265769;  | REPORT-ONLY: lane-own kit (HEAD-LEP0N decides; nev |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 11.3 | drt_violations best 1862 last 2148 rows 20 | before-window best 2114, window best 1862 | R5 iteration 15 report: 1867 of | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 27.4 | drt_violations best 1662 last 11559 rows 18 | before-window best 1791, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 86.7 | last meaningful line 11.3 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 15.2 | grt rounds 12 overflow 6:43523 -> 7:29425 -> 8:16701 -> 9:13208 -> 10:11109 -> 11:10413 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 9.0 | grt rounds 3 overflow 5:8734 -> 10:1801 -> 15:697 | GRT-LABEL: DESIGN-FAIL: overflow 1801 at round 10 > 1000 |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 74.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-304650-25888 | 304650 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309-ins | s2eco-dp_kv3_hgi_v8-664309-ins | s2close.queue | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 23.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 27.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 26.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 1.1 |  | NO-DATA: empty log |  |
| epyc14 | so_2224721_pg_86559 | so_2224721_pg_86559 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-75837 | kv3_hub_Eo | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (508/508 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 3.8 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 5.0 | last meaningful line 3.0 h ago (1512/1516 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-318332 | s2eco-dp_kv3_io_ft_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_089062288f | seamrev_089062288f | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 12.3 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 4.4 | last meaningful line 4.3 h ago (43/43 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.7 | last meaningful line 5.0 h ago (87/87 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 27.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 11.7 | drt_violations best 37 last 41 rows 62 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.6 | last meaningful line 1.0 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | 5_1_grt | 0.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 9.3 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 13.3 | drt_violations best 41 last 41 rows 6 | before-window best 221889, window best 41 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 28.4 | drt_violations best 754 last 876 rows 24 | before-window best 754, window best 876 | PROGRESS: drt_violations: falling inside the active iteration (876 -> 793) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.2 | drt_violations best 46083 last 46083 rows 3 | before-window best 226404, window best 46083 | PROGRESS: drt_violations improved 79.6 % in window |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 36.6 | last meaningful line 3.7 h ago (20/20 lines) | PROGRESS: log still growing |  |
