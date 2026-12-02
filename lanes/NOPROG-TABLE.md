# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 18, 'UNSIGNABLE': 4, 'GRT-LABEL': 18, 'YOUNG': 185, 'NO-DATA': 5, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 35}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 24.1 | last meaningful line 20.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 35.3 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | pregrt_ff_hold | 11.2 | repair_TNS best 312125 last 312125 rows 1 | before-window best 312125, window best 312125 | NO-PROGRESS: repair_TNS best 312125 vs 312125 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (K2 decides; never auto- |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:28604 -> 10:28143 | UNSIGNABLE: GRT overflow flat: overflow 28604 at iteration 5 -> 28143 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-597313 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 27.1 | grt rounds 8 overflow 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 | UNSIGNABLE: GRT overflow flat: overflow 2699 at iteration 35 -> 2867 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 236335 last 236335 rows 1 | before-window best 236335, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-749135 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-779178 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 20.7 | drt_violations best 1 last 1 rows 51 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 16.9 | last meaningful line 16.3 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | pregrt_ff_hold | 7.4 | repair_TNS best 52237.5 last 52237.5 rows 1 | before-window best 52237.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 12.8 | grt rounds 2 overflow 5:42958 -> 10:42873 | UNSIGNABLE: GRT overflow flat: overflow 42958 at iteration 5 -> 42873 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | tt_setup_repair_grt | 10.1 | repair_Violations best 2765 last 2786 rows 26 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -397.39 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 17.2 | last meaningful line 16.8 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 16.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 35.5 | last meaningful line 21.7 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 21.7 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 20.7 | last meaningful line 16.0 h ago (285/1334 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 20.7 | last meaningful line 6.0 h ago (283/1329 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 20.7 | last meaningful line 18.0 h ago (281/1346 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 20.6 | last meaningful line 17.0 h ago (282/1329 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 23.7 | last meaningful line 20.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 23.6 | last meaningful line 20.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:1300 -> 10:1207 | GRT-LABEL: DESIGN-FAIL: overflow 1207 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-2175482 | ot_s81sl_leaf__t6 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:63902 -> 10:39812 | GRT-LABEL: DESIGN-FAIL: overflow 39812 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 9.7 | grt rounds 3 overflow 5:3781 -> 10:2022 -> 15:1563 | GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 12.4 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 16.6 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 7.4 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:94677 -> 10:47393 | GRT-LABEL: DESIGN-FAIL: overflow 47393 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 30.5 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 16.9 | grt rounds 6 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-hd_host_e-3979498 | hd_host_e | 5_1_grt | 3.5 | grt rounds 2 overflow 5:141465 -> 10:126542 | GRT-LABEL: DESIGN-FAIL: overflow 126542 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 11.3 | grt rounds 2 overflow 5:73352 -> 10:48790 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:1509 -> 10:1259 | GRT-LABEL: DESIGN-FAIL: overflow 1259 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 10.4 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:45634 -> 10:30968 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | hat_gate_before_FF | 3.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (70/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3715902 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.1 h ago (70/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-1275673 | col_h10_r2__t1 | 5_2_route | 5.4 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-881888 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 87626.6 last 87626.6 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-4092435 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1336617 | col_h9_r1__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-527081 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4179972 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/91 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | 5_2_route | 9.7 | drt_violations best 25575 last 25575 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | 5_2_route | 9.7 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_2_route | 8.7 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (3476/3501 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 6.8 | last meaningful line 0.0 h ago (2911/2928 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | tt_setup_repair_grt | 9.7 | repair_Viol best 139 last 139 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | pregrt_ff_hold | 6.7 | repair_TNS best 146666 last 146666 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1137972 | serdes__t16 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t3-2093003 | serdes__t3 | tt_setup_repair | 2.1 | repair_Remaining best 278946 last 278946 rows 199 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (16100/16100 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_2_route | 9.2 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 4.9 | drt_violations best 70384 last 70384 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2-1264414 | svc_hi_dsdv_svc_rs__t2 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2-838480 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.4239 last 0.4239 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-1066417 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9252 last 0.9395 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.9 | last meaningful line 1.8 h ago (69/69 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.8 | last meaningful line 1.3 h ago (84/84 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.8 | last meaningful line 1.5 h ago (69/69 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | so_806269_ff_95498 | so_806269_ff_95498 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | so_806269_tt_95498 | so_806269_tt_95498 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | postcts_gate_FF | 5.8 | last meaningful line 0.0 h ago (490/490 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 5_1_grt | 8.0 | last meaningful line 2.2 h ago (1287/2309 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 37889.6 last 37889.6 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 109604 last 109604 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (1282/1285 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 7.9 | last meaningful line 0.2 h ago (1289/2293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1996554 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 7.5 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_1_grt | 8.0 | last meaningful line 0.8 h ago (1288/2299 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-1721813 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 133513 last 133513 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | 5_2_route | 8.0 | drt_violations best 98230 last 98230 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (1279/2291 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (12040/12040 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | pregrt_ff_hold | 10.4 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | tt_setup_repair | 6.8 | repair_TNS best 2.22 last 2.22 rows 856 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | tt_setup_repair | 6.5 | repair_TNS best 407.818 last 407.818 rows 981 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 10.7 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-2857796 | ot_s81sl_leaf__t35 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (9002/9002 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 5_2_route | 7.0 | drt_violations best 68762 last 68762 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 6.6 | drt_violations best 109865 last 109865 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 6.9 | drt_violations best 25966 last 25966 rows 3 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-801400-24382 | 801400 | signoff | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3409488 | col_h10_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2078265 | col_h9_r0_p4__t1 | tt_setup_repair | 2.1 | repair_TNS best 91470.4 last 91470.4 rows 56 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1586223 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-338353 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | merged_gds_drc | 24.9 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-714508 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-341939 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2109111 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 31112.9 last 31112.9 rows 311 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-414639 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1260356 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-162604 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-205655 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1588913 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1539564 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2078021 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_Violations best 784 last 784 rows 14 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-445287 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 1451.63 last 1451.63 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | tt_setup_repair | 0.8 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 92958.7 last 92958.7 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_2_route | 9.7 | drt_violations best 183215 last 183215 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (304/305 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_2_route | 10.2 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | 4_1_cts | 2.9 | last meaningful line 0.3 h ago (12753/12753 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v1n-350253 | kv3_pv_v1n | 3_5_place_dp | 3.1 | last meaningful line 0.5 h ago (70/70 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 12.4 | last meaningful line 1.3 h ago (310/1320 lines) | YOUNG: evidence 1.9 h < 6 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | pregrt_ff_hold | 10.2 | repair_TNS best 51953.4 last 51953.4 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | pregrt_ff_hold | 4.0 | repair_TNS best 47015.1 last 47015.1 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_2_route | 13.5 | last meaningful line 0.3 h ago (303/304 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 4_1_cts | 3.1 | last meaningful line 0.3 h ago (6119/6119 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | tt_setup_repair | 3.4 | repair_TNS best 74787 last 74787 rows 305 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-slice_station__t50__cl39451317-266208 | slice_station__t50 | 5_2_route | 4.4 | last meaningful line 0.1 h ago (275/276 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_1_grt | 8.7 | repair_Remaining best 261195 last 261195 rows 16 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2492000 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 104270 last 104270 rows 102 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3387682 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 98230 last 98230 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (3502/3534 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 7927.77 last 7927.77 rows 311 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (3496/3528 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2501438 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 44395.5 last 44395.5 rows 536 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2787057 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 33842.8 last 33842.8 rows 319 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | hat_gate_after_TT | 5.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | tt_setup_repair | 6.5 | repair_TNS best 3857.44 last 3857.44 rows 1253 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | postcts_gate_FF | 6.7 | last meaningful line 0.1 h ago (2833/2833 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | tt_setup_repair | 5.2 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3183724 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.0 | overflow best 0.2983 last 0.469 rows 154 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | eco2-base-3149325 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3126312 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 0.0 | overflow best 0.8155 last 0.8155 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | abstract_exact | 24.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_2_route | 26.8 | drt_violations best 21333 last 21333 rows 3 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_2_route | 6.2 | last meaningful line -0.0 h ago (1140/1140 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2216408 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3191141 | col_h9_r1__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2961587 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4327 last 0.4327 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-2709243 | col_h9_r1__t1 | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3061493 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 10.9 | drt_violations best 100 last 100 rows 10 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | postcts_gate_FF | 7.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2842223 | col_h9_r2__t1 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | 5_2_route | 10.7 | drt_violations best 1057 last 1057 rows 4 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 5.0 | last meaningful line 0.8 h ago (311/1318 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_2_route | 9.9 | drt_violations best 85141 last 85141 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | tt_setup_repair_grt | 7.7 | repair_Viol best 175 last 175 rows 60 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v6n-2083427 | kv3_pv_v6n | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8116 last 0.8221 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | postcts_gate_FF | 9.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 5_2_route | 13.6 | drt_violations best 140 last 140 rows 4 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_1_grt | 8.9 | last meaningful line 0.1 h ago (3015/3021 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | generate_abstract | 9.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 5_1_grt | 8.8 | last meaningful line 0.3 h ago (1139/1188 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1782442 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.5422 last 0.5422 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-25796 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1726113 | svc_hi_dsdv_svc_rs__t4 | 3_2_place_iop | 0.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | eco2-base-2975989 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | eco2-base-3642373 | eco2-base | signoff | 5.6 | last meaningful line 5.5 h ago (4/4 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1885080 | col_h10_r1__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 77863.2 last 77863.2 rows 1 | YOUNG: evidence 2.3 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1941185 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 2.0 h ago (70/101 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 26.6 | last meaningful line 0.6 h ago (1294/1295 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3033656 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2281978 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 50364.4 last 50364.4 rows 224 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2082495 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 79558.2 last 79558.2 rows 238 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-1952845 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 5801.51 last 5801.51 rows 98 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 52503.8 last 52503.8 rows 659 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 57841 last 57841 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 8.7 | repair_Viol best 2141 last 2141 rows 97 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 6.0 | last meaningful line 0.2 h ago (9989/9989 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (11202/11202 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | tt_setup_repair | 7.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_2_route | 6.6 | drt_violations best 183384 last 183384 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 10.1 | last meaningful line 0.0 h ago (281/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 7.0 | last meaningful line 0.3 h ago (279/1284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | hat_gate_before_TT | 12.9 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 5_1_grt | 9.1 | last meaningful line 1.3 h ago (283/1292 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 7.1 | last meaningful line 0.5 h ago (295/296 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 4_1_cts | 7.2 | last meaningful line 0.0 h ago (4742/4743 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-2177395 | slw_st_a_v2 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (268/269 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1301443 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.7 | last meaningful line 1.5 h ago (81/81 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t12_19 | tiles_head_r21_native_tiles_t12_19 | drt | 0.1 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t21_27 | tiles_head_r21_native_tiles_t21_27 | drt | 0.5 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | postcts_gate_FF | 6.9 | last meaningful line 0.0 h ago (64244/64244 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 9.5 | last meaningful line 0.5 h ago (283/284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | pregrt_ff_hold | 10.7 | repair_TNS best 224446 last 224446 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-245641 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | postcts_gate_FF | 8.1 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 4_1_cts | 12.1 | last meaningful line 0.0 h ago (9070/9070 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | tt_setup_repair | 6.9 | repair_TNS best 9517.09 last 9517.09 rows 657 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 4_1_cts | 3.3 | last meaningful line 0.2 h ago (8658/8658 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (298/1304 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 8.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 18.7 | last meaningful line 0.5 h ago (308/309 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 9.9 | drt_violations best 24601 last 24601 rows 3 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 20.7 | drt_violations best 252745 last 252745 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 20.6 | repair_Remaining best 258703 last 258703 rows 237 | YOUNG: evidence 5.9 h < 6 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 20.7 | last meaningful line 5.3 h ago (287/1337 lines) | YOUNG: evidence 5.8 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 18.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 23.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 24.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 13.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 19.1 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 15.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | eco2-base-3080872 | eco2-base | - | 1.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 4_1_cts | 0.3 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | 5_2_route | 7.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 33.7 | repair_TNS best 41194.1 last 41194.1 rows 20 | before-window best 45061.6, window best 41194.1 | PROGRESS: repair_TNS improved 8.6 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 11.3 | drt_violations best 81 last 81 rows 51 | before-window best 103269, window best 81 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1106261 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 24.8 | drt_violations best 1038 last 5547 rows 18 | before-window best 4156, window best 1038 | PROGRESS: drt_violations improved 75.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1121212 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1119301 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1125229 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 12.4 | drt_violations best 1 last 1 rows 47 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 27.4 | drt_violations best 3040 last 11915 rows 18 | before-window best 7660, window best 3040 | PROGRESS: drt_violations improved 60.3 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 21.4 | drt_violations best 2519 last 2519 rows 23 | before-window best 2887, window best 2519 | PROGRESS: drt_violations improved 12.7 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.4 | repair_Violations best 1208 last 1208 rows 13 | before-window best 97591, window best 1208 | PROGRESS: repair_Violations improved 98.8 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2841859 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2874694 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2866732 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2735548 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 21.7 | drt_violations best 5 last 5 rows 51 | before-window best 4092, window best 5 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 21.8 | drt_violations best 5 last 5 rows 51 | before-window best 3173, window best 5 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | tt_setup_repair_grt | 14.8 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 26.8 | drt_violations best 650 last 1861 rows 18 | before-window best 6330, window best 650 | PROGRESS: drt_violations improved 89.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2521445 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2138760 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2361917 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1701729 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 15.1 | drt_violations best 496 last 496 rows 9 | before-window best 155620, window best 496 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 5_1_grt | 7.2 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 18.7 | drt_violations best 1 last 1 rows 48 | before-window best 95085, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 18.4 | drt_violations best 3 last 3 rows 49 | before-window best 47, window best 3 | PROGRESS: drt_violations improved 93.6 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | tt_setup_repair_grt | 19.2 | repair_Violations best 0 last 0 rows 58 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 18.7 | drt_violations best 1 last 1 rows 49 | before-window best 526, window best 1 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 27.0 | drt_violations best 5 last 5 rows 48 | before-window best 10, window best 5 | PROGRESS: drt_violations improved 50.0 % in window |  |
