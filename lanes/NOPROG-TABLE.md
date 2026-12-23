# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 20:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 20, 'NO-DATA': 27, 'KEEP': 2, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 26.4 | drt_violations best 754 last 880 rows 23 | before-window best 754, window best 880 | NO-PROGRESS: drt_violations best 880 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 9.3 | drt_violations best 1862 last 5778 rows 18 | before-window best 30427, window best 1862 | R5 iteration 15 report: 1867 o | DRT-BOX-STALL: iteration 15 report: 1867 of 1867 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 25.4 | drt_violations best 1662 last 11559 rows 18 | before-window best 1857, window best 1662 | R5 iteration 15 report: 1647 o | DRT-BOX-STALL: iteration 15 report: 1647 of 1662 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 84.7 | last meaningful line 9.3 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | acl-56366 | acl | s2close.queue | 5.9 | last meaningful line 5.8 h ago (5/5 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 72.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-143837-29412 | 143837 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-145583-27683 | 145583 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2665045 | s2eco-dp_kv3_pc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 21.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 6.6 | last meaningful line 4.3 h ago (359/1366 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 13.2 | last meaningful line 1.3 h ago (514/1527 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 25.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1371236-28793 | 1371236 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1381629-23247 | 1381629 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1407549-26156 | 1407549 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2133416-411 | 2133416 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2279211-12646 | 2279211 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2439757-376 | 2439757 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-2585465-12619 | 2585465 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-3460399 | s2eco-dp_kv3_pv_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_2420901_ff_87535 | so_2420901_ff_87535 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2420901_tt_87535 | so_2420901_tt_87535 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2587022_ff_31468 | so_2587022_ff_31468 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2587022_tt_31468 | so_2587022_tt_31468 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2620182_pg_bc315a5313 | so_2620182_pg_bc315a5313 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 24.8 |  | NO-DATA: no log found |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 5_1_grt | 3.1 | last meaningful line 1.0 h ago (1512/1514 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | 5_1_grt | 3.5 | last meaningful line 1.8 h ago (337/1356 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-4053646 | kv3_hub_Eo | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (12721/12721 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 1.8 | last meaningful line 0.2 h ago (421/422 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 3.0 | last meaningful line 1.0 h ago (1512/1514 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 5.9 | repair_Violations best 384 last 416 rows 151 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-3035411-2880 | 3035411 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-2391013 | s2eco-dp_kv3_io_ft | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_5ff4a104aa | seamrev_5ff4a104aa | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 10.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-3388301 | s2eco-dp_cbf_q01_s2 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3983280_ff_45049 | so_3983280_ff_45049 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_3983280_tt_45049 | so_3983280_tt_45049 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | postplace_setup | 2.4 | last meaningful line 2.3 h ago (43/43 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 11.3 | drt_violations best 221889 last 221889 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 7.2 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.7 | last meaningful line 3.0 h ago (87/87 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-30078 | s2eco-first_kv_leaf_t5 | route | 1.9 | last meaningful line 0.0 h ago (1015/1015 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | seamrev_f7801d7344 | seamrev_f7801d7344 | check | 0.1 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 7.0 | last meaningful line 0.1 h ago (11281/11281 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 25.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2125172-1330 | 2125172 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3614157-26108 | 3614157 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 9.7 | drt_violations best 37 last 41 rows 53 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 7.3 | drt_violations best 18332 last 18332 rows 3 | before-window best 197275, window best 18332 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 18.6 | last meaningful line 0.5 h ago (1166/1166 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 7.3 | last meaningful line 3.1 h ago (1836/2845 lines) | PROGRESS: log still growing |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 34.6 | last meaningful line 1.9 h ago (20/20 lines) | PROGRESS: log still growing |  |
