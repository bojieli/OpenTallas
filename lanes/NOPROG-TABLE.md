# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 5, 'GRT-LABEL': 6, 'YOUNG': 34, 'NO-DATA': 17, 'EXCLUDED': 1, 'KEEP': 2, 'PROGRESS': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-838520 | hd_lep0N_h | 4_2_tapbal_grt | 3.8 | last meaningful line 2.8 h ago (56/60 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -669.57 ps (< -300, gate TT >= -42); job age 3.8 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 88.0 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 31.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 78.2 | last meaningful line 15.4 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 15.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 81.7 | last meaningful line 67.4 h ago (281/1379 lines) | NO-PROGRESS: no new non-iteration log line for 67.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 81.6 | last meaningful line 66.6 h ago (282/1369 lines) | NO-PROGRESS: no new non-iteration log line for 66.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kit-3917984 | kit | 5_1_grt | 7.2 | grt rounds 2 overflow 5:101520 -> 10:53736 | GRT-LABEL: DESIGN-FAIL: overflow 53736 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 21.0 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 25.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 6.1 | drt_violations best 98627 last 98627 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 5.4 | last meaningful line 0.3 h ago (289/290 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_2_route | 4.9 | drt_violations best 79877 last 79877 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | 6_report | 6.1 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1534553 | kit | hat_gate_after_TT | 6.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 5_1_grt | 6.9 | last meaningful line 0.2 h ago (1625/1642 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_2_route | 9.9 | drt_violations best 72972 last 72972 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 10.4 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 5_2_route | 5.2 | drt_violations best 11980 last 11980 rows 2 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3932141_ff_86005 | so_3932141_ff_86005 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_3932141_tt_86005 | so_3932141_tt_86005 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_4083812_ff_73862 | so_4083812_ff_73862 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | so_4083812_tt_73862 | so_4083812_tt_73862 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_2_route | 3.5 | drt_violations best 31595 last 31595 rows 2 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1087975 | slw_su_l1 | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_2_route | 28.6 | drt_violations best 125976 last 125976 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1240/1240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 21.8 | last meaningful line 0.1 h ago (330/331 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | kvcore-kit_armB_-692212 | kvcore-kit_armB_ | 5_2_route | 0.3 | drt_violations best 5840 last 5840 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kit_armD_-865188 | kvcore-kit_armD_ | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (334/415 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1056358-23379 | 1056358 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-942783-10728 | 942783 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-942808-32399 | 942808 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 21.0 | drt_violations best 52588 last 52588 rows 3 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 5_1_grt | 7.2 | last meaningful line 0.3 h ago (2081/2114 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 2.1 | last meaningful line 0.1 h ago (1310/1310 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 2.0 | last meaningful line 0.1 h ago (1310/1310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 1.7 | last meaningful line 0.0 h ago (1300/1300 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 1.7 | last meaningful line 0.1 h ago (1301/1301 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 6.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 6.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 5.8 | drt_violations best 123603 last 123603 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 20.2 | drt_violations best 130110 last 130110 rows 3 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8878 last 0.9082 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1240/1240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-133398 | sle_hc0 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-2501645 | slw_su_l1 | 5_2_route | 2.7 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 6.4 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_2_route | 34.6 | drt_violations best 485994 last 485994 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-800811 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8876 last 0.8876 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_st_a_v2__pv4242de79-367577 | sle_st_a_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5853/5853 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 13.7 | grt_hold_TNS best 48105.7 last 48105.7 rows 5 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 19.5 | drt_violations best 34916 last 34916 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 4.1 | last meaningful line 4.0 h ago (2/2 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | so_16201_ff_10817 | so_16201_ff_10817 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel2 | so_16201_tt_10817 | so_16201_tt_10817 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 7.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 39.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 25.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_1_grt | 5.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 14.2 | grt_hold_TNS best 566794 last 566794 rows 25 | before-window best 1.33972e+06, window best 566794 | PROGRESS: grt_hold_TNS improved 57.7 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 45.1 | drt_violations best 74 last 74 rows 45 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 27.4 | drt_violations best 5 last 5 rows 49 | before-window best 6, window best 5 | PROGRESS: drt_violations improved 16.7 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 31.9 | drt_violations best 6337 last 6993 rows 19 | before-window best 15209, window best 6337 | PROGRESS: drt_violations improved 58.3 % in window |  |
| epyc7 | kvcore-kit_armA_-691717 | kvcore-kit_armA_ | 5_2_route | 0.3 | drt_violations best 0 last 0 rows 4 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | kvcore-kit_armC_-694956 | kvcore-kit_armC_ | 5_2_route | 0.3 | drt_violations best 0 last 0 rows 4 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 8.2 | repair_TNS best 162790 last 162790 rows 85 | before-window best 236173, window best 162790 | PROGRESS: repair_TNS improved 31.1 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 40.4 | repair_TNS best 163.314 last 163.314 rows 16 | before-window best 208.626, window best 163.314 | PROGRESS: repair_TNS improved 21.7 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 32.1 | drt_violations best 800 last 4352 rows 18 | before-window best 319971, window best 800 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 28.9 | drt_violations best 6692 last 6692 rows 16 | before-window best 18464, window best 6692 | PROGRESS: drt_violations improved 63.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 28.9 | drt_violations best 6224 last 8015 rows 18 | before-window best 17066, window best 6224 | PROGRESS: drt_violations improved 63.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 13.9 | drt_violations best 6657 last 6657 rows 15 | before-window best 21688, window best 6657 | PROGRESS: drt_violations improved 69.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 31.5 | drt_violations best 6223 last 10233 rows 18 | before-window best 17316, window best 6223 | PROGRESS: drt_violations improved 64.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 31.4 | drt_violations best 6223 last 6223 rows 17 | before-window best 17316, window best 6223 | PROGRESS: drt_violations improved 64.1 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 38.4 | drt_violations best 47 last 47 rows 51 | before-window best 535, window best 47 | PROGRESS: drt_violations improved 91.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 32.1 | drt_violations best 5351 last 5351 rows 25 | before-window best 9729, window best 5351 | PROGRESS: drt_violations improved 45.0 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 25.8 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 19.3 | drt_violations best 23 last 23 rows 44 | before-window best 2488, window best 23 | PROGRESS: drt_violations improved 99.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 37.3 | drt_violations best 6337 last 6993 rows 19 | before-window best 8168, window best 6337 | PROGRESS: drt_violations improved 22.4 % in window |  |
