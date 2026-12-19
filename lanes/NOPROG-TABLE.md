# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'YOUNG': 82, 'NO-DATA': 38, 'KEEP': 116, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 21.0 | last meaningful line 19.5 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 22.9 | last meaningful line 20.0 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 20.9 | last meaningful line 19.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 22.9 | last meaningful line 20.0 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 26.1 | last meaningful line 20.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 24.7 | last meaningful line 20.3 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-ot_s81sl_leaf__t7-2003853 | ot_s81sl_leaf__t7 | 5_1_grt | 1.7 | grt rounds 15 overflow 9:3277 -> 10:2659 -> 11:2827 -> 12:2273 -> 13:2125 -> 14:1831 | GRT-LABEL: DESIGN-FAIL: overflow 2659 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_pv_v2ne-2148306 | kv3_pv_v2ne | 5_1_grt | 1.6 | grt rounds 11 overflow 5:31044 -> 6:24480 -> 7:20869 -> 8:21239 -> 9:18498 -> 10:16480 | GRT-LABEL: DESIGN-FAIL: overflow 16480 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_4_place_resized | 21.5 | repair_Remaining best 199622 last 199622 rows 8360 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-331879 | s2eco-dp_kv3_hub_Wo | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3562697 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (331/333 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3580734 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (7540/7540 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1096204 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (2487/2489 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-2055891 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 3.9 | last meaningful line 1.0 h ago (99/99 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dplneg2-lo_t2_z | dplneg2-lo_t2_z | neg | 5.0 | repair_Violations best 476992 last 476992 rows 79 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dplneg2-lo_t3_z | dplneg2-lo_t3_z | neg | 5.0 | repair_Violations best 403143 last 403143 rows 79 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dplneg2-old_t1 | dplneg2-old_t1 | neg | 5.1 | repair_Violations best 1.21721e+06 last 1.21721e+06 rows 82 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dplneg2-pl_t1_z | dplneg2-pl_t1_z | neg | 5.0 | repair_Violations best 1.26213e+06 last 1.26213e+06 rows 87 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dplneg2-pl_t6_z | dplneg2-pl_t6_z | neg | 5.0 | repair_Violations best 959063 last 959063 rows 86 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | otc-1115084-15644 | 1115084 | merged_17 | 0.9 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1165832-23977 | 1165832 | landing | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1182382-16163 | 1182382 | macros_only_9 | 0.9 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3332887 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.9 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 5.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1939290-0-check | ot-rb-1939290-0-check | check | 1.9 | last meaningful line 0.2 h ago (286/286 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | ot-rb-2564249-0-check | ot-rb-2564249-0-check | check | 1.0 | last meaningful line 0.2 h ago (326/326 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | ot-rb-2936480-0-check | ot-rb-2936480-0-check | check | 0.5 | last meaningful line 0.1 h ago (11298/11298 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2020007-28759 | 2020007 | route | 1.8 | last meaningful line 0.2 h ago (413/413 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-2032274-23354 | 2032274 | route | 1.8 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-2058957-17631 | 2058957 | route | 1.7 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-3112360-19005 | 3112360 | run | 6.2 | last meaningful line 6.1 h ago (3/3 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v2ne-973434 | s2eco-dp_kv3_pv_v2ne | - | 2.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-3130429 | s2eco-dp_ot_s81sl_leaf__t25 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-2931640 | s2eco-dp_ot_s81sl_leaf__t44 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-sle_su_l0__cl086d85ba-2699095 | s2eco-sle_su_l0 | route | 0.8 | last meaningful line 0.1 h ago (395/395 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_su_l0__cl1a1c1f8f-2815625 | s2eco-slw_su_l0 | route | 0.6 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_su_l0__cl76fb247e-2877736 | s2eco-slw_su_l0 | route | 0.5 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_2597803_ff_7999 | so_2597803_ff_7999 | sta | 0.9 | last meaningful line 0.2 h ago (73101/73101 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | so_2597803_tt_7999 | so_2597803_tt_7999 | sta | 0.9 | last meaningful line 0.2 h ago (73166/73166 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | so_3007949_ff_87239 | so_3007949_ff_87239 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_3007949_tt_87239 | so_3007949_tt_87239 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_3056665_tt_1201 | so_3056665_tt_1201 | sta | 0.3 | last meaningful line 0.0 h ago (43120/43120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3129673_ff_46699 | so_3129673_ff_46699 | sta | 0.2 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3129673_tt_46699 | so_3129673_tt_46699 | sta | 0.2 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3172050_ff_82523 | so_3172050_ff_82523 | sta | 0.1 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3172050_tt_82523 | so_3172050_tt_82523 | sta | 0.1 | last meaningful line 0.0 h ago (556/556 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3205984_ff_31967 | so_3205984_ff_31967 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_3205984_tt_31967 | so_3205984_tt_31967 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1373564 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.1 | overflow best 0.1972 last 0.3447 rows 62 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wi-300913 | kv3_hub_Wi | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4094463 | kv3_hub_Wi | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-1503004 | kv3_pv_v3 | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-389730 | kv3_pv_v4n | 3_3_place_gp | 1.2 | overflow best 0.4572 last 0.4586 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4n-4120253 | kv3_pv_v4n | 3_3_place_gp | 1.4 | overflow best 0.1966 last 0.1966 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 5.6 | last meaningful line 5.0 h ago (8595/8595 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-1382373-14555 | 1382373 | stage2_queue.signoff-census | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v3e-4173868 | s2eco-dp_kv3_pv_v3e | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v4n-947866 | s2eco-dp_kv3_pv_v4n | - | 7.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-1032473 | s2eco-dp_ot_s81sl_leaf__t2 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-902485 | s2eco-dp_ot_s81sl_leaf__t24 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t27-92140 | s2eco-dp_ot_s81sl_leaf__t27 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t34-1062587 | s2eco-dp_ot_s81sl_leaf__t34 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_1319905_ff_28331 | so_1319905_ff_28331 | stage2_queue.signoff-census | 0.7 | last meaningful line 0.5 h ago (13/13 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_1319905_tt_28331 | so_1319905_tt_28331 | stage2_queue.signoff-census | 0.7 | last meaningful line 0.5 h ago (13/13 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_1819958_pg_17070 | so_1819958_pg_17070 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | so_2016895_pg_73996 | so_2016895_pg_73996 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2297630_short_b150734fdf | so_2297630_short_b150734fdf | generate_abstract | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2487452_pg_98734 | so_2487452_pg_98734 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_3168778_pg_65906 | so_3168778_pg_65906 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | closurekv-hold-v3band | closurekv-hold-v3band | pre_CLOSUREKV_v3 | 2.1 | last meaningful line 0.8 h ago (534/534 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-4189049 | dsdv_slice_c1x_C__t1 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3125004 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 3.5 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-2054160 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-2575220 | kv3_pv_v3 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dplneg2-t1rs_e8 | dplneg2-t1rs_e8 | neg | 2.4 | repair_Violations best 17085 last 17085 rows 124 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | ot-rb-1791099-0-check | ot-rb-1791099-0-check | check | 0.5 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ot-rb-2384579-0-check | ot-rb-2384579-0-check | check | 1.3 | last meaningful line 0.7 h ago (6040/6040 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-438273-0-check | ot-rb-438273-0-check | check | 0.8 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1941811-12845 | 1941811 | stage2_queue.signoff-census | 1.4 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2287179-12164 | 2287179 | stage2_queue.signoff-census | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-2992048-22341 | 2992048 | stage2_queue.signoff-census | 1.2 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1-1439187 | s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mu_LP__t2-1874023 | s2eco-dp_dsdv_slice_lepw_mu_LP__t2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_gunit__t1-1814967 | s2eco-dp_gunit__t1 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hroot-1511368 | s2eco-dp_kv3_hroot | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_kv_leaf__t1-1455617 | s2eco-dp_ot_s81sl_kv_leaf__t1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-1232657 | s2eco-dp_ot_s81sl_leaf__t26 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_l1__cla2a78701-2446553 | s2eco-dp_slw_su_l1 | route | 0.3 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1719775_short_9430d63fbb | so_1719775_short_9430d63fbb | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | cdbpilot-kv512_A-1939887 | cdbpilot-kv512_A | pilot_grt | 2.7 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | cdbpilot-kv512_A0-1889254 | cdbpilot-kv512_A0 | pilot_grt | 2.8 | last meaningful line 0.7 h ago (191/192 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | cdbpilot-kv512_C-1941898 | cdbpilot-kv512_C | pilot_grt | 2.7 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | cdbpilot-kv512_D-1943950 | cdbpilot-kv512_D | pilot_grt | 2.7 | last meaningful line 0.3 h ago (85/85 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | closure-svc-lo-probe-G | closure-svc-lo-probe-G | grt | 2.1 | last meaningful line 0.5 h ago (46/47 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5n-2916804 | kv3_pv_v5n | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-3183140 | s2eco-dp_kv3_pv_v3n | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-58156 | s2eco-dp_kv3_pv_v3ne | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1516381 | s2eco-dp_ot_s81sl_leaf__t43 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-4033153 | dsdv_slice_c1x_C__t1 | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-3981949 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 4.4 | overflow best 0.1991 last 0.2422 rows 114 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2318687 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.0 | last meaningful line 1.0 h ago (51/51 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-2261840 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 5.0 | last meaningful line 0.5 h ago (53/53 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-2207720 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 5.0 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2374900 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 5.0 | last meaningful line 0.8 h ago (60/60 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3788608 | dsdv_slice_iq_C__t1 | 5_2_route | 2.6 | last meaningful line 1.0 h ago (258/258 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-4070157 | dsdv_slice_iq_C__t1 | 4_1_cts | 5.8 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-3576192 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.5 | last meaningful line 2.3 h ago (67/67 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-4063940 | dsdv_slice_lepe_mu_C__t1 | 3_4_place_resized | 4.4 | repair_Remaining best 119799 last 119799 rows 244 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-1259894 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.4 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-2775018 | kv3_pv_v6 | 5_1_grt | 2.9 | last meaningful line 1.2 h ago (1491/1508 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.5 | last meaningful line 1.5 h ago (447/1454 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-3064821-3311 | 3064821 | stage2_queue.signoff-census | 1.4 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | physloop-cong-ctl-3645752 | physloop-cong-ctl | 5_1_grt | 2.6 | last meaningful line 1.7 h ago (304/312 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | physloop-cong-halo-3644559 | physloop-cong-halo | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | physloop-cong-m11ctl-3643803 | physloop-cong-m11ctl | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (404/1415 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | physloop-cong-m9-3644987 | physloop-cong-m9 | 5_1_grt | 2.6 | last meaningful line 1.5 h ago (396/1405 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3480664 | s2eco-dp_ot_s81sl_leaf__t16 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-4015317 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-1525457 | s2eco-dp_ot_s81sl_leaf__t5 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-3392736 | s2eco-dp_ot_s81sl_leaf__t61 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | so_195764_pg_7107 | so_195764_pg_7107 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_63085_pg_91755 | so_63085_pg_91755 | - | 0.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2129215-1771 | 2129215 | run | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1129357-8196 | 1129357 | merged_1 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1935170-334 | 1935170 | run | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1851992_ff_87143 | so_1851992_ff_87143 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1851992_tt_87143 | so_1851992_tt_87143 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 83.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-1056787-20072 | 1056787 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1064625-23447 | 1064625 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1066796-28537 | 1066796 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1179571-20504 | 1179571 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1346625-20719 | 1346625 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1447337-23054 | 1447337 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1492840-19288 | 1492840 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1576129-3381 | 1576129 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1668520-9524 | 1668520 | - | 0.5 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | otc-1906605-32707 | 1906605 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1919121-15151 | 1919121 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2124791-21486 | 2124791 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2126616-10871 | 2126616 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2328804-23089 | 2328804 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2376336-11844 | 2376336 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2411924-37 | 2411924 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-304375-25870 | 304375 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-4017997-12657 | 4017997 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-477741-30960 | 477741 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-647720-17097 | 647720 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-784613-20024 | 784613 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-82701-12928 | 82701 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pvcd889288-390562 | s2eco-dp_col_h10_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-1685882 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-1326640 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-3383648 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv47efee8f-905967 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv637e5d47-1116347 | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv7a260fc0-721885 | s2eco-dp_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1929965_short_6ba0c1ce35 | so_1929965_short_6ba0c1ce35 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3641309 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 3.0 |  | KEEP: t6_live_e8/m11	S81-DSDV-PREFLOOR	COORD 12-19: t6 live-plan regen M11 arm moved t |  |
| epyc8 | otc-1441636-22584 | 1441636 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1745031-10337 | 1745031 | - | 1.5 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1856735-22528 | 1856735 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1881539-24665 | 1881539 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2128217-27550 | 2128217 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1716496 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd8c0565f-1896516 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-2904330 | s2eco-dp_col_h10_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-992274 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1712392 | s2eco-dp_col_h9_r0_p3__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv152ea348-1714517 | s2eco-dp_col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4108910d-1365227 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv461b5256-1711925 | s2eco-dp_col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1409967 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv58f6356d-1712531 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv6c1e320a-1714980 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1714872 | s2eco-dp_col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1376796 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvadb6c679-1715246 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc22584f3-1396045 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__cl87f3ff59-1722401 | s2eco-dp_col_h9_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-1717607 | s2eco-dp_col_h9_r2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv1aac64f0-1720960 | s2eco-dp_col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv7b8853b5-1718922 | s2eco-dp_col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pve171243a-1721651 | s2eco-dp_col_h9_r2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-3516109 | dsdv_slice_c1x_C__t1 | selrange | 1.5 |  | KEEP: t1x_strict/m9	S81-DSDV-PREFLOOR	COORD 12-19: strict M9 re-measure for exception  |  |
| epyc9 | otc-547791-12323 | 547791 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-548696-2451 | 548696 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-703687-28320 | 703687 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-705852-9912 | 705852 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-706109-8323 | 706109 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pv07945c1e-3292685 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2894168 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-3050866 | s2eco-dp_col_h10_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__cl8b686b3e-3086184 | s2eco-dp_col_h10_r2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__clac068e56-3127185 | s2eco-dp_col_h10_r2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3075600 | s2eco-dp_col_h9_r0_p3__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3421162 | s2eco-dp_col_h9_r0_p3__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p5__t1__pvbca8d846-3387721 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-2874182 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-3336774 | s2eco-dp_col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv2f96c04f-3095167 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv534ef85e-2944458 | s2eco-dp_col_h9_r1__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-2961064 | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-2621649 | s2eco-dp_col_h9_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3596296 | s2eco-dp_col_h9_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pv982ec12c-704285 | s2eco-dp_col_h9_r2__t1 | stage2_queue.signoff-census | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3598596 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-2118511 | col_h10_r0_p1__t1 | 5_1_grt | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1987450-16693 | 1987450 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2640441-1026 | 2640441 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2673137-21688 | 2673137 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2675285-8691 | 2675285 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2912677-14565 | 2912677 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2966803-1943 | 2966803 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3042327-21209 | 3042327 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3208795-23668 | 3208795 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3645634-29167 | 3645634 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-2253947 | s2eco-dp_col_h10_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-1489049 | s2eco-dp_col_h10_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-310306 | s2eco-dp_col_h10_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-3834163 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3818418 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-190521 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-264097 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe-3134947 | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-3671364 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-3181700 | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2997788 | s2eco-dp_col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-3517123 | s2eco-dp_col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-3615026 | s2eco-dp_col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-3204870 | s2eco-dp_col_h9_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-2498936 | s2eco-dp_col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 54.4 | last meaningful line 8.0 h ago (1393/2401 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 8.4 | drt_violations best 2964 last 2964 rows 9 | before-window best 130706, window best 2964 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc7 | dpkit-kv3_pv_v2e-365517 | kv3_pv_v2e | generate_abstract | 8.3 | last meaningful line 0.2 h ago (61/61 lines) | PROGRESS: log still growing |  |
| epyc9 | compassionate_wright | compassionate_wright | eco_f1 | 6.4 | last meaningful line 6.4 h ago (1/1 lines) | PROGRESS: computing (0.99 cores), quiet 6.44 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 10.7 | last meaningful line 10.5 h ago (193/193 lines) | PROGRESS: computing (0.98 cores), quiet 10.5 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
