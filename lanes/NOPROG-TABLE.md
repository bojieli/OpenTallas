# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 20, 'UNSIGNABLE': 3, 'GRT-LABEL': 13, 'YOUNG': 194, 'NO-DATA': 3, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 37}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3337866 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3471036 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 20222.9 last 20222.9 rows 1 | before-window best 20222.9, window best 20222.9 | NO-PROGRESS: repair_TNS best 20222.9 vs 20222.9 before window: < 2 % in 2 h | CANCELLED |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 22.4 | last meaningful line 18.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 33.5 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 120562 last 120562 rows 1 | before-window best 120562, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | 5_1_grt | 6.9 | grt rounds 2 overflow 5:28604 -> 10:28143 | UNSIGNABLE: GRT overflow flat: overflow 28604 at iteration 5 -> 28143 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 25.8 | grt rounds 8 overflow 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 | UNSIGNABLE: GRT overflow flat: overflow 2699 at iteration 35 -> 2867 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 44364 last 44364 rows 1 | before-window best 44364, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 15.6 | last meaningful line 15.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-21403 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | pregrt_ff_hold | 11.3 | repair_TNS best 19623.5 last 19623.5 rows 1 | before-window best 19623.5, window best 19623.5 | NO-PROGRESS: repair_TNS best 19623.5 vs 19623.5 before window: < 2 % in 2 h | CANCELLED |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | pregrt_ff_hold | 8.6 | repair_TNS best 146677 last 146677 rows 1 | before-window best 146677, window best 146677 | NO-PROGRESS: repair_TNS best 146677 vs 146677 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (K2 decides; never auto- |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 11.3 | grt rounds 2 overflow 5:42958 -> 10:42873 | UNSIGNABLE: GRT overflow flat: overflow 42958 at iteration 5 -> 42873 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 15.7 | last meaningful line 15.3 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 59430.3 last 59430.3 rows 1 | before-window best 59430.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 34.0 | last meaningful line 21.6 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 21.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 19.2 | last meaningful line 14.5 h ago (285/1332 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 19.2 | last meaningful line 16.5 h ago (281/1343 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 19.1 | last meaningful line 15.5 h ago (282/1327 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 22.2 | last meaningful line 19.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 22.1 | last meaningful line 19.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:1535 -> 10:1372 | GRT-LABEL: DESIGN-FAIL: overflow 1372 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 11.2 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 11.2 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 29.0 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 15.4 | grt rounds 5 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 16.7 | grt rounds 5 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 -> 25:5720 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:73352 -> 10:48790 | GRT-LABEL: DESIGN-FAIL: overflow 48790 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 5_1_grt | 6.2 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:36866 -> 10:35491 | GRT-LABEL: DESIGN-FAIL: overflow 35491 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 8.9 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:45634 -> 10:30968 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (282/1286 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 87626.6 last 87626.6 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2264260 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8244 last 0.8472 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2454043 | col_h9_r1__t1 | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2816336 | col_h9_r1__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-527081 | col_h9_r1__t1 | tt_setup_repair | 1.3 | repair_TNS best 149981 last 149981 rows 84 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2800584 | col_h9_r1__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2510650 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.2295 last 0.2295 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-2705457 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.457 last 0.457 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-2746565 | col_h9_r1__t1 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (1289/1290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (1283/1284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_1_grt | 7.0 | repair_Remaining best 181031 last 181031 rows 7 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 5.0 | repair_TNS best 23305 last 23305 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-584791 | kv3_pv_v2n | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | pregrt_ff_hold | 4.9 | repair_TNS best 18795.1 last 18795.1 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2008404 | kv3_pv_v5ne | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7629 last 0.7764 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-2175482 | ot_s81sl_leaf__t6 | pregrt_ff_hold | 0.3 | repair_TNS best 4660.64 last 4660.64 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-2093003 | serdes__t3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (15411/15411 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | postcts_gate_TT | 7.5 | last meaningful line -0.0 h ago (11494/11494 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | 5_2_route | 6.9 | drt_violations best 2 last 2 rows 37 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | postcts_gate_FF | 3.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1175018 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9719 last 0.9719 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-976992 | svc_hi_dsdv_svc_rs__t1_rs | 3_5_place_dp | 1.1 | last meaningful line 0.3 h ago (69/69 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2-1101314 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.0 | overflow best 0.2264 last 0.2264 rows 43 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-893541 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1125163 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8829 last 0.8829 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.0 | overflow best 0.1998 last 0.1998 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1034242 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 1.0 | overflow best 0.7599 last 0.7599 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (270/1279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | hat_gate_after_FF | 4.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | tt_setup_repair | 4.6 | repair_TNS best 360.259 last 360.259 rows 400 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 5_1_grt | 6.3 | last meaningful line 0.5 h ago (1287/2294 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4568/4568 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-273532 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1996554 | col_h9_r0_p1__t1 | tt_setup_repair | 3.6 | repair_TNS best 187.897 last 187.897 rows 282 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 50153.8 last 50153.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-1721813 | col_h9_r0_p3__t1 | tt_setup_repair | 3.8 | repair_TNS best 834.912 last 834.912 rows 433 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-1476462 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-949447 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-807881 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 54758.7 last 54758.7 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3469416 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | tt_setup_repair_grt | 4.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | hat_gate_after_TT | 6.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (11790/11790 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | tt_setup_repair | 4.8 | repair_Viol best 778 last 778 rows 59 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | tt_setup_repair | 5.0 | repair_TNS best 14.189 last 14.189 rows 365 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | tt_setup_repair | 4.7 | repair_TNS best 2344.4 last 2344.4 rows 246 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 8.9 | last meaningful line 0.8 h ago (336/336 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | postcts_gate_FF | 5.7 | last meaningful line 0.0 h ago (922/922 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 5.6 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 9.5 | drt_violations best 102 last 121 rows 30 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-2857796 | ot_s81sl_leaf__t35 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | tt_setup_repair_grt | 5.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1431883 | ot_s81sl_leaf__t70 | 3_3_place_gp | 1.2 | overflow best 0.2978 last 0.5092 rows 180 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1566366 | ot_s81sl_leaf__t72 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (436/436 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t16-2653662 | serdes__t16 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 4.8 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 5.1 | drt_violations best 132973 last 132973 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | 6_report | 9.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t5_3 | tiles_head_r21_native_tiles_t5_3 | drt | 0.7 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | 5_2_route | 9.3 | last meaningful line 0.1 h ago (294/295 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | postcts_gate_TT | 34.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 8.5 | last meaningful line 0.5 h ago (1283/2292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3409488 | col_h10_r1__t1 | tt_setup_repair | 3.7 | repair_TNS best 30749.9 last 30749.9 rows 897 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2078265 | col_h9_r0_p4__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6399/6399 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-338353 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 30423.1 last 30423.1 rows 342 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-714508 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 11.892 last 11.892 rows 179 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-341939 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 54239.4 last 54239.4 rows 220 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2109111 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (71/84 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-414639 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 5683.6 last 5683.6 rows 242 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-205655 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2078021 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-445287 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 13846 last 13846 rows 3 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 1 last 1 rows 47 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | abstract_exact | 11.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 92958.7 last 92958.7 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-597313 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_2_route | 8.5 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6691/6691 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_2_route | 8.9 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | tt_setup_repair_grt | 15.3 | repair_Violations best 28 last 28 rows 53 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (12596/12596 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v1n-350253 | kv3_pv_v1n | 3_3_place_gp | 1.9 | overflow best 0.0985 last 0.0985 rows 42 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | pregrt_ff_hold | 9.0 | repair_TNS best 9750.82 last 9750.82 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (287/289 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | tt_setup_repair | 2.8 | last meaningful line 0.0 h ago (1296/1296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_2_route | 12.2 | last meaningful line 0.1 h ago (290/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5972/5972 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9685/9685 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t50__cl39451317-266208 | slice_station__t50 | postcts_gate_TT | 3.1 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | so_2764744_ff_11373 | so_2764744_ff_11373 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | so_2764744_tt_11373 | so_2764744_tt_11373 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | tt_setup_repair | 4.9 | repair_TNS best 18776.1 last 18776.1 rows 294 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 16917.6 last 16917.6 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_1_grt | 7.5 | last meaningful line 0.2 h ago (1288/2294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2841859 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-749135 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-430488 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-779178 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2735548 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (2320/3369 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (1200/1200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_1_grt | 7.6 | last meaningful line 0.2 h ago (1280/2293 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2787057 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2772801 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 713 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 6.1 | last meaningful line 1.7 h ago (318/1326 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | tt_setup_repair | 5.2 | repair_TNS best 3857.44 last 3857.44 rows 861 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | postcts_gate_TT | 5.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (6170/6170 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (5613/5613 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | eco-abs-2848414 | eco-abs | generate_abstract | 0.0 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 4.3 | last meaningful line 1.3 h ago (271/1280 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | tt_setup_repair | 4.4 | repair_TNS best 376.976 last 376.976 rows 214 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 13.3 | repair_Remaining best 85001 last 85001 rows 123 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_2_route | 22.8 | drt_violations best 20396 last 20396 rows 3 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_2_route | 25.3 | drt_violations best 152462 last 152462 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (3432/3432 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | stage_odb_guard | 5.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 89148.8 last 89148.8 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 76863.5 last 76863.5 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 101163 last 101163 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 57841 last 57841 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_host_e-3979498 | hd_host_e | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (259/1266 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | pregrt_ff_hold | 3.5 | repair_Violations best 6659 last 6659 rows 127 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.7 | last meaningful line 1.3 h ago (318/1325 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_2_route | 8.4 | drt_violations best 193959 last 193959 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | pregrt_ff_hold | 5.9 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | hat_gate_after_TT | 8.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 5_2_route | 12.1 | drt_violations best 79809 last 79809 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_1_grt | 7.4 | last meaningful line 0.7 h ago (1306/2880 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 5_2_route | 8.3 | drt_violations best 60946 last 60946 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | hold_after_tt_grt | 7.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-4150834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.9 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | eco2-base-3642373 | eco2-base | signoff | 4.1 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1885080 | col_h10_r1__t1 | tt_setup_repair | 0.8 | last meaningful line 0.0 h ago (757/757 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1941185 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.5 h ago (70/83 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 25.1 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2151422 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2777214 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4565 last 0.4582 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.1 h ago (1278/1279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 4_1_cts | 7.2 | last meaningful line 0.2 h ago (7995/7995 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (9836/9836 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.3 h ago (11021/11021 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.6 | last meaningful line 0.2 h ago (7779/7779 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_2_route | 5.1 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | pregrt_ff_hold | 5.5 | repair_TNS best 94797.9 last 94797.9 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (2830/2856 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 13.6 | drt_violations best 19719 last 19719 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-2177395 | slw_st_a_v2 | postcts_gate_TT | 0.5 | last meaningful line 0.0 h ago (478/478 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1301443 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.2 | last meaningful line 0.2 h ago (81/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | hat_gate_after_FF | 5.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | hat_gate_before_TT | 5.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | tt_setup_repair | 6.7 | repair_TNS best 43839.4 last 43839.4 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | pregrt_ff_hold | 9.2 | repair_TNS best 224446 last 224446 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-245641 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | tt_setup_repair_grt | 6.6 | repair_Remaining best 117923 last 117923 rows 69 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 4_1_cts | 10.6 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | pregrt_ff_hold | 13.3 | repair_TNS best 126346 last 126346 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | tt_setup_repair | 5.4 | repair_TNS best 11790.4 last 11790.4 rows 268 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (8446/8447 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | hat_gate_after_FF | 6.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | postcts_gate_FF | 4.7 | last meaningful line -0.0 h ago (25742/25742 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 17.2 | last meaningful line 0.3 h ago (300/301 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 8.4 | drt_violations best 129926 last 129926 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 9.8 | drt_violations best 15 last 15 rows 6 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_2_route | 8.9 | drt_violations best 291087 last 291087 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 4.4 | last meaningful line 2.3 h ago (314/1324 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 19.2 | last meaningful line 0.4 h ago (300/301 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 19.2 | last meaningful line 4.5 h ago (283/1324 lines) | YOUNG: evidence 5.1 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 19.1 | last meaningful line 4.0 h ago (284/1322 lines) | YOUNG: evidence 4.4 h < 6 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 19.2 | last meaningful line 3.8 h ago (287/1330 lines) | YOUNG: evidence 4.3 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 16.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 22.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 23.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 17.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 14.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | 5_2_route | 5.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-1275673 | col_h10_r2__t1 | 5_1_grt | 3.6 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 31.9 | repair_TNS best 45458.3 last 45458.3 rows 15 | before-window best 49732.1, window best 45458.3 | PROGRESS: repair_TNS improved 8.6 % in window |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 14.4 | drt_violations best 96578 last 96578 rows 5 | before-window best 332300, window best 96578 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2946658 | col_h10_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 26 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | tt_setup_repair | 8.7 | repair_TNS best 0 last 0 rows 891 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | pregrt_ff_hold | 9.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 23.5 | drt_violations best 1038 last 1038 rows 17 | before-window best 7523, window best 1038 | PROGRESS: drt_violations improved 86.2 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 23.7 | drt_violations best 3 last 3 rows 31 | before-window best 4186, window best 3 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1260356 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1539564 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 26.2 | drt_violations best 4261 last 4261 rows 16 | before-window best 9232, window best 4261 | PROGRESS: drt_violations improved 53.8 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 20.2 | drt_violations best 2519 last 2519 rows 23 | before-window best 3524, window best 2519 | PROGRESS: drt_violations improved 28.5 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2492000 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 5_1_grt | 5.5 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2501438 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 20.5 | drt_violations best 5 last 5 rows 46 | before-window best 29105, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 17.8 | drt_violations best 1 last 1 rows 54 | before-window best 462, window best 1 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 20.5 | drt_violations best 5 last 5 rows 47 | before-window best 29105, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 5_1_grt | 4.7 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 19.5 | drt_violations best 1 last 1 rows 51 | before-window best 22843, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 25.3 | drt_violations best 1133 last 1133 rows 16 | before-window best 9354, window best 1133 | PROGRESS: drt_violations improved 87.9 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2281978 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2082495 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-1952845 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | 5_1_grt | 8.6 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 5_1_grt | 5.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 17.2 | drt_violations best 1 last 1 rows 48 | before-window best 95085, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 16.9 | drt_violations best 4 last 4 rows 46 | before-window best 2126, window best 4 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | tt_setup_repair_grt | 17.7 | repair_Violations best 0 last 0 rows 58 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 17.2 | drt_violations best 1 last 1 rows 49 | before-window best 38253, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 25.5 | drt_violations best 5 last 5 rows 48 | before-window best 29, window best 5 | PROGRESS: drt_violations improved 82.8 % in window |  |
