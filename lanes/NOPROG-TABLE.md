# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 21:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 16, 'NO-DATA': 14, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 27.9 | drt_violations best 754 last 876 rows 24 | before-window best 754, window best 876 | NO-PROGRESS: drt_violations best 876 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 10.8 | drt_violations best 1862 last 2148 rows 20 | before-window best 2183, window best 1862 | R5 iteration 15 report: 1867 of | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 26.9 | drt_violations best 1662 last 11559 rows 18 | before-window best 1791, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 86.2 | last meaningful line 10.8 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | acl-436630 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 74.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2039-0-check | ot-rb-2039-0-check | check | 0.5 | last meaningful line 0.0 h ago (6179/6179 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | ot-rb-4059352-0-check | ot-rb-4059352-0-check | check | 0.7 | last meaningful line 0.0 h ago (6250/6250 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-304650-25888 | 304650 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 23.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 14.7 | last meaningful line 2.8 h ago (514/1535 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 26.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 26.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | so_2224721_short_4aabbd106e | so_2224721_short_4aabbd106e | stage1 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_hub_Eo-75837 | kv3_hub_Eo | 3_3_place_gp | 0.8 | overflow best 0.0993 last 0.5769 rows 364 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 3.3 | last meaningful line 0.2 h ago (433/434 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 4.5 | last meaningful line 2.5 h ago (1512/1516 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 7.4 | last meaningful line 3.8 h ago (442/1463 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-318332 | s2eco-dp_kv3_io_ft_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_0301c8802d | seamrev_0301c8802d | check | 0.2 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_350736_short_1baeedc54b | so_350736_short_1baeedc54b | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 11.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2015022-ins | s2eco-dp_kv3_pc_v1 | s2close_sk | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 3.9 | last meaningful line 3.8 h ago (43/43 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.2 | last meaningful line 4.5 h ago (87/87 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | seamrev_4977555815 | seamrev_4977555815 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 8.5 | last meaningful line 0.0 h ago (11743/11743 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 26.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 8.1 | last meaningful line 5.8 h ago (359/1368 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 11.2 | drt_violations best 37 last 43 rows 60 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.1 | last meaningful line 0.5 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 8.8 | last meaningful line 4.6 h ago (1836/2847 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 12.8 | drt_violations best 41464 last 41464 rows 3 | before-window best 221889, window best 41464 | PROGRESS: drt_violations improved 81.3 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 8.7 | drt_violations best 57590 last 57590 rows 2 | before-window best 226404, window best 57590 | PROGRESS: drt_violations improved 74.6 % in window |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 36.1 | last meaningful line 3.2 h ago (20/20 lines) | PROGRESS: log still growing |  |
