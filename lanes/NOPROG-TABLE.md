# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'UNSIGNABLE': 2, 'GRT-LABEL': 19, 'YOUNG': 95, 'NO-DATA': 9, 'KEEP': 5, 'PROGRESS': 37}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 32.1 | last meaningful line 12.3 h ago (287/1354 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 10.7 | repair_Viol best 147 last 147 rows 148 | before-window best 147, window best 147 | NO-PROGRESS: repair_Viol best 147 vs 147 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REP-KV2 decides; never  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 28.4 | last meaningful line 16.0 h ago (1293/2342 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 28.4 | last meaningful line 14.2 h ago (1293/2344 lines) | NO-PROGRESS: no new non-iteration log line for 14.2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 76.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 19.9 | last meaningful line 0.0 h ago (57/57 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -496.97 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 21.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | UNSIGNABLE: 5_1_grt.log latest setup WNS -649.35 ps (< -300, gate TT >= -42); job age 21.7 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 69.7 | last meaningful line 57.8 h ago (281/1375 lines) | NO-PROGRESS: no new non-iteration log line for 57.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 69.6 | last meaningful line 57.0 h ago (282/1364 lines) | NO-PROGRESS: no new non-iteration log line for 57.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 72.7 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 72.6 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 21.0 | grt rounds 7 overflow 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 -> 35:875 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 5_1_grt | 9.5 | grt rounds 2 overflow 5:46315 -> 10:22071 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 16.6 | grt rounds 5 overflow 5:125823 -> 10:5751 -> 15:2393 -> 20:2191 -> 25:971 | GRT-LABEL: DESIGN-FAIL: overflow 5751 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 16.4 | grt rounds 3 overflow 5:123680 -> 10:6541 -> 15:2625 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 19.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 2.0 | grt rounds 3 overflow 5:53810 -> 10:1144 -> 15:660 | GRT-LABEL: DESIGN-FAIL: overflow 1144 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: overflow 46252 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:3981 -> 10:1004 | GRT-LABEL: DESIGN-FAIL: overflow 1004 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 8.2 | grt rounds 2 overflow 5:22286 -> 10:7255 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 19.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_1_grt | 4.4 | grt rounds 2 overflow 5:21943 -> 10:16098 | GRT-LABEL: DESIGN-FAIL: overflow 16098 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 14.0 | grt rounds 2 overflow 5:62390 -> 10:62948 | GRT-LABEL: DESIGN-FAIL: overflow 62948 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 19.0 | grt rounds 2 overflow 5:61471 -> 10:43444 | GRT-LABEL: DESIGN-FAIL: overflow 43444 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 17.6 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 6.0 | grt rounds 2 overflow 5:87007 -> 10:45784 | GRT-LABEL: DESIGN-FAIL: overflow 45784 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 13.3 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 28.4 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:6551 -> 10:3437 | GRT-LABEL: DESIGN-FAIL: overflow 3437 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | abstract_exact | 25.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_2_route | 18.2 | last meaningful line 0.1 h ago (1306/1307 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-337296 | serdes__t1 | tt_setup_repair | 1.0 | repair_Remaining best 267598 last 267598 rows 127 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-sle_su_c-964526 | sle_su_c | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2724 last 0.2724 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-1286392 | slw_fe_v2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (5425/5425 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-4128682 | cbx_q10 | 5_2_route | 6.8 | drt_violations best 2637 last 2637 rows 3 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 15.9 | last meaningful line 4.0 h ago (1293/2320 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 22.0 | last meaningful line 3.5 h ago (1291/2329 lines) | YOUNG: evidence 3.9 h < 6 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 5_2_route | 18.1 | drt_violations best 25477 last 25477 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 13.4 | drt_violations best 504 last 2240 rows 18 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (6137/6137 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | 5_2_route | 9.4 | drt_violations best 73 last 73 rows 13 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 9.4 | drt_violations best 2 last 2 rows 22 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | generate_abstract | 9.4 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-base-4017161 | eco2-base | signoff | 2.0 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | eco2-base-793727 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-1194992-24896 | 1194992 | macros_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 5_2_route | 9.2 | drt_violations best 103211 last 103211 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 5_2_route | 9.5 | drt_violations best 552 last 552 rows 6 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 19.8 | drt_violations best 46483 last 46483 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 19.8 | drt_violations best 46483 last 46483 rows 3 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_2_route | 13.1 | drt_violations best 23959 last 23959 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | 5_2_route | 9.8 | drt_violations best 48714 last 48714 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 5_2_route | 9.7 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | 5_2_route | 7.8 | drt_violations best 750 last 750 rows 10 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | eco2-base-3181631 | eco2-base | signoff | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | so_2785032_pg_91573 | so_2785032_pg_91573 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t11_21 | tiles_tiles_r23_T_t11_21 | drt | 0.0 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t19_22 | tiles_tiles_r23_T_t19_22 | drt | 0.0 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_15 | tiles_tiles_r23_T_t20_15 | drt | 0.2 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t22_1 | tiles_tiles_r23_T_t22_1 | drt | 0.3 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t22_21 | tiles_tiles_r23_T_t22_21 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_22 | tiles_tiles_r23_T_t2_22 | drt | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_21 | tiles_tiles_r23_T_t3_21 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_15 | tiles_tiles_r23_T_t4_15 | drt | 0.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_2_route | 11.4 | drt_violations best 10550 last 10550 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 11.9 | drt_violations best 161219 last 161219 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 11.7 | drt_violations best 125947 last 125947 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 16.6 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | postcts_gate_FF | 19.6 | last meaningful line 0.0 h ago (839/839 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 20.1 | last meaningful line 2.0 h ago (1289/2325 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_2_route | 19.5 | last meaningful line 0.5 h ago (1307/1308 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 19.9 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2956100 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 19.6 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 19.2 | last meaningful line 0.3 h ago (306/307 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | tt_setup_repair | 9.8 | repair_Viol best 142 last 142 rows 41 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 66.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 19.1 | drt_violations best 109727 last 109727 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 19.5 | drt_violations best 166341 last 166341 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 19.5 | drt_violations best 166341 last 166341 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 20.1 | last meaningful line 2.2 h ago (1287/2326 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 16.9 | last meaningful line 0.5 h ago (1284/1285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 16.9 | last meaningful line 0.5 h ago (1290/1291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 1.9 | last meaningful line 0.5 h ago (1284/1285 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 20.3 | drt_violations best 23959 last 23959 rows 2 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 19.5 | drt_violations best 104328 last 104328 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 19.5 | last meaningful line 0.7 h ago (1296/1297 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 19.4 | last meaningful line 0.7 h ago (1296/1297 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 19.4 | drt_violations best 23316 last 23316 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1037414 | col_h9_r2__t1 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1062119 | col_h9_r2__t1 | 5_2_route | 1.9 | last meaningful line 0.5 h ago (1282/1283 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1019732 | col_h9_r2__t1 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (1284/1285 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | tt_setup_repair_grt | 19.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (166/166 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 19.1 | repair_TNS best 312125 last 312125 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 9.5 | last meaningful line 0.0 h ago (287/289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3492356-3497 | 3492356 | signoff | 5.2 | last meaningful line 5.1 h ago (2/2 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_2_route | 17.1 | last meaningful line 0.2 h ago (1295/1296 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 26.4 | last meaningful line 0.1 h ago (1293/1294 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 17.0 | drt_violations best 186614 last 186614 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 20.1 | drt_violations best 63405 last 63405 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-421087 | col_h9_r2__t1 | 5_2_route | 2.1 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 5_1_grt | 5.5 | last meaningful line 0.5 h ago (272/1280 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | abstract_exact | 13.8 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 22.7 | last meaningful line 4.3 h ago (1288/2310 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 22.7 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 27.3 | last meaningful line 0.5 h ago (1297/1298 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 28.4 | last meaningful line 0.5 h ago (1303/1304 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 22.6 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 22.7 | last meaningful line 0.8 h ago (1298/1299 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_1_grt | 13.1 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 25.6 | drt_violations best 105159 last 105159 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 25.4 | drt_violations best 104899 last 104899 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | postcts_gate_FF | 16.3 | last meaningful line -0.0 h ago (72557/72557 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 4.6 | last meaningful line 0.3 h ago (9232/9232 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 84.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | otc-152540-4070 | 152540 | signoff | 3.4 | last meaningful line 3.3 h ago (2/2 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | so_1761799_ff_29228 | so_1761799_ff_29228 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel1 | so_1761799_tt_29228 | so_1761799_tt_29228 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 9.0 | drt_violations best 104233 last 104233 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_2_route | 9.4 | drt_violations best 64714 last 64714 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 7.3 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 25.3 | drt_violations best 331169 last 331169 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | tt_setup_repair_grt | 9.8 | repair_Violations best 115 last 115 rows 151 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 13.6 | drt_violations best 125872 last 125872 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_1_grt | 7.5 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 9.3 | last meaningful line 0.2 h ago (294/294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 5.1 | last meaningful line 0.8 h ago (7276/7276 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 12.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 26.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 27.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 13.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 18.1 | last meaningful line 5.3 h ago (1290/2325 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 21.1 | drt_violations best 17066 last 17066 rows 8 | before-window best 188235, window best 17066 | PROGRESS: drt_violations improved 90.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 24.0 | drt_violations best 12297 last 12297 rows 11 | before-window best 188235, window best 12297 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 21.0 | drt_violations best 6892 last 6892 rows 13 | before-window best 193428, window best 6892 | PROGRESS: drt_violations improved 96.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 30.7 | drt_violations best 20868 last 20868 rows 7 | before-window best 484697, window best 20868 | PROGRESS: drt_violations improved 95.7 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 23.8 | drt_violations best 2551 last 2551 rows 11 | before-window best 342227, window best 2551 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 21.9 | drt_violations best 3223 last 3223 rows 15 | before-window best 49041, window best 3223 | PROGRESS: drt_violations improved 93.4 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 33.1 | drt_violations best 99 last 99 rows 40 | before-window best 111, window best 99 | PROGRESS: drt_violations improved 10.8 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 15.4 | drt_violations best 46 last 46 rows 23 | before-window best 31820, window best 46 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 9.1 | drt_violations best 4 last 4 rows 45 | before-window best 89605, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 19.7 | drt_violations best 4123 last 4123 rows 28 | before-window best 102564, window best 4123 | PROGRESS: drt_violations improved 96.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 19.6 | drt_violations best 20144 last 20144 rows 4 | before-window best 193428, window best 20144 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 18.0 | drt_violations best 213 last 213 rows 13 | before-window best 59375, window best 213 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 18.0 | drt_violations best 7200 last 7200 rows 3 | before-window best 61651, window best 7200 | PROGRESS: drt_violations improved 88.3 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 19.0 | drt_violations best 188 last 188 rows 13 | before-window best 62762, window best 188 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 18.0 | drt_violations best 187 last 203 rows 30 | before-window best 114035, window best 187 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 18.1 | drt_violations best 48901 last 48901 rows 3 | before-window best 239535, window best 48901 | PROGRESS: drt_violations improved 79.6 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 17.3 | drt_violations best 13894 last 13894 rows 8 | before-window best 109995, window best 13894 | PROGRESS: drt_violations improved 87.4 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 14.7 | repair_TNS best 23139 last 23139 rows 33 | before-window best 37879.4, window best 23139 | PROGRESS: repair_TNS improved 38.9 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 9.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 0 last 0 rows 199 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 16.9 | last meaningful line 0.5 h ago (2366/3686 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 24.0 | drt_violations best 20 last 20 rows 34 | before-window best 119753, window best 20 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 14.0 | grt_overflow best 0 last 486 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 19.5 | drt_violations best 9792 last 9792 rows 9 | before-window best 176451, window best 9792 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 23.7 | drt_violations best 10626 last 10626 rows 11 | before-window best 59761, window best 10626 | PROGRESS: drt_violations improved 82.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 20.1 | drt_violations best 15788 last 15788 rows 7 | before-window best 180234, window best 15788 | PROGRESS: drt_violations improved 91.2 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | 5_1_grt | 8.3 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 28.0 | drt_violations best 3 last 3 rows 51 | before-window best 9, window best 3 | PROGRESS: drt_violations improved 66.7 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 13.8 | drt_violations best 9162 last 9162 rows 10 | before-window best 112479, window best 9162 | PROGRESS: drt_violations improved 91.9 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 66.2 | last meaningful line 3.4 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 22.6 | repair_Remaining best 62328 last 62328 rows 226 | before-window best 287328, window best 62328 | PROGRESS: repair_Remaining improved 78.3 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 20.0 | drt_violations best 168 last 192 rows 23 | before-window best 103214, window best 168 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 28.3 | drt_violations best 176733 last 176733 rows 2 | before-window best 326620, window best 176733 | PROGRESS: drt_violations improved 45.9 % in window |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 28.3 | drt_violations best 84494 last 84494 rows 1 | before-window best 84494, window best 84494 | PROGRESS: drt_violations: active iteration at 31578 < best completed total 84494 (in-itera |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 13.2 | drt_violations best 8508 last 8508 rows 11 | before-window best 40897, window best 8508 | PROGRESS: drt_violations improved 79.2 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 25.3 | drt_violations best 16899 last 16899 rows 9 | before-window best 62331, window best 16899 | PROGRESS: drt_violations improved 72.9 % in window |  |
