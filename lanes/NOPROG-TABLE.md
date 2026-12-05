# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 13, 'YOUNG': 61, 'NO-DATA': 14, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 40.1 | last meaningful line 20.7 h ago (287/1373 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 84.0 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 27.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | hat_gate_before_TT | 25.6 | last meaningful line 0.1 h ago (81/81 lines) | UNSIGNABLE: tt_setup_keep.log latest setup WNS -381.73 ps (< -300, gate TT >= -42); job age  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 74.2 | last meaningful line 11.4 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 11.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 77.7 | last meaningful line 64.2 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 64.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 77.6 | last meaningful line 63.4 h ago (282/1367 lines) | NO-PROGRESS: no new non-iteration log line for 63.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | 5_1_grt | 2.1 | grt rounds 2 overflow 5:24350 -> 10:11060 | GRT-LABEL: DESIGN-FAIL: overflow 11060 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1534553 | kit | 5_1_grt | 2.8 | grt rounds 2 overflow 5:19364 -> 10:14871 | GRT-LABEL: DESIGN-FAIL: overflow 14871 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 17.8 | grt rounds 2 overflow 5:22785 -> 10:17856 | GRT-LABEL: DESIGN-FAIL: overflow 17856 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 17.0 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 10.1 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 27.1 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:46844 -> 10:1463 | GRT-LABEL: DESIGN-FAIL: overflow 1463 at round 10 > 1000 |  |
| epyc9 | dpkit-kit-2577513 | kit | 5_1_grt | 3.2 | grt rounds 2 overflow 5:21569 -> 10:2168 | GRT-LABEL: DESIGN-FAIL: overflow 2168 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 27.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kit-2261153 | kit | 5_1_grt | 3.2 | grt rounds 2 overflow 5:6551 -> 10:3437 | GRT-LABEL: DESIGN-FAIL: overflow 3437 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 21.3 | grt rounds 2 overflow 5:47975 -> 10:43292 | GRT-LABEL: DESIGN-FAIL: overflow 43292 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 36.4 | grt rounds 2 overflow 5:51776 -> 10:49083 | GRT-LABEL: DESIGN-FAIL: overflow 49083 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 21.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (282/1293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | tt_setup_repair | 1.7 | repair_TNS best 195657 last 195657 rows 47 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | pregrt_ff_hold | 1.2 | repair_TNS best 61318.5 last 61318.5 rows 786 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-3374626 | cbx_q10 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-3375248 | cbx_q10 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (835/852 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-653270 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3832/3832 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-3609208 | hd_lep0N_h | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (56/57 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-838520 | hd_lep0N_h | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1501243 | kit | postcts_gate_TT | 3.2 | last meaningful line -0.0 h ago (37012/37012 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (2041/2041 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kit-1523025 | kit | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (756/770 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (9315/9315 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 5_2_route | 4.1 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | postcts_gate_TT | 6.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 10.5 | repair_TNS best 839558 last 839558 rows 13 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (2096/2111 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2960193 | np | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-1340251 | sle_su_l1 | 3_3_place_gp | 0.2 | overflow best 0.4686 last 0.4726 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | eco2-base-873027 | eco2-base | signoff | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1146910-16889 | 1146910 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1160515-27252 | 1160515 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1392629-29929 | 1392629 | deck_pin | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_3 | tiles_tiles_r23_T_t10_3 | drt | 0.4 | last meaningful line 0.0 h ago (591/591 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_3 | tiles_tiles_r23_T_t18_3 | drt | 0.4 | last meaningful line 0.0 h ago (535/535 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t19_13 | tiles_tiles_r23_T_t19_13 | drt | 0.0 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t19_3 | tiles_tiles_r23_T_t19_3 | drt | 0.2 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t19_6 | tiles_tiles_r23_T_t19_6 | drt | 0.0 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_3 | tiles_tiles_r23_T_t20_3 | drt | 0.1 | last meaningful line 0.0 h ago (487/487 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t25_6 | tiles_tiles_r23_T_t25_6 | drt | 0.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t6_13 | tiles_tiles_r23_T_t6_13 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbx_q10__cl89936551-582224 | cbx_q10 | pregrt_ff_hold | 0.5 | repair_TNS best 63515.8 last 63515.8 rows 420 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 24.6 | last meaningful line 2.5 h ago (1286/2329 lines) | YOUNG: evidence 2.8 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 28.1 | drt_violations best 11082 last 11082 rows 5 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-1124807 | ot_s81sl_leaf__t46 | postcts_gate_TT | 0.3 | last meaningful line 0.0 h ago (1062/1062 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | abstract_exact | 27.2 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | kvcore-kit_e50_pad_-1352019 | kvcore-kit_e50_pad_ | 5_2_route | 0.2 | drt_violations best 6149 last 6149 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 4.2 | repair_TNS best 224078 last 224078 rows 15 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 36.4 | last meaningful line 3.0 h ago (1296/2336 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 17.0 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 28.1 | drt_violations best 93867 last 93867 rows 2 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-kit-3907666 | kit | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (1924/1964 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (274/1280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | tt_setup_repair_grt | 3.2 | repair_Viol best 40 last 40 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kit-3936915 | kit | tt_setup_repair | 3.2 | repair_TNS best 82753.2 last 82753.2 rows 157 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kit-4035194 | kit | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (280/1288 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 0.6 | repair_Violations best 5716 last 5716 rows 113 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 0.6 | repair_Violations best 5753 last 5753 rows 112 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | np-1260963 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1261904 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 24.9 | drt_violations best 187277 last 187277 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 16.2 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kit-2450763 | kit | tt_setup_repair_grt | 3.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 2.4 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7105/7105 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_2_route | 30.6 | last meaningful line 0.1 h ago (1164/1164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 30.7 | drt_violations best 123684 last 123684 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | merged_gds_drc | 36.4 |  | NO-DATA: empty log |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 21.1 | drt_violations best 105585 last 105585 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1381397 | sle_fw_v2 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 12.6 | last meaningful line 0.2 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-1375109 | slw_su_l1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | eco-abs-1508351 | eco-abs | generate_abstract | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-668377-8473 | 668377 | signoff | 0.6 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 9.7 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 15.5 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | generate_abstract | 34.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 17.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 3.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 35.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 21.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | tt_setup_repair_grt | 2.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 31.8 | drt_violations best 176 last 177 rows 43 | before-window best 218, window best 176 | PROGRESS: drt_violations improved 19.3 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 41.1 | drt_violations best 94 last 94 rows 43 | before-window best 94, window best 94 | PROGRESS: drt_violations: active iteration at 80 < best completed total 94 (in-iteration D |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 23.4 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 27.8 | drt_violations best 6777 last 6777 rows 16 | before-window best 17997, window best 6777 | PROGRESS: drt_violations improved 62.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 27.8 | drt_violations best 6777 last 6777 rows 16 | before-window best 17499, window best 6777 | PROGRESS: drt_violations improved 61.3 % in window |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 27.6 | drt_violations best 4152 last 4748 rows 18 | before-window best 281423, window best 4152 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 27.9 | drt_violations best 8168 last 8168 rows 14 | before-window best 189376, window best 8168 | PROGRESS: drt_violations improved 95.7 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 25.3 | drt_violations best 2144 last 2983 rows 20 | before-window best 8909, window best 2144 | PROGRESS: drt_violations improved 75.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 36.4 | repair_TNS best 3106.89 last 3106.89 rows 13 | before-window best 3725.12, window best 3106.89 | PROGRESS: repair_TNS improved 16.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 24.9 | drt_violations best 14855 last 14855 rows 10 | before-window best 188235, window best 14855 | PROGRESS: drt_violations improved 92.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 24.9 | drt_violations best 10277 last 10277 rows 12 | before-window best 188235, window best 10277 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 9.9 | drt_violations best 17217 last 17217 rows 9 | before-window best 209909, window best 17217 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 27.5 | drt_violations best 10481 last 10481 rows 12 | before-window best 186938, window best 10481 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 27.4 | drt_violations best 12819 last 12819 rows 11 | before-window best 186938, window best 12819 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 34.4 | drt_violations best 48 last 49 rows 42 | before-window best 179018, window best 48 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 25.0 | drt_violations best 4685 last 4685 rows 23 | before-window best 19436, window best 4685 | PROGRESS: drt_violations improved 75.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 28.1 | drt_violations best 6923 last 6923 rows 16 | before-window best 18562, window best 6923 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 28.1 | drt_violations best 6036 last 6036 rows 23 | before-window best 12072, window best 6036 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 21.8 | drt_violations best 11 last 11 rows 30 | before-window best 122, window best 11 | PROGRESS: drt_violations improved 91.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 30.7 | drt_violations best 9280 last 9280 rows 4 | before-window best 295045, window best 9280 | PROGRESS: drt_violations improved 96.9 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 36.3 | drt_violations best 118653 last 118653 rows 5 | before-window best 159184, window best 118653 | PROGRESS: drt_violations improved 25.5 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 15.3 | drt_violations best 89 last 89 rows 25 | before-window best 130214, window best 89 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 33.3 | drt_violations best 6777 last 6777 rows 16 | before-window best 12869, window best 6777 | PROGRESS: drt_violations improved 47.3 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 21.6 | drt_violations best 35 last 35 rows 25 | before-window best 21920, window best 35 | PROGRESS: drt_violations improved 99.8 % in window |  |
