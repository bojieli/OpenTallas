# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 72, 'NO-DATA': 26, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 27}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 38.8 | last meaningful line 19.0 h ago (287/1371 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 15.9 | drt_violations best 1 last 1 rows 53 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 82.8 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 26.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3745, window best 3121 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 72.9 | last meaningful line 10.1 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 10.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 76.4 | last meaningful line 63.2 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 63.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 76.4 | last meaningful line 62.4 h ago (282/1367 lines) | NO-PROGRESS: no new non-iteration log line for 62.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 16.5 | grt rounds 2 overflow 5:35691 -> 10:20129 | GRT-LABEL: DESIGN-FAIL: overflow 20129 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 15.8 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 8.8 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 25.8 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 25.9 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 20.1 | grt rounds 2 overflow 5:47975 -> 10:43292 | GRT-LABEL: DESIGN-FAIL: overflow 43292 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 20.3 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5759/5759 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (8624/8624 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | pregrt_ff_hold | 1.1 | repair_TNS best 315836 last 315836 rows 556 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-3374626 | cbx_q10 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5689/5690 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-3375248 | cbx_q10 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6060/6060 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | tt_setup_repair | 0.8 | repair_TNS best 1771.83 last 1771.83 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-3609208 | hd_lep0N_h | 4_1_cts | 0.2 | repair_Remaining best 382370 last 382370 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kit-1501243 | kit | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (1853/1859 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (7739/7739 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kit-1523025 | kit | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1534553 | kit | tt_setup_repair | 1.5 | repair_TNS best 250812 last 250812 rows 196 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kit-1562439 | kit | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | postcts_gate_TT | 2.9 | last meaningful line 0.0 h ago (42771/42771 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 9.2 | grt_hold_TNS best 1.04136e+06 last 1.04136e+06 rows 7 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6558/6558 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2842743 | np | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | np-2960193 | np | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 28.5 | drt_violations best 472394 last 472394 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-3590389 | ot_s81sl_leaf__t46 | postcts_gate_FF | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | abstract_exact | 9.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | np-3548623 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | np-3567348 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | np-3598244 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2401675-28099 | 2401675 | merged_18 | 1.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2404555-3830 | 2404555 | deck_pin | 1.3 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2535094-18992 | 2535094 | merged_1 | 1.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2537060-1034 | 2537060 | merged_13 | 1.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2779860-1429 | 2779860 | parent_only_2 | 0.9 | last meaningful line 0.0 h ago (1326/1326 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2798661-17109 | 2798661 | macros_only_6 | 0.9 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3467349-13293 | 3467349 | macros_only_9 | 0.3 | last meaningful line -0.0 h ago (818/818 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3547029-29697 | 3547029 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3646533-4195 | 3646533 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3879988-28493 | 3879988 | core_qfd_tile_nk_a0c | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | np-2820932 | np | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t0_11 | tiles_tiles_r23_T_t0_11 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_6 | tiles_tiles_r23_T_t17_6 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_6 | tiles_tiles_r23_T_t18_6 | drt | 0.1 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t1_6 | tiles_tiles_r23_T_t1_6 | drt | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t24_6 | tiles_tiles_r23_T_t24_6 | drt | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_4 | tiles_tiles_r23_T_t26_4 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_2 | tiles_tiles_r23_T_t2_2 | drt | 1.0 | last meaningful line 0.0 h ago (720/720 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_6 | tiles_tiles_r23_T_t7_6 | drt | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 23.3 | last meaningful line 1.2 h ago (1286/2311 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 26.8 | drt_violations best 89722 last 89722 rows 2 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | abstract_exact | 25.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 2.9 | repair_Viol best 238 last 238 rows 409 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156-3946592 | QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156 | 5_2_route | 3.0 | drt_violations best 2 last 2 rows 33 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | so_2753814_pg_56286 | so_2753814_pg_56286 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 35.1 | last meaningful line 1.8 h ago (1296/2326 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | postcts_gate_TT | 15.8 | last meaningful line 0.0 h ago (835/835 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 26.8 | drt_violations best 319971 last 319971 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-516938 | col_h9_r1__t1 | hat_gate_before_FF | 1.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | abstract_exact | 13.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kit-3907666 | kit | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7108/7108 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (8597/8597 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kit-4035194 | kit | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1261904 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | npkvhg-hooks-3589738 | npkvhg-hooks | pregrt_ff_hold | 0.9 | repair_TNS best 337.91 last 337.91 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | npkvhg-hooks-3589784 | npkvhg-hooks | hold_gate | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7290/7290 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 23.7 | last meaningful line 0.3 h ago (1305/1306 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 14.9 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kit-2450763 | kit | pregrt_ff_hold | 2.0 | repair_TNS best 234789 last 234789 rows 589 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kit-2577513 | kit | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (6523/6523 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair_grt | 24.4 | repair_Violations best 16 last 16 rows 99 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | np-3339949 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | np-3340477 | np | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | np-3674878 | np | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 29.4 | last meaningful line 0.0 h ago (3664/3664 lines) | YOUNG: evidence 4.2 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 29.4 | drt_violations best 123684 last 123684 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 19.8 | last meaningful line 0.3 h ago (1298/1299 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-kit-2261153 | kit | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 35.1 | last meaningful line 1.8 h ago (312/1321 lines) | YOUNG: evidence 2.8 h < 6 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-3863016 | sle_fw_v2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 10.9 | drt_violations best 13003 last 13003 rows 8 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 11.3 | last meaningful line 0.1 h ago (1605/1616 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | eco2-base-3048243 | eco2-base | signoff | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | eco2-base-4125137 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | np-3415491 | np | - | 0.8 |  | NO-DATA: no log found |  |
| intel1 | so_3653416_ff_87151 | so_3653416_ff_87151 | signoff | 0.5 |  | NO-DATA: empty log |  |
| intel1 | so_3653416_tt_87151 | so_3653416_tt_87151 | signoff | 0.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | postcts_gate_FF | 14.3 | last meaningful line 0.2 h ago (1631/1631 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | abstract_exact | 16.0 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 32.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 16.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 1.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 34.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 20.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 27.8 | drt_violations best 5366 last 6028 rows 26 | before-window best 14855, window best 5366 | PROGRESS: drt_violations improved 63.9 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 30.3 | drt_violations best 176 last 177 rows 40 | before-window best 1017, window best 176 | PROGRESS: drt_violations improved 82.7 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 39.6 | drt_violations best 94 last 94 rows 43 | before-window best 99, window best 94 | PROGRESS: drt_violations improved 5.1 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 21.9 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 26.5 | drt_violations best 8168 last 8168 rows 14 | before-window best 20157, window best 8168 | PROGRESS: drt_violations improved 59.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 26.5 | drt_violations best 7454 last 7454 rows 15 | before-window best 20157, window best 7454 | PROGRESS: drt_violations improved 63.0 % in window |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 26.4 | drt_violations best 12328 last 12328 rows 7 | before-window best 281423, window best 12328 | PROGRESS: drt_violations improved 95.6 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 26.7 | drt_violations best 12869 last 12869 rows 11 | before-window best 189376, window best 12869 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 24.0 | drt_violations best 2144 last 11000 rows 18 | before-window best 13302, window best 2144 | PROGRESS: drt_violations improved 83.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 35.1 | repair_TNS best 5586.51 last 5586.51 rows 13 | before-window best 6506.88, window best 5586.51 | PROGRESS: repair_TNS improved 14.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 23.7 | drt_violations best 17066 last 17066 rows 8 | before-window best 188235, window best 17066 | PROGRESS: drt_violations improved 90.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 23.7 | drt_violations best 14855 last 14855 rows 10 | before-window best 188235, window best 14855 | PROGRESS: drt_violations improved 92.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 8.7 | drt_violations best 19097 last 19097 rows 7 | before-window best 209909, window best 19097 | PROGRESS: drt_violations improved 90.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 26.2 | drt_violations best 15293 last 15293 rows 10 | before-window best 186938, window best 15293 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 26.1 | drt_violations best 15293 last 15293 rows 10 | before-window best 186938, window best 15293 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 33.2 | drt_violations best 242 last 242 rows 25 | before-window best 179018, window best 242 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 23.7 | drt_violations best 5056 last 5056 rows 16 | before-window best 60034, window best 5056 | PROGRESS: drt_violations improved 91.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 26.9 | drt_violations best 8949 last 8949 rows 14 | before-window best 45851, window best 8949 | PROGRESS: drt_violations improved 80.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 26.9 | drt_violations best 6839 last 12670 rows 18 | before-window best 15480, window best 6839 | PROGRESS: drt_violations improved 55.8 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 20.5 | drt_violations best 43 last 43 rows 27 | before-window best 1600, window best 43 | PROGRESS: drt_violations improved 97.3 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 35.2 | drt_violations best 20 last 20 rows 55 | before-window best 119753, window best 20 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 29.4 | drt_violations best 82084 last 82084 rows 2 | before-window best 295045, window best 82084 | PROGRESS: drt_violations improved 72.2 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 35.0 | drt_violations best 125045 last 125045 rows 4 | before-window best 176733, window best 125045 | PROGRESS: drt_violations improved 29.2 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 14.1 | drt_violations best 242 last 242 rows 16 | before-window best 130214, window best 242 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 32.0 | drt_violations best 7454 last 7454 rows 15 | before-window best 15209, window best 7454 | PROGRESS: drt_violations improved 51.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 20.3 | drt_violations best 504 last 2240 rows 18 | before-window best 125872, window best 504 | PROGRESS: drt_violations improved 99.6 % in window |  |
