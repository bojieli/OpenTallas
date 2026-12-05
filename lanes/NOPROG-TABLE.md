# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 18:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 66, 'NO-DATA': 9, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 36}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 36.6 | last meaningful line 16.7 h ago (287/1367 lines) | NO-PROGRESS: no new non-iteration log line for 16.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 20.9 | last meaningful line 7.8 h ago (1290/2322 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 80.5 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 24.4 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 70.7 | last meaningful line 7.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 7.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 74.2 | last meaningful line 61.4 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 61.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 74.1 | last meaningful line 60.6 h ago (282/1366 lines) | NO-PROGRESS: no new non-iteration log line for 60.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 14.3 | grt rounds 2 overflow 5:35691 -> 10:20129 | GRT-LABEL: DESIGN-FAIL: overflow 20129 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 13.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 6.6 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: overflow 69716 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 23.6 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 23.6 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 18.5 | grt rounds 2 overflow 5:62390 -> 10:62948 | GRT-LABEL: DESIGN-FAIL: overflow 62948 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 22.1 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 10.5 | grt rounds 2 overflow 5:71945 -> 10:50817 | GRT-LABEL: DESIGN-FAIL: overflow 50817 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 32.9 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 18.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-662353 | cbf_q00 | 3_3_place_gp | 0.5 | overflow best 0.3167 last 0.3171 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-634047 | cbn_q01 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.5413 last 0.5413 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-636316 | cbn_q11 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-1205179 | cbx_q10 | 2_1_floorplan | 0.1 | repair_Viol best 4612 last 4612 rows 309 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | abstract_exact | 22.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1177618 | hd_lep0N | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7379 last 0.7379 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-1192262 | hd_lep0N_h | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | pregrt_ff_hold | 2.6 | repair_TNS best 4439.92 last 4439.92 rows 109 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (263/1269 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 26.2 | last meaningful line 0.3 h ago (1304/1305 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | meas_c_FF | 7.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 5_2_route | 6.8 | last meaningful line 0.1 h ago (300/301 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | eco-abs-1225145 | eco-abs | generate_abstract | 0.2 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1161879-15036 | 1161879 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-356417-17504 | 356417 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-411135-29128 | 411135 | shorts | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-463939-26933 | 463939 | shorts | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-494958-17289 | 494958 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_643063_pg_97791 | so_643063_pg_97791 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | eco2-base-2423591 | eco2-base | signoff | 2.5 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | otc-2328987-24892 | 2328987 | signoff | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-3586570-11530 | 3586570 | signoff | 2.0 | last meaningful line 2.0 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | so_3040542_pg_35832 | so_3040542_pg_35832 | pg_check | 0.6 | last meaningful line 0.4 h ago (18/18 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | so_3046146_pg_88640 | so_3046146_pg_88640 | pg_check | 0.5 | last meaningful line 0.2 h ago (18/18 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t11_11 | tiles_tiles_r23_T_t11_11 | drt | 0.0 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_11 | tiles_tiles_r23_T_t18_11 | drt | 0.2 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_1 | tiles_tiles_r23_T_t21_1 | drt | 0.8 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t24_11 | tiles_tiles_r23_T_t24_11 | drt | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_23 | tiles_tiles_r23_T_t28_23 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_23 | tiles_tiles_r23_T_t3_23 | drt | 0.2 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_11 | tiles_tiles_r23_T_t5_11 | drt | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_4 | tiles_tiles_r23_T_t8_4 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 21.1 | last meaningful line 4.0 h ago (1288/2339 lines) | YOUNG: evidence 4.6 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 24.1 | drt_violations best 281423 last 281423 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 24.6 | last meaningful line 0.3 h ago (1302/1303 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | abstract_exact | 22.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3623301 | ot_s81_bftile__t1 | 5_2_route | 1.1 | drt_violations best 1110 last 1185 rows 30 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 0.7 | repair_Viol best 238 last 238 rows 40 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156-3946592 | QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (1147/1147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_31954_pg_23617 | so_31954_pg_23617 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_432075_pg_5289 | so_432075_pg_5289 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 32.9 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 13.5 | last meaningful line 0.7 h ago (1289/2323 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 24.6 | last meaningful line 0.3 h ago (1296/1297 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 21.4 | drt_violations best 47067 last 47067 rows 3 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 6.4 | drt_violations best 51038 last 51038 rows 3 | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 118953 last 118953 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-3589744 | kv3_hg_v1__r88f4bfb40 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-3589791 | kv3_hg_v1__r88f4bfb40 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 21.4 | last meaningful line 0.1 h ago (3833/3865 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 30.9 | drt_violations best 5436 last 5436 rows 6 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | postcts_gate_TT | 12.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_2_route | 8.9 | drt_violations best 296399 last 296399 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | postcts_gate_TT | 10.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1920716_ff_1538 | so_1920716_ff_1538 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | so_1920716_tt_1538 | so_1920716_tt_1538 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 27.1 | last meaningful line 1.2 h ago (1292/2310 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 27.2 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | postcts_gate_TT | 17.6 | last meaningful line 0.0 h ago (41804/41804 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 17.8 | last meaningful line 1.0 h ago (318/1324 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | abstract_exact | 32.8 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_2_route | 20.8 | drt_violations best 7691 last 7691 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | abstract_exact | 11.8 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 8.6 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | tt_setup_repair | 9.1 | repair_TNS best 10105.9 last 10105.9 rows 903 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 4.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 6_report | 13.5 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 11.8 | drt_violations best 130214 last 130214 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 181195 last 181195 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | postcts_gate_TT | 12.0 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 13.8 | drt_violations best 12890 last 12890 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | otc-1267852-4626 | 1267852 | - | 0.0 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 30.5 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 14.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-385957 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 32.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 17.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 25.6 | drt_violations best 6224 last 8015 rows 18 | before-window best 23509, window best 6224 | PROGRESS: drt_violations improved 73.5 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 28.5 | drt_violations best 5390 last 5390 rows 23 | before-window best 17066, window best 5390 | PROGRESS: drt_violations improved 68.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 35.0 | drt_violations best 4426 last 4426 rows 20 | before-window best 38707, window best 4426 | PROGRESS: drt_violations improved 88.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 28.1 | drt_violations best 176 last 176 rows 32 | before-window best 84604, window best 176 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 26.2 | drt_violations best 2240 last 2845 rows 26 | before-window best 5737, window best 2240 | PROGRESS: drt_violations improved 61.0 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 37.3 | drt_violations best 94 last 94 rows 42 | before-window best 101, window best 94 | PROGRESS: drt_violations improved 6.9 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 19.6 | drt_violations best 7 last 7 rows 34 | before-window best 93, window best 7 | PROGRESS: drt_violations improved 92.5 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 13.6 | drt_violations best 1 last 1 rows 53 | before-window best 131861, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 24.3 | drt_violations best 12869 last 12869 rows 11 | before-window best 189376, window best 12869 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 24.3 | drt_violations best 12869 last 12869 rows 11 | before-window best 189376, window best 12869 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | tt_setup_repair_grt | 14.0 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 24.4 | drt_violations best 17997 last 17997 rows 7 | before-window best 189376, window best 17997 | PROGRESS: drt_violations improved 90.5 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 24.1 | drt_violations best 6300 last 6300 rows 14 | before-window best 59761, window best 6300 | PROGRESS: drt_violations improved 89.5 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 23.7 | drt_violations best 33686 last 33686 rows 2 | before-window best 185879, window best 33686 | PROGRESS: drt_violations improved 81.9 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 21.8 | drt_violations best 3575 last 3575 rows 15 | before-window best 16279, window best 3575 | PROGRESS: drt_violations improved 78.0 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 15.2 | repair_TNS best 933.396 last 933.396 rows 110 | before-window best 31497.4, window best 933.396 | PROGRESS: repair_TNS improved 97.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 32.9 | grt_hold_TNS best 11620 last 11620 rows 5 | before-window best 20173.2, window best 11620 | PROGRESS: grt_hold_TNS improved 42.4 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 24.0 | drt_violations best 1634 last 1634 rows 14 | before-window best 166341, window best 1634 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 24.0 | drt_violations best 1581 last 1589 rows 23 | before-window best 166341, window best 1581 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 21.4 | drt_violations best 23509 last 23509 rows 4 | before-window best 188235, window best 23509 | PROGRESS: drt_violations improved 87.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 24.0 | drt_violations best 20018 last 20018 rows 5 | before-window best 186938, window best 20018 | PROGRESS: drt_violations improved 89.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 23.9 | drt_violations best 20018 last 20018 rows 5 | before-window best 186938, window best 20018 | PROGRESS: drt_violations improved 89.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 21.5 | drt_violations best 9708 last 9708 rows 11 | before-window best 186614, window best 9708 | PROGRESS: drt_violations improved 94.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 24.0 | drt_violations best 3454 last 3454 rows 23 | before-window best 12436, window best 3454 | PROGRESS: drt_violations improved 72.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 24.6 | drt_violations best 12819 last 12819 rows 11 | before-window best 186938, window best 12819 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 24.6 | drt_violations best 7525 last 7525 rows 15 | before-window best 20780, window best 7525 | PROGRESS: drt_violations improved 63.8 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 32.5 | drt_violations best 3 last 3 rows 51 | before-window best 5, window best 3 | PROGRESS: drt_violations improved 40.0 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 18.3 | drt_violations best 46 last 46 rows 23 | before-window best 13062, window best 46 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 31.8 | drt_violations best 120026 last 120026 rows 1 | before-window best 120026, window best 120026 | PROGRESS: drt_violations: active iteration at 48719 < best completed total 120026 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 32.9 | drt_violations best 18878 last 18878 rows 2 | before-window best 119753, window best 18878 | PROGRESS: drt_violations improved 84.2 % in window |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 27.1 | drt_violations best 80243 last 80243 rows 1 | before-window best 80243, window best 80243 | PROGRESS: drt_violations: active iteration at 28956 < best completed total 80243 (in-itera |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 27.2 | drt_violations best 295045 last 295045 rows 1 | before-window best 295045, window best 295045 | PROGRESS: drt_violations: active iteration at 175142 < best completed total 295045 (in-ite |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 32.8 | drt_violations best 125045 last 125045 rows 4 | before-window best 326620, window best 125045 | PROGRESS: drt_violations improved 61.7 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 29.8 | drt_violations best 71620 last 71620 rows 3 | before-window best 331169, window best 71620 | PROGRESS: drt_violations improved 78.4 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 29.8 | drt_violations best 9173 last 9173 rows 13 | before-window best 17997, window best 9173 | PROGRESS: drt_violations improved 49.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 18.1 | drt_violations best 1607 last 1607 rows 11 | before-window best 125872, window best 1607 | PROGRESS: drt_violations improved 98.7 % in window |  |
