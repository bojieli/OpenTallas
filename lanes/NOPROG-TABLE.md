# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'UNSIGNABLE': 3, 'GRT-LABEL': 16, 'YOUNG': 201, 'NO-DATA': 3, 'KEEP': 6, 'PROGRESS': 40}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 44.2 | repair_TNS best 22005.3 last 22005.3 rows 63 | before-window best 22276.8, window best 22005.3 | NO-PROGRESS: repair_TNS best 22005.3 vs 22276.8 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 10.7 | last meaningful line 6.0 h ago (285/1320 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 15.4 | drt_violations best 6 last 6 rows 51 | before-window best 6, window best 6 | NO-PROGRESS: drt_violations best 6 vs 6 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 77863.2 last 77863.2 rows 1 | before-window best 77863.2, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 27.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 41.2 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3292241 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 171204 last 171204 rows 1 | before-window best 171204, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 12.2 | last meaningful line 10.8 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 224446 last 224446 rows 1 | before-window best 224446, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 158106 last 158106 rows 1 | before-window best 158106, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3277843 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 16.7 | grt rounds 2 overflow 5:86202 -> 10:85687 | UNSIGNABLE: GRT overflow flat: overflow 86202 at iteration 5 -> 85687 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 23.1 | grt rounds 2 overflow 5:42449 -> 10:43191 | UNSIGNABLE: GRT overflow flat: overflow 42449 at iteration 5 -> 43191 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 7.4 | last meaningful line 6.3 h ago (81/81 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 46.0 | last meaningful line 22.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 31.2 | last meaningful line 27.1 h ago (281/1357 lines) | NO-PROGRESS: no new non-iteration log line for 27.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 31.2 | last meaningful line 15.8 h ago (287/1362 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 31.1 | last meaningful line 26.4 h ago (282/1341 lines) | NO-PROGRESS: no new non-iteration log line for 26.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 34.2 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 34.1 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 5_1_grt | 12.9 | grt rounds 2 overflow 5:11892 -> 10:7747 | GRT-LABEL: DESIGN-FAIL: overflow 7747 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 21.7 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 17.0 | grt rounds 2 overflow 5:48312 -> 10:38653 | GRT-LABEL: DESIGN-FAIL: overflow 38653 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 17.3 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 17.0 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 8.5 | grt rounds 3 overflow 5:109062 -> 10:8010 -> 15:6250 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 37.6 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 16.0 | grt rounds 2 overflow 5:74098 -> 10:78758 | GRT-LABEL: DESIGN-FAIL: overflow 78758 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 15.8 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 18.0 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 16.3 | grt rounds 2 overflow 5:86501 -> 10:70293 | GRT-LABEL: DESIGN-FAIL: overflow 70293 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 20.4 | grt rounds 2 overflow 5:70030 -> 10:67668 | GRT-LABEL: DESIGN-FAIL: overflow 67668 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 17.2 | grt rounds 2 overflow 5:35857 -> 10:36256 | GRT-LABEL: DESIGN-FAIL: overflow 36256 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 16.4 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 11.3 | last meaningful line 3.2 h ago (1285/2313 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.8 h ago (70/101 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-76396 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.3 h ago (70/81 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-428657 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 857 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-215154 | col_h9_r0_p2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (896/896 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-527330 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 66 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-228911 | col_h9_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5482/5482 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1248380 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 10.8 | last meaningful line 3.5 h ago (1286/2335 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-276014 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (719/719 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 109304 last 109304 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-610753 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2420869 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 28141.4 last 28141.4 rows 388 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-419814 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.2 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 11.5 | drt_violations best 189239 last 189239 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (2296/2296 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | hat_gate_after_TT | 5.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 60032.7 last 60032.7 rows 310 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair | 1.5 | repair_TNS best 5787.06 last 5787.06 rows 335 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_w-2033605 | hd_lep0N_w | postcts_gate_TT | 4.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p5-166643 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8168 last 0.8168 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_io_cor_v1-556868 | kv3_io_cor_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573320 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4135428 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-520139 | kv3_pv_v1e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 10.1 | last meaningful line 1.0 h ago (283/1290 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 10.2 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-229785 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.0 | overflow best 0.3019 last 0.4995 rows 706 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-44332 | serdes__t12 | 4_1_cts | 0.4 | repair_Viol best 815 last 815 rows 672 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | tt_setup_repair_grt | 12.9 | repair_Viol best 29 last 29 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slice_station__t44-631589 | slice_station__t44 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | tt_setup_repair_grt | 2.3 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-547734 | col_h10_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3724/3724 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3835901 | col_h10_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 16139 last 16139 rows 133 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4191755 | col_h10_r2__t1 | tt_setup_repair | 0.7 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 2910.21 last 2910.21 rows 286 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 18.4 | last meaningful line 0.0 h ago (2569/2575 lines) | YOUNG: evidence 4.8 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-553621 | col_h9_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 18.0 | last meaningful line 0.8 h ago (1288/2297 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_2_route | 18.5 | drt_violations best 121920 last 121920 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-647573 | col_h9_r0_p3__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-706766 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-818837 | col_h9_r0_p4__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvc1b82625-647303 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (566/566 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1316698 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 43193.7 last 43193.7 rows 591 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-93697 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (1280/2287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 92958.7 last 92958.7 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4077328 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 117438 last 117438 rows 53 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 23211 last 23211 rows 198 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | pregrt_ff_hold | 0.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-1546538 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1927706 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-313585 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-789071 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (90/90 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12-4172288 | kv3_pv_v12 | 4_1_cts | 0.8 | repair_Viol best 562 last 562 rows 551 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv_base-1591568 | kv_base | pregrt_ff_hold | 4.2 | repair_TNS best 96807.3 last 96807.3 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | 5_1_grt | 6.8 | last meaningful line 0.7 h ago (289/1295 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t17-2299160 | slice_station__t17 | abstract_exact | 1.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | tt_setup_measure_grt | 1.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t10_5 | tiles_head_r21_native_tiles_t10_5 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t20_7 | tiles_head_r21_native_tiles_t20_7 | drt | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 20.2 | last meaningful line 3.7 h ago (1285/2336 lines) | YOUNG: evidence 4.0 h < 6 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-2854006 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.5 h ago (70/83 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 64161.7 last 64161.7 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3039031 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 8.5 | last meaningful line 0.0 h ago (1279/1279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2957092 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3045824 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2854595 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 120061 last 120061 rows 60 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2866205 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 124434 last 124434 rows 50 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 66271.8 last 66271.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 2859 last 2859 rows 4 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 590 last 590 rows 10 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-1996503 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 13.0 | last meaningful line 0.3 h ago (294/295 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-827175 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_2_route | 14.9 | drt_violations best 378080 last 378080 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-1692740 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t30-3289602 | ot_s81sl_leaf__t30 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (273/274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_2_route | 13.9 | drt_violations best 11465 last 11465 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t12-2985713 | slice_station__t12 | 5_2_route | 1.8 | drt_violations best 174 last 174 rows 3 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-slice_station__t24__cl66b71008-3244659 | slice_station__t24 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (556/556 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cleece78ec-3121180 | slice_station__t24 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t28-1886000 | slice_station__t28 | 5_2_route | 3.0 | drt_violations best 15981 last 15981 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (4921/4921 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-2277264 | slice_station__t6 | hat_gate_before_FF | 2.0 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t7__cl945bc067-1623543 | slice_station__t7 | 5_3_fillcell | 2.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t8-2146983 | slice_station__t8 | hat_gate_after_TT | 2.1 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | so_2501685_ff_84051 | so_2501685_ff_84051 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | so_2501685_tt_84051 | so_2501685_tt_84051 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 18.2 | drt_violations best 164122 last 164122 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 17.3 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 19.5 | drt_violations best 121498 last 121498 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2937728 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | hat_gate_before_FF | 17.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t2-524957 | ot_s81sl_leaf__t2 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | postcts_gate_TT | 8.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1514807-30588 | 1514807 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-kv3-pv-v2e-dump-1644735 | kv3-pv-v2e-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_2_route | 16.5 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-1265896 | col_h10_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-271904 | col_h10_r0_p4__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4082/4082 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_2_route | 25.6 | drt_violations best 833 last 833 rows 5 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-614508 | col_h9_r0_p1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (692/692 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 17.8 | last meaningful line 0.7 h ago (1292/2315 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7959/7959 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc93af856-961007 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1181800 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3734712 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1603286 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-1329830 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 7888.99 last 7888.99 rows 340 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-372932 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 5.5 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_1_grt | 5.9 | last meaningful line 0.7 h ago (303/1313 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4037273 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-480110 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.5415 last 0.5415 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4n-41944 | kv3_pv_v4n | 3_3_place_gp | 0.6 | overflow best 0.5961 last 0.5961 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_sys_SD-1666582 | kv3_sys_SD | 5_2_route | 1.6 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t20-1056798 | slice_station__t20 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_2_route | 19.6 | drt_violations best 29918 last 29918 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.1 | overflow best 0.2983 last 0.4705 rows 983 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.4 | last meaningful line 2.0 h ago (85/85 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 6.7 | last meaningful line 5.3 h ago (70/70 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 7.1 | last meaningful line 5.5 h ago (69/69 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 7.1 | last meaningful line 5.3 h ago (84/84 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.3 | last meaningful line 4.8 h ago (70/70 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | otc-1656039-29097 | 1656039 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3277188 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-480622 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2495202 | col_h9_r0_p3__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6472/6472 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3979769 | col_h9_r1__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3508380 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.2282 last 0.2282 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2797197 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | postcts_gate_TT | 5.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 91145.3 last 91145.3 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3665319 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (5321/5322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_2_route | 12.0 | drt_violations best 4409 last 4409 rows 4 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 106109 last 106109 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.0 h ago (1275/1275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 9.3 | drt_violations best 14132 last 14132 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1323623 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.2022 last 0.2022 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2926252 | kv3_pv_v1n | 2_2_floorplan_macro | 0.7 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-886400 | kv3_pv_v4e | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-2177387 | kv3_pv_v6n | 3_3_place_gp | 1.2 | overflow best 0.0988 last 0.0988 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 8.3 | drt_violations best 191206 last 191206 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_2_route | 9.2 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1213122 | serdes__t1 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (1986/1986 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.2 | overflow best 0.2983 last 0.4886 rows 669 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t24_7 | tiles_head_r21_native_tiles_t24_7 | drt | 0.2 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t6_7 | tiles_head_r21_native_tiles_t6_7 | drt | 0.2 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1570849 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1269818 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2597044 | col_h9_r1__t1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1437434 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-246923 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.1 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2874639 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-635841 | col_h9_r2__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3348959 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3349463 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-224704 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 61088.7 last 61088.7 rows 304 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6144/6144 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_hg_v1__r8dffc461a-536323 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 0.9 | overflow best 0.6217 last 0.6217 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_hgi_v7-2193606 | kv3_hgi_v7 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7242 last 0.7531 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Wi-2961196 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 3382 last 3382 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1092788 | kv3_pc_v1 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1731481 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.1184 last 0.1184 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-964553 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.8138 last 0.8138 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v3-1416310 | kv3_pc_v3 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.419 last 0.419 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 13.8 | last meaningful line 1.0 h ago (296/1301 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 12.8 | last meaningful line 2.0 h ago (299/1309 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (5751/5751 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | postcts_gate_TT | 29.7 | last meaningful line 0.2 h ago (787/787 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1976422 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.4 | overflow best 0.6462 last 0.6462 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | eco2-base-496068 | eco2-base | signoff | 1.8 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-8466 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 91027.5 last 91027.5 rows 256 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-9469 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 110861 last 110861 rows 202 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4190216 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 90054.7 last 90054.7 rows 259 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-21374 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 11004.6 last 11004.6 rows 143 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 6595.2 last 6595.2 rows 157 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_io_ft-4178007 | kv3_io_ft | 5_2_route | 2.0 | drt_violations best 2 last 2 rows 5 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 20.9 | last meaningful line 0.7 h ago (292/293 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 31.2 | last meaningful line 5.0 h ago (288/1329 lines) | YOUNG: evidence 5.4 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 28.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | eco2-base-1124675 | eco2-base | - | 2.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 23.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 5_2_route | 11.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-259888 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-261825 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-304921 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | tt_setup_repair | 5.2 | repair_TNS best 0 last 0 rows 726 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-3797216 | serdes__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t3-3984514 | serdes__t3 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t4-3112225 | serdes__t4 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | 5_1_grt | 2.6 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-549979 | col_h10_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 45.8 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-549994 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-82252 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 21.2 | last meaningful line 1.8 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 17.9 | drt_violations best 523 last 1260 rows 27 | before-window best 3431, window best 523 | PROGRESS: drt_violations improved 84.8 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 17.9 | drt_violations best 110 last 110 rows 48 | before-window best 1437, window best 110 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 4_1_cts | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 17.1 | drt_violations best 10 last 10 rows 37 | before-window best 8025, window best 10 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 35.3 | drt_violations best 327 last 640 rows 28 | before-window best 474, window best 327 | PROGRESS: drt_violations improved 31.0 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 7.7 | drt_violations best 48886 last 48886 rows 3 | before-window best 239535, window best 48886 | PROGRESS: drt_violations improved 79.6 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 37.9 | drt_violations best 1377 last 6049 rows 26 | before-window best 2207, window best 1377 | PROGRESS: drt_violations improved 37.6 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 17.4 | drt_violations best 107 last 107 rows 13 | before-window best 239535, window best 107 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 37.5 | drt_violations best 5 last 5 rows 40 | before-window best 47, window best 5 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-233504 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-244647 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-201407 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-392225 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3905112 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slice_station__t23-453866 | slice_station__t23 | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 36.9 | drt_violations best 48031 last 48031 rows 4 | before-window best 519889, window best 48031 | PROGRESS: drt_violations improved 90.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3253576 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3351293 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | tt_setup_repair | 1.2 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 27.4 | last meaningful line 2.9 h ago (1516/1516 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 20.0 | drt_violations best 1 last 1 rows 40 | before-window best 177323, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1789376 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-400537 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 18.6 | drt_violations best 107 last 107 rows 24 | before-window best 132963, window best 107 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 16.7 | drt_violations best 8909 last 8909 rows 11 | before-window best 18861, window best 8909 | PROGRESS: drt_violations improved 52.8 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 31.2 | drt_violations best 4769 last 4769 rows 15 | before-window best 7864, window best 4769 | PROGRESS: drt_violations improved 39.4 % in window |  |
