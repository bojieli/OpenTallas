# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'NO-DATA': 18, 'YOUNG': 18, 'KEEP': 2, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 27.1 | drt_violations best 754 last 880 rows 23 | before-window best 754, window best 880 | NO-PROGRESS: drt_violations best 880 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 10.0 | drt_violations best 1862 last 2652 rows 19 | before-window best 4948, window best 1862 | R5 iteration 15 report: 1867 of | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 26.1 | drt_violations best 1662 last 11559 rows 18 | before-window best 1842, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 85.4 | last meaningful line 10.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 73.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2665045 | s2eco-dp_kv3_pc | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 22.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 7.3 | last meaningful line 5.0 h ago (359/1366 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 13.9 | last meaningful line 2.0 h ago (514/1531 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 26.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1381629-23247 | 1381629 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2439757-376 | 2439757 | deck_pin | 0.9 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3407366-28989 | 3407366 | s2close_sk | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3407368-23137 | 3407368 | s2close_sk | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 6_report | 8.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 25.5 |  | NO-DATA: no log found |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 3.9 | last meaningful line 1.8 h ago (1512/1514 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-75837 | kv3_hub_Eo | port_bind | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 2.6 | last meaningful line 0.3 h ago (427/428 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 3.7 | last meaningful line 1.8 h ago (1512/1514 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 6.6 | last meaningful line 3.0 h ago (442/1461 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-2391013 | s2eco-dp_kv3_io_ft | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_3a180066a1 | seamrev_3a180066a1 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3288030_short_445b44d95f | so_3288030_short_445b44d95f | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 11.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1029517-6374 | 1029517 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3983280_pg_45049 | so_3983280_pg_45049 | pg_check | 0.5 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 3.2 | last meaningful line 3.0 h ago (43/43 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.5 | last meaningful line 3.8 h ago (87/87 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 2.6 | last meaningful line 0.0 h ago (1312/1312 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | seamrev_b95a34e740 | seamrev_b95a34e740 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 7.8 | last meaningful line 0.3 h ago (11340/11340 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 26.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2125172-1330 | 2125172 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3614157-26108 | 3614157 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | acl-56366 | acl | s2close.queue | 6.7 | last meaningful line 6.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 10.5 | drt_violations best 37 last 43 rows 60 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.4 | last meaningful line 0.1 h ago (1193/1193 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 8.1 | last meaningful line 3.9 h ago (1836/2845 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 12.1 | drt_violations best 53261 last 53261 rows 2 | before-window best 221889, window best 53261 | PROGRESS: drt_violations improved 76.0 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 8.0 | drt_violations best 226404 last 226404 rows 1 | before-window best 226404, window best 226404 | PROGRESS: drt_violations: active iteration at 90176 < best completed total 226404 (in-iter |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 35.3 | last meaningful line 2.5 h ago (20/20 lines) | PROGRESS: log still growing |  |
