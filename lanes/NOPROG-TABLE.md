# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 24, 'UNSIGNABLE': 4, 'GRT-LABEL': 22, 'YOUNG': 184, 'NO-DATA': 5, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 39}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-906602 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 21.4 | last meaningful line 17.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 32.8 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 21888.1 last 21888.1 rows 1 | before-window best 21888.1, window best 21888.1 | NO-PROGRESS: repair_TNS best 21888.1 vs 21888.1 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 6954.72 last 6954.72 rows 1 | before-window best 6954.72, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2767856 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2862558 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3840540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.7 | overflow best 0.2983 last 0.488 rows 1961 | before-window best 0.2983, window best 0.4373 | NO-PROGRESS: overflow best 0.4373 vs 0.2983 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 103236 last 103236 rows 1 | before-window best 103236, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | tt_setup_repair_grt | 10.2 | repair_Violations best 106 last 338 rows 48 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -338.43 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 14.6 | last meaningful line 14.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2910520 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 33848 last 33848 rows 1 | before-window best 33848, window best 33848 | NO-PROGRESS: repair_TNS best 33848 vs 33848 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | tt_setup_repair_grt | 25.2 | repair_Viol best 2677 last 2677 rows 23 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -729.98 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-819690 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 172405 last 172405 rows 1 | before-window best 172405, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pv_v6n-3602341 | kv3_pv_v6n | tt_setup_repair | 4.0 | repair_TNS best 223621 last 223621 rows 41 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -334.97 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 10.1 | grt rounds 2 overflow 5:42958 -> 10:42873 | UNSIGNABLE: GRT overflow flat: overflow 42958 at iteration 5 -> 42873 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 12.2 | last meaningful line 7.5 h ago (285/1321 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 14.4 | last meaningful line 14.0 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 32.7 | last meaningful line 21.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 18.2 | last meaningful line 13.5 h ago (285/1330 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 18.2 | last meaningful line 15.5 h ago (281/1342 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 18.1 | last meaningful line 14.5 h ago (282/1326 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 21.2 | last meaningful line 18.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 21.1 | last meaningful line 18.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 6.9 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:2498 -> 10:2131 | GRT-LABEL: DESIGN-FAIL: overflow 2131 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:28151 -> 10:22513 | GRT-LABEL: DESIGN-FAIL: overflow 22513 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:28151 -> 10:22513 | GRT-LABEL: DESIGN-FAIL: overflow 22513 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 33.5 | grt rounds 2 overflow 5:1098 -> 10:1046 | GRT-LABEL: DESIGN-FAIL: overflow 1046 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:18006 -> 10:16035 | GRT-LABEL: DESIGN-FAIL: overflow 16035 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 24.8 | grt rounds 7 overflow 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 28.2 | grt rounds 6 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 14.7 | grt rounds 5 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 15.9 | grt rounds 5 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 -> 25:5720 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:73352 -> 10:48790 | GRT-LABEL: DESIGN-FAIL: overflow 48790 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 5_1_grt | 5.4 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1085335 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:34348 -> 10:33478 | GRT-LABEL: DESIGN-FAIL: overflow 33478 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:36866 -> 10:35491 | GRT-LABEL: DESIGN-FAIL: overflow 35491 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3255297 | ot_s81sl_leaf__t45 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:53612 -> 10:22936 | GRT-LABEL: DESIGN-FAIL: overflow 22936 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:1759 -> 10:1550 | GRT-LABEL: DESIGN-FAIL: overflow 1550 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:2016 -> 10:1643 | GRT-LABEL: DESIGN-FAIL: overflow 1643 at round 10 > 1000 |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:23871 -> 10:1786 | GRT-LABEL: DESIGN-FAIL: overflow 1786 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 7.9 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:45634 -> 10:30968 | GRT-LABEL: DESIGN-FAIL: overflow 30968 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | tt_setup_repair | 0.9 | repair_TNS best 187513 last 187513 rows 153 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8300/8300 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | tt_setup_repair | 2.5 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-945059 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4567 last 0.4583 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3337866 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3471036 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.0 h ago (1149/1149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | hat_gate_after_TT | 7.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 4.0 | repair_TNS best 63611.2 last 63611.2 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2n-584791 | kv3_pv_v2n | 2_1_floorplan | 0.3 | repair_Viol best 128 last 128 rows 111 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | tt_setup_repair | 3.9 | repair_TNS best 2542.06 last 2542.06 rows 635 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-2699020 | sle_ctl | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | hat_gate_after_TT | 6.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | 5_2_route | 5.9 | drt_violations best 713 last 713 rows 7 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | hat_gate_before_FF | 2.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-976992 | svc_hi_dsdv_svc_rs__t1_rs | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-893541 | svc_hi_dsdv_svc_rs__t2_att | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 1_synth | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1034242 | svc_hi_dsdv_svc_rs__t5_att | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-4015633 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | tt_setup_repair | 3.8 | repair_TNS best 62402.7 last 62402.7 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1508440 | col_h10_r1__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-273532 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 120562 last 120562 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 14040.2 last 14040.2 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 50153.8 last 50153.8 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-1721813 | col_h9_r0_p3__t1 | tt_setup_repair | 3.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2009365 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.2578 last 0.2578 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-1476462 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-949447 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-807881 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | postcts_gate_TT | 5.5 | last meaningful line 0.0 h ago (445/445 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2275758 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | tt_setup_repair_grt | 5.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | pregrt_ff_hold | 8.7 | repair_TNS best 116184 last 116184 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | tt_setup_repair | 4.0 | repair_TNS best 918.831 last 918.831 rows 278 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | tt_setup_repair | 4.3 | repair_TNS best 1555.48 last 1555.48 rows 138 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | tt_setup_repair | 4.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 8.2 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (1888/1894 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | hat_gate_after_TT | 4.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 8.8 | drt_violations best 163 last 163 rows 13 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-1490110 | ot_s81sl_leaf__t35 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-1665577 | ot_s81sl_leaf__t46 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-3074442 | ot_s81sl_leaf__t52 | 5_1_grt | 4.9 | last meaningful line 0.8 h ago (281/1290 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1039718 | ot_s81sl_leaf__t70 | 3_3_place_gp | 0.7 | overflow best 0.2617 last 0.2617 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1431883 | ot_s81sl_leaf__t70 | 3_3_place_gp | 0.5 | overflow best 0.6388 last 0.6418 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3086742 | ot_s81sl_leaf__t70 | 5_1_grt | 4.9 | last meaningful line 0.3 h ago (281/1287 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1566366 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | postcts_gate_FF | 4.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | postcts_gate_TT | 4.1 | last meaningful line 0.0 h ago (42646/42646 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 4.4 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | 5_2_route | 8.9 | drt_violations best 1035 last 1035 rows 10 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | 5_2_route | 8.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 7.5 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3409488 | col_h10_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 91653.8 last 91653.8 rows 247 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | 5_2_route | 7.9 | drt_violations best 3545 last 3545 rows 22 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-714508 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-341939 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-414639 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (71/90 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-205655 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 24096.9 last 24096.9 rows 483 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1539564 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5262/5262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 83829.9 last 83829.9 rows 81 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-445287 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 26160.7 last 26160.7 rows 66 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | 5_2_route | 7.9 | drt_violations best 103149 last 103149 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 10.1 | drt_violations best 1 last 1 rows 29 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 5_2_route | 10.1 | drt_violations best 16 last 16 rows 17 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | tt_setup_repair | 0.7 | repair_TNS best 69914.9 last 69914.9 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 41170.8 last 41170.8 rows 113 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-597313 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 18976.9 last 18976.9 rows 133 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_2_route | 7.5 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | tt_setup_repair_grt | 14.3 | repair_Violations best 550 last 677 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v1n-350253 | kv3_pv_v1n | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6819 last 0.6819 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | tt_setup_repair | 8.0 | repair_TNS best 61.638 last 61.638 rows 798 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | pregrt_ff_hold | 2.2 | repair_TNS best 22845.9 last 22845.9 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | tt_setup_repair | 1.8 | repair_TNS best 263.634 last 263.634 rows 226 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | postcts_gate_FF | 11.2 | last meaningful line 0.0 h ago (1700/1700 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | abstract_exact | 18.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (9542/9542 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t50__cl39451317-266208 | slice_station__t50 | hat_gate_before_TT | 2.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 44364 last 44364 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 16917.6 last 16917.6 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-749135 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-430488 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-779178 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (1199/1199 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_1_grt | 6.6 | repair_Remaining best 21221 last 21221 rows 136 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 5.1 | last meaningful line 0.7 h ago (318/1323 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | tt_setup_repair | 4.2 | repair_TNS best 4066.82 last 4066.82 rows 512 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (1161/1161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (5928/5928 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (5504/5504 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | eco2-base-2604245 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-2966521 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | eco2-fin-1629974 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 3.5 | last meaningful line 0.5 h ago (271/1277 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.7 | repair_Violations best 8 last 8 rows 5 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 12.6 | repair_Remaining best 120001 last 120001 rows 88 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_2_route | 22.1 | drt_violations best 154307 last 154307 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_2_route | 24.5 | drt_violations best 152462 last 152462 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 89148.8 last 89148.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 76863.5 last 76863.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-21403 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 101163 last 101163 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-hd_host_e-3979498 | hd_host_e | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | pregrt_ff_hold | 2.8 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.0 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_2_route | 7.7 | last meaningful line 0.4 h ago (285/286 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | pregrt_ff_hold | 5.2 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 5_1_grt | 7.6 | last meaningful line 0.2 h ago (293/916 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 5_2_route | 11.4 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | pregrt_ff_hold | 10.6 | repair_TNS best 2.14491e+06 last 2.14491e+06 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 5_2_route | 7.6 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 5_1_grt | 6.6 | last meaningful line 0.2 h ago (1231/1286 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-4150834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.1 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | eco2-base-3642373 | eco2-base | signoff | 3.4 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-4154903 | col_h10_r1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 77863.2 last 77863.2 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-4145679 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 23.9 | last meaningful line 3.2 h ago (1291/2325 lines) | YOUNG: evidence 3.7 h < 6 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1086100 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 632 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2675888 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 89241 last 89241 rows 135 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-808381 | col_h9_r1__t1 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-751820 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 120518 last 120518 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1277891 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 38173.9 last 38173.9 rows 28 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3043048 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 47650.7 last 47650.7 rows 45 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3622536 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (1280/2292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1088389 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (7811/7811 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9203/9203 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (10824/10824 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (7582/7582 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_1_grt | 3.9 | last meaningful line 0.3 h ago (302/1310 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | pregrt_ff_hold | 7.4 | repair_TNS best 146677 last 146677 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | pregrt_ff_hold | 4.2 | repair_TNS best 6290.88 last 6290.88 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | pregrt_ff_hold | 6.4 | repair_TNS best 35446.3 last 35446.3 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3203131 | kv3_pv_v6ne | pregrt_ff_hold | 4.3 | repair_TNS best 52376.7 last 52376.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | 5_1_grt | 7.4 | repair_TNS best 123.275 last 123.275 rows 4 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (1313/1700 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-2877905 | ot_s81sl_leaf__t6 | 5_1_grt | 4.5 | last meaningful line 0.5 h ago (280/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | tt_setup_measure_grt | 4.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 12.4 | drt_violations best 155620 last 155620 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-271454 | slw_st_a_v2 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 59430.3 last 59430.3 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | 4_2_tapbal_grt | 5.5 | last meaningful line 4.3 h ago (70/127 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | tt_setup_repair | 8.0 | repair_TNS best 23684.8 last 23684.8 rows 458 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | merged_gds_drc | 16.3 |  | NO-DATA: empty log |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-245641 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_TNS best 27698.3 last 27698.3 rows 472 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1686884 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 4_1_cts | 9.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | pregrt_ff_hold | 12.0 | repair_TNS best 3744.62 last 3744.62 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | tt_setup_repair | 4.1 | repair_Viol best 783 last 783 rows 57 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (1936/1944 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | tt_setup_repair_grt | 16.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 15.9 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 7.2 | last meaningful line 0.4 h ago (288/289 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | otc-3090683-10642 | 3090683 | signoff | 5.5 | last meaningful line 5.5 h ago (3/3 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 8.8 | drt_violations best 85975 last 85975 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_2_route | 7.9 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 3.4 | last meaningful line 1.3 h ago (314/1322 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 18.2 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 18.2 | last meaningful line 3.5 h ago (283/1320 lines) | YOUNG: evidence 4.1 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 18.1 | last meaningful line 3.0 h ago (284/1317 lines) | YOUNG: evidence 3.4 h < 6 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 18.2 | last meaningful line 2.8 h ago (287/1324 lines) | YOUNG: evidence 3.3 h < 6 h |  |
| intel2 | eco2-base-2786803 | eco2-base | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 15.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 21.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 22.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_1_grt | 11.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | abstract_exact | 14.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 16.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 13.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | 5_1_grt | 4.5 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-1275673 | col_h10_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.3 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 30.9 | repair_TNS best 47889.7 last 47889.7 rows 7 | before-window best 49732.1, window best 47889.7 | PROGRESS: repair_TNS improved 3.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-527081 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_1_grt | 6.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 13.4 | drt_violations best 105252 last 105252 rows 4 | before-window best 332300, window best 105252 | PROGRESS: drt_violations improved 68.3 % in window |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 15.5 | repair_Violations best 133 last 133 rows 151 | before-window best 306, window best 133 | PROGRESS: repair_Violations improved 56.5 % in window |  |
| epyc10 | dpkit-serdes__t3-2729331 | serdes__t3 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | tt_setup_repair_grt | 3.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1996554 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | tt_setup_repair | 7.9 | repair_TNS best 0 last 0 rows 706 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-338353 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 22.5 | drt_violations best 1146 last 1146 rows 16 | before-window best 9058, window best 1146 | PROGRESS: drt_violations improved 87.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 22.7 | drt_violations best 20 last 20 rows 23 | before-window best 5146, window best 20 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1260356 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 25.2 | drt_violations best 4261 last 4261 rows 16 | before-window best 12196, window best 4261 | PROGRESS: drt_violations improved 65.1 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 19.2 | drt_violations best 2887 last 3731 rows 21 | before-window best 3796, window best 2887 | PROGRESS: drt_violations improved 23.9 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 19.5 | drt_violations best 6 last 6 rows 41 | before-window best 111560, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 16.8 | drt_violations best 1 last 1 rows 54 | before-window best 104750, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 19.5 | drt_violations best 6 last 6 rows 43 | before-window best 111560, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 18.5 | drt_violations best 1 last 1 rows 51 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 24.5 | drt_violations best 1435 last 1435 rows 15 | before-window best 9949, window best 1435 | PROGRESS: drt_violations improved 85.6 % in window |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_1_grt | 6.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-519805 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3527865 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-4154559 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 15.9 | drt_violations best 1 last 1 rows 40 | before-window best 95085, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 15.6 | drt_violations best 5 last 5 rows 37 | before-window best 17747, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 15.9 | drt_violations best 1 last 1 rows 49 | before-window best 134995, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 24.5 | drt_violations best 5 last 5 rows 44 | before-window best 2158, window best 5 | PROGRESS: drt_violations improved 99.8 % in window |  |
