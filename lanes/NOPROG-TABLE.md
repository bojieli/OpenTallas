# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 03:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 61, 'NO-DATA': 16, 'KEEP': 32, 'EXCLUDED': 1, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 89.3 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 33.1 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 79.4 | last meaningful line 16.6 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 16.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 82.9 | last meaningful line 68.4 h ago (281/1379 lines) | NO-PROGRESS: no new non-iteration log line for 68.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 82.9 | last meaningful line 67.6 h ago (282/1370 lines) | NO-PROGRESS: no new non-iteration log line for 67.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 22.3 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 26.8 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 7.6 | drt_violations best 17216 last 17216 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 6.9 | drt_violations best 189729 last 189729 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (2080/2119 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_2_route | 6.4 | drt_violations best 8772 last 8772 rows 3 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1379573 | hd_lep0N | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8236 last 0.8236 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-759340 | hd_lep0N | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-1429739 | hd_lep0N_h | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_2_route | 11.4 | drt_violations best 9529 last 9529 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 11.9 | drt_violations best 210974 last 210974 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 6_report | 6.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-1142282-4829 | 1142282 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3932141_ff_86005 | so_3932141_ff_86005 | signoff | 1.7 |  | NO-DATA: empty log |  |
| epyc10 | so_3932141_tt_86005 | so_3932141_tt_86005 | signoff | 1.7 |  | NO-DATA: empty log |  |
| epyc10 | so_397728_pg_19787 | so_397728_pg_19787 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-2450370 | cbf_q00_s2 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2523509 | cbx_q10 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2214412 | sle_fw_v2 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_2_route | 4.8 | drt_violations best 9853 last 9853 rows 11 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-1960058 | slw_hc2 | 3_3_place_gp | 0.8 | overflow best 0.1234 last 0.255 rows 387 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1687/1731 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | ot-canary-1095937 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_2_route | 29.8 | drt_violations best 2320 last 2396 rows 19 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (1127/1127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-219721 | ot_s81_bftile__t1 | 3_3_place_gp | 0.1 | overflow best 0.6738 last 0.6738 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-224317 | ot_s81_bftile__t1 | 3_3_place_gp | 0.1 | overflow best 0.6738 last 0.6738 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.7 | overflow best 0.3126 last 0.5363 rows 90 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1486/1486 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1482/1482 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1787854 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1788391 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.2 last 0.2 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 23.0 | drt_violations best 490355 last 490355 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-swapB-3434213 | swapB | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvcore-kit_wA1_-3607613 | kvcore-kit_wA1_ | 6_report | 0.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-kit_wA2_-3610446 | kvcore-kit_wA2_ | 6_report | 0.3 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-kit_wA3_-3614298 | kvcore-kit_wA3_ | 6_report | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1838378-5562 | 1838378 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-3273843-26135 | 3273843 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (1089/1089 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (1895/1895 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-1388879 | col_h10_r0_p4__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 22.3 | drt_violations best 3106 last 3106 rows 9 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6928/6928 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7053/7054 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 71 last 71 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 0.1 | last meaningful line 0.0 h ago (1113/1113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 0.0 | last meaningful line 0.0 h ago (1103/1103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 3.0 | last meaningful line 0.1 h ago (1316/1316 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 3.0 | last meaningful line 0.0 h ago (1362/1362 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 7.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 7.0 | drt_violations best 23577 last 23577 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (72/81 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 1.1 | drt_violations best 1914 last 1914 rows 16 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.7 | overflow best 0.3168 last 0.3168 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.7 | overflow best 0.2468 last 0.2468 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 14.9 | repair_TNS best 39503.4 last 39503.4 rows 4 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 5.3 | last meaningful line 5.3 h ago (2/2 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1592368-25885 | 1592368 | pg_run | 0.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 8.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 0.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 4_1_cts | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 4_1_cts | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 4_1_cts | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 40.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 0.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | pregrt_ff_hold | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1506076-20296 | 1506076 | sl_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1580009-20804 | 1580009 | pg_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1630307-6877 | 1630307 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1671383-16550 | 1671383 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1783726-1523 | 1783726 | pg_run | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-787660-5643 | 787660 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 26.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-kit-1591325 | kit | 5_1_grt | 8.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 46.3 | drt_violations best 74 last 74 rows 45 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 33.2 | drt_violations best 5927 last 5927 rows 21 | before-window best 10565, window best 5927 | PROGRESS: drt_violations improved 43.9 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 9.4 | repair_TNS best 146573 last 146573 rows 5 | before-window best 149907, window best 146573 | PROGRESS: repair_TNS improved 2.2 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 41.6 | grt_hold_TNS best 148.2 last 148.2 rows 18 | before-window best 5004.4, window best 148.2 | PROGRESS: grt_hold_TNS improved 97.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 33.3 | drt_violations best 567 last 567 rows 23 | before-window best 319971, window best 567 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 30.2 | drt_violations best 6081 last 6081 rows 19 | before-window best 16323, window best 6081 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 30.2 | drt_violations best 5651 last 5651 rows 21 | before-window best 12297, window best 5651 | PROGRESS: drt_violations improved 54.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 15.2 | drt_violations best 5818 last 5818 rows 16 | before-window best 18210, window best 5818 | PROGRESS: drt_violations improved 68.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 32.7 | drt_violations best 6223 last 10233 rows 18 | before-window best 12819, window best 6223 | PROGRESS: drt_violations improved 51.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 32.6 | drt_violations best 6223 last 10233 rows 18 | before-window best 15293, window best 6223 | PROGRESS: drt_violations improved 59.3 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 39.7 | drt_violations best 47 last 47 rows 51 | before-window best 67, window best 47 | PROGRESS: drt_violations improved 29.9 % in window |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 21.4 | drt_violations best 71456 last 71456 rows 4 | before-window best 395117, window best 71456 | PROGRESS: drt_violations improved 81.9 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 27.0 | drt_violations best 5 last 5 rows 44 | before-window best 11, window best 5 | PROGRESS: drt_violations improved 54.5 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 20.6 | drt_violations best 23 last 23 rows 46 | before-window best 172, window best 23 | PROGRESS: drt_violations improved 86.6 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 38.5 | drt_violations best 5927 last 5927 rows 21 | before-window best 6777, window best 5927 | PROGRESS: drt_violations improved 12.5 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 20.8 | drt_violations best 2310 last 2310 rows 4 | before-window best 199274, window best 2310 | PROGRESS: drt_violations improved 98.8 % in window |  |
