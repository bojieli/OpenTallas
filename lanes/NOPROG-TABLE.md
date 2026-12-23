# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'NO-DATA': 15, 'YOUNG': 19, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 27.6 | drt_violations best 754 last 880 rows 23 | before-window best 754, window best 880 | NO-PROGRESS: drt_violations best 880 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 10.5 | drt_violations best 1862 last 2652 rows 19 | before-window best 2237, window best 1862 | R5 iteration 15 report: 1867 of | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 26.6 | drt_violations best 1662 last 11559 rows 18 | before-window best 1791, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 85.9 | last meaningful line 10.5 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 73.9 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2039-0-check | ot-rb-2039-0-check | check | 0.3 | last meaningful line 0.0 h ago (6160/6160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-rb-4059352-0-check | ot-rb-4059352-0-check | check | 0.4 | last meaningful line 0.0 h ago (6171/6171 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-304650-25888 | 304650 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2665045 | s2eco-dp_kv3_pc | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 22.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 14.4 | last meaningful line 2.5 h ago (514/1533 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 26.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1381629-23247 | 1381629 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3982332-13801 | 3982332 | witness_parent | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | generate_abstract | 8.6 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 26.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-1968506-29923 | 1968506 | generate_abstract | 0.4 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-75837 | kv3_hub_Eo | 3_3_place_gp | 0.5 | overflow best 0.4805 last 0.7708 rows 60 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 3.1 | last meaningful line 0.3 h ago (431/432 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 4.2 | last meaningful line 2.3 h ago (1512/1516 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 7.1 | last meaningful line 3.5 h ago (442/1463 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-318332 | s2eco-dp_kv3_io_ft_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_5ed57140ab | seamrev_5ed57140ab | check | 0.4 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_350736_short_1baeedc54b | so_350736_short_1baeedc54b | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 11.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3983280_short_5d88f20526 | so_3983280_short_5d88f20526 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 3.7 | last meaningful line 3.5 h ago (43/43 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.0 | last meaningful line 4.3 h ago (87/87 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | seamrev_4977555815 | seamrev_4977555815 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3181356_short_be2678f90c | so_3181356_short_be2678f90c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 8.3 | last meaningful line 0.1 h ago (11440/11440 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 26.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 7.8 | last meaningful line 5.5 h ago (359/1368 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 11.0 | drt_violations best 37 last 43 rows 60 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.9 | last meaningful line 0.3 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 8.6 | last meaningful line 4.4 h ago (1836/2847 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 12.6 | drt_violations best 53261 last 53261 rows 2 | before-window best 221889, window best 53261 | PROGRESS: drt_violations improved 76.0 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 8.5 | drt_violations best 57590 last 57590 rows 2 | before-window best 226404, window best 57590 | PROGRESS: drt_violations improved 74.6 % in window |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 35.8 | last meaningful line 3.0 h ago (20/20 lines) | PROGRESS: log still growing |  |
