# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 15:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'UNSIGNABLE': 1, 'GRT-LABEL': 19, 'NO-DATA': 12, 'YOUNG': 86, 'KEEP': 5, 'PROGRESS': 38}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 18.8 | last meaningful line 6.0 h ago (1290/2328 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 32.8 | last meaningful line 13.0 h ago (287/1356 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 29.1 | last meaningful line 16.8 h ago (1293/2343 lines) | NO-PROGRESS: no new non-iteration log line for 16.8 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 76.8 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 20.6 | repair_Violations best 3745 last 3796 rows 101 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 23.4 | repair_TNS best 24.003 last 24.003 rows 1 | before-window best 24.003, window best 24.003 | NO-PROGRESS: repair_TNS best 24.003 vs 24.003 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 70.4 | last meaningful line 58.4 h ago (281/1375 lines) | NO-PROGRESS: no new non-iteration log line for 58.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 70.4 | last meaningful line 57.6 h ago (282/1364 lines) | NO-PROGRESS: no new non-iteration log line for 57.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 73.5 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 73.3 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 21.7 | grt rounds 7 overflow 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 -> 35:875 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:46315 -> 10:22071 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 17.3 | grt rounds 5 overflow 5:125823 -> 10:5751 -> 15:2393 -> 20:2191 -> 25:971 | GRT-LABEL: DESIGN-FAIL: overflow 5751 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 17.1 | grt rounds 4 overflow 5:123680 -> 10:6541 -> 15:2625 -> 20:1905 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 20.4 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: overflow 46252 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:2144 -> 10:1575 | GRT-LABEL: DESIGN-FAIL: overflow 1575 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:2180 -> 10:1598 | GRT-LABEL: DESIGN-FAIL: overflow 1598 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 8.9 | grt rounds 2 overflow 5:22286 -> 10:7255 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 19.9 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:62390 -> 10:62948 | GRT-LABEL: DESIGN-FAIL: overflow 62948 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 18.4 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 6.7 | grt rounds 2 overflow 5:87007 -> 10:45784 | GRT-LABEL: DESIGN-FAIL: overflow 45784 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 5_1_grt | 6.3 | grt rounds 2 overflow 5:72555 -> 10:38219 | GRT-LABEL: DESIGN-FAIL: overflow 38219 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 29.1 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:3313 -> 10:3355 | GRT-LABEL: DESIGN-FAIL: overflow 3355 at round 10 > 1000 |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 5_1_grt | 10.6 | grt rounds 2 overflow 5:22286 -> 10:7255 | GRT-LABEL: DESIGN-FAIL: overflow 7255 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.3 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | merged_gds_drc | 25.9 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_2_route | 19.0 | drt_violations best 275467 last 275467 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-337296 | serdes__t1 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (295/1304 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1587282 | sle_fw_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-964526 | sle_su_c | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-1286392 | slw_fe_v2 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (5559/5559 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 16.6 | last meaningful line 4.8 h ago (1293/2323 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 22.7 | last meaningful line 4.3 h ago (1291/2334 lines) | YOUNG: evidence 4.6 h < 6 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 5_2_route | 18.8 | drt_violations best 5756 last 5756 rows 12 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 4.4 | last meaningful line 0.5 h ago (283/1291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | abstract_exact | 10.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 10.1 | drt_violations best 1 last 1 rows 47 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | eco2-base-1976215 | eco2-base | signoff | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-base-793727 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2005101-1833 | 2005101 | macros_only_9 | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2138370-16662 | 2138370 | witness | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1909472_ff_97202 | so_1909472_ff_97202 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | so_2001789_pg_93597 | so_2001789_pg_93597 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 5_2_route | 9.9 | drt_violations best 11317 last 11317 rows 3 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | generate_abstract | 10.3 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_2_route | 13.8 | drt_violations best 5026 last 5026 rows 9 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | generate_abstract | 10.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 5_2_route | 10.4 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | abstract_exact | 8.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | eco2-base-3181631 | eco2-base | signoff | 1.0 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t0_7 | tiles_tiles_r23_T_t0_7 | drt | 0.0 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_15 | tiles_tiles_r23_T_t10_15 | drt | 0.1 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t13_1 | tiles_tiles_r23_T_t13_1 | drt | 0.7 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_16 | tiles_tiles_r23_T_t18_16 | drt | 0.2 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t1_15 | tiles_tiles_r23_T_t1_15 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_16 | tiles_tiles_r23_T_t20_16 | drt | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t27_21 | tiles_tiles_r23_T_t27_21 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_1 | tiles_tiles_r23_T_t7_1 | drt | 0.6 | last meaningful line 0.0 h ago (663/663 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 12.6 | drt_violations best 161219 last 161219 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 12.4 | drt_violations best 125947 last 125947 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 17.3 | last meaningful line 0.3 h ago (1288/2294 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 20.4 | last meaningful line 0.2 h ago (1162/1162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 20.8 | last meaningful line 2.7 h ago (1289/2331 lines) | YOUNG: evidence 3.9 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_2_route | 20.3 | drt_violations best 158165 last 158165 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2956100 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 20.3 | last meaningful line 0.7 h ago (294/295 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 19.9 | last meaningful line 0.5 h ago (310/311 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | pregrt_ff_hold | 10.5 | repair_TNS best 148534 last 148534 rows 1333 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 66.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 19.8 | drt_violations best 109727 last 109727 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 20.2 | drt_violations best 166341 last 166341 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 20.2 | drt_violations best 166341 last 166341 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 9.8 | last meaningful line 0.7 h ago (1287/2307 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 2.7 | last meaningful line 2.0 h ago (1287/2316 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 20.8 | last meaningful line 3.0 h ago (1287/2332 lines) | YOUNG: evidence 3.5 h < 6 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 17.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 17.7 | last meaningful line 0.4 h ago (1296/1297 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 21.0 | drt_violations best 5580 last 5580 rows 5 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 20.2 | drt_violations best 24274 last 24274 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 20.2 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 20.1 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1037414 | col_h9_r2__t1 | 5_2_route | 2.7 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1062119 | col_h9_r2__t1 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1019732 | col_h9_r2__t1 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (278/1282 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 19.8 | repair_TNS best 312125 last 312125 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | otc-3492356-3497 | 3492356 | signoff | 5.9 | last meaningful line 5.8 h ago (2/2 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_2_route | 17.8 | drt_violations best 116418 last 116418 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 27.2 | last meaningful line 0.3 h ago (1299/1300 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 6_report | 24.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 14.7 | repair_Remaining best 81927 last 81927 rows 162 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 17.7 | drt_violations best 60034 last 60034 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 20.9 | drt_violations best 45851 last 45851 rows 3 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-421087 | col_h9_r2__t1 | 5_2_route | 2.9 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_1_grt | 5.1 | last meaningful line 0.7 h ago (303/1313 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_2457259_ff_69272 | so_2457259_ff_69272 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | so_2457259_tt_69272 | so_2457259_tt_69272 | signoff | 0.5 |  | NO-DATA: empty log |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 23.5 | last meaningful line 5.0 h ago (1288/2313 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 23.4 | last meaningful line 0.8 h ago (1286/2294 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 28.1 | last meaningful line 0.5 h ago (1301/1302 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 29.2 | last meaningful line 0.8 h ago (1305/1306 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 23.4 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 23.4 | last meaningful line 0.5 h ago (1302/1303 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_1_grt | 13.8 | last meaningful line 0.3 h ago (1282/2292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_2_route | 17.0 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_2_route | 8.1 | drt_violations best 46253 last 46253 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 5.3 | last meaningful line 0.2 h ago (9263/9263 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 85.2 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | otc-152540-4070 | 152540 | signoff | 4.1 | last meaningful line 4.1 h ago (2/2 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | so_1761799_ff_29228 | so_1761799_ff_29228 | signoff | 1.0 |  | NO-DATA: empty log |  |
| intel1 | so_1761799_tt_29228 | so_1761799_tt_29228 | signoff | 1.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 9.8 | drt_violations best 104233 last 104233 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_2_route | 10.1 | drt_violations best 10534 last 10534 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (279/280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 26.0 | drt_violations best 331169 last 331169 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_1_grt | 8.3 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 10.0 | last meaningful line 0.1 h ago (301/302 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 5.8 | last meaningful line 1.5 h ago (7276/7276 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 13.4 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 27.0 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 10.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 28.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 14.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 14855 last 14855 rows 10 | before-window best 188235, window best 14855 | PROGRESS: drt_violations improved 92.1 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 24.7 | drt_violations best 8837 last 8837 rows 13 | before-window best 188235, window best 8837 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 5318 last 5318 rows 15 | before-window best 59761, window best 5318 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 31.5 | drt_violations best 18082 last 18082 rows 9 | before-window best 484697, window best 18082 | PROGRESS: drt_violations improved 96.3 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 24.6 | drt_violations best 630 last 630 rows 15 | before-window best 342227, window best 630 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 22.7 | drt_violations best 3047 last 3047 rows 16 | before-window best 14238, window best 3047 | PROGRESS: drt_violations improved 78.6 % in window |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 14.2 | drt_violations best 35 last 35 rows 26 | before-window best 125872, window best 35 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 33.8 | drt_violations best 99 last 99 rows 40 | before-window best 110, window best 99 | PROGRESS: drt_violations improved 10.0 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 16.1 | drt_violations best 46 last 46 rows 23 | before-window best 13062, window best 46 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 20.5 | drt_violations best 20157 last 20157 rows 5 | before-window best 189376, window best 20157 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 20.5 | drt_violations best 20157 last 20157 rows 5 | before-window best 189376, window best 20157 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 9.8 | drt_violations best 4 last 4 rows 48 | before-window best 19481, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_2_route | 12.2 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 20.7 | drt_violations best 189376 last 189376 rows 1 | before-window best 189376, window best 189376 | PROGRESS: drt_violations: active iteration at 155023 < best completed total 189376 (in-ite |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 20.3 | drt_violations best 14976 last 14976 rows 6 | before-window best 193428, window best 14976 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 18.8 | drt_violations best 184 last 184 rows 24 | before-window best 61651, window best 184 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 18.8 | drt_violations best 5673 last 5673 rows 5 | before-window best 239535, window best 5673 | PROGRESS: drt_violations improved 97.6 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 18.0 | drt_violations best 13302 last 13302 rows 9 | before-window best 109995, window best 13302 | PROGRESS: drt_violations improved 87.9 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 15.4 | repair_TNS best 18858 last 18858 rows 46 | before-window best 37879.4, window best 18858 | PROGRESS: repair_TNS improved 50.2 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 11.5 | repair_TNS best 25046.7 last 25046.7 rows 12 | before-window best 31497.4, window best 25046.7 | PROGRESS: repair_TNS improved 20.5 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 29.1 | last meaningful line 0.5 h ago (2371/3760 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 20.1 | drt_violations best 6312 last 6312 rows 8 | before-window best 101422, window best 6312 | PROGRESS: drt_violations improved 93.8 % in window |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 17.7 | last meaningful line 0.1 h ago (3795/3820 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 20.3 | drt_violations best 8714 last 8714 rows 10 | before-window best 176451, window best 8714 | PROGRESS: drt_violations improved 95.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 24.5 | drt_violations best 6892 last 6892 rows 13 | before-window best 59761, window best 6892 | PROGRESS: drt_violations improved 88.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 20.9 | drt_violations best 15480 last 15480 rows 8 | before-window best 180234, window best 15480 | PROGRESS: drt_violations improved 91.4 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 28.7 | drt_violations best 3 last 3 rows 51 | before-window best 8, window best 3 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 14.5 | drt_violations best 1600 last 1600 rows 13 | before-window best 112479, window best 1600 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 66.9 | last meaningful line 4.1 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 26.4 | drt_violations best 105159 last 105159 rows 1 | before-window best 105159, window best 105159 | PROGRESS: drt_violations: active iteration at 40781 < best completed total 105159 (in-iter |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 26.1 | drt_violations best 104899 last 104899 rows 1 | before-window best 104899, window best 104899 | PROGRESS: drt_violations: active iteration at 40603 < best completed total 104899 (in-iter |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 20.7 | drt_violations best 168 last 190 rows 37 | before-window best 103214, window best 168 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 29.0 | drt_violations best 176733 last 176733 rows 2 | before-window best 326620, window best 176733 | PROGRESS: drt_violations improved 45.9 % in window |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 29.0 | drt_violations best 84494 last 84494 rows 1 | before-window best 84494, window best 84494 | PROGRESS: drt_violations: active iteration at 16874 < best completed total 84494 (in-itera |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 14.0 | drt_violations best 6666 last 6666 rows 12 | before-window best 40897, window best 6666 | PROGRESS: drt_violations improved 83.7 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 26.0 | drt_violations best 15209 last 15209 rows 10 | before-window best 46483, window best 15209 | PROGRESS: drt_violations improved 67.3 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 14.3 | drt_violations best 125872 last 125872 rows 1 | before-window best 125872, window best 125872 | PROGRESS: drt_violations: active iteration at 67132 < best completed total 125872 (in-iter |  |
