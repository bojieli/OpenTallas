# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 52, 'NO-DATA': 15, 'KEEP': 32, 'EXCLUDED': 1, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 41.9 | repair_TNS best 148.24 last 148.24 rows 14 | before-window best 148.24, window best 148.24 | NO-PROGRESS: repair_TNS best 148.24 vs 148.24 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 89.5 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 22.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -530.08 ps (< -300, gate TT >= -42); job age 22 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 33.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 79.7 | last meaningful line 16.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 16.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 83.2 | last meaningful line 68.6 h ago (281/1380 lines) | NO-PROGRESS: no new non-iteration log line for 68.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 83.1 | last meaningful line 67.8 h ago (282/1370 lines) | NO-PROGRESS: no new non-iteration log line for 67.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 27.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 7.8 | drt_violations best 12069 last 12069 rows 3 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 7.1 | drt_violations best 189729 last 189729 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | postcts_gate_TT | 7.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1379573 | hd_lep0N | 3_3_place_gp | 0.5 | overflow best 0.0953 last 0.0953 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-759340 | hd_lep0N | 3_3_place_gp | 1.0 | overflow best 0.5492 last 0.5494 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-1429739 | hd_lep0N_h | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 5_1_grt | 8.6 | last meaningful line 0.2 h ago (304/1464 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_2_route | 11.6 | drt_violations best 6359 last 6359 rows 3 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 12.2 | drt_violations best 210974 last 210974 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 6_report | 6.9 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-base-1843576 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | np-2570985 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | so_3932141_ff_86005 | so_3932141_ff_86005 | signoff | 2.0 |  | NO-DATA: empty log |  |
| epyc10 | so_3932141_tt_86005 | so_3932141_tt_86005 | signoff | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3242066 | sle_ctl | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (1323/1880 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5777/5777 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_2_route | 5.0 | drt_violations best 9853 last 9853 rows 11 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-1960058 | slw_hc2 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3348697-17190 | 3348697 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3349196-18078 | 3349196 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6899/6899 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-219721 | ot_s81_bftile__t1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-224317 | ot_s81_bftile__t1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.9 | overflow best 0.3051 last 0.5057 rows 174 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.5 | overflow best 0.5706 last 0.5706 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.5 | overflow best 0.5439 last 0.5439 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.1 | overflow best 0.6296 last 0.6296 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.7 | last meaningful line 0.2 h ago (320/320 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.7 | last meaningful line 0.2 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 23.3 | drt_violations best 490355 last 490355 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-swapB-3434213 | swapB | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1838378-5562 | 1838378 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3273843-26135 | 3273843 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-715231-2557 | 715231 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_2_route | 1.3 | last meaningful line 0.0 h ago (1148/1148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_1_cts | 1.1 | last meaningful line -0.0 h ago (10131/10131 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (72/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7276/7276 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7382/7382 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 0.4 | last meaningful line 0.1 h ago (1238/1238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 0.3 | last meaningful line 0.1 h ago (1236/1236 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 3.2 | last meaningful line 0.0 h ago (1366/1366 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 3.2 | last meaningful line 0.0 h ago (1376/1376 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 7.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 7.3 | drt_violations best 15471 last 15471 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (72/84 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 21.7 | drt_violations best 63031 last 63031 rows 5 | YOUNG: evidence 7.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 1.3 | drt_violations best 1065 last 1065 rows 19 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 4_1_cts | 1.1 | repair_Viol best 2 last 2 rows 4 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 15.2 | repair_TNS best 37878.4 last 37878.4 rows 10 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.603 last 0.603 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6589 last 0.6589 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 5.6 | last meaningful line 5.5 h ago (2/2 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1592368-25885 | 1592368 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 8.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 4_1_cts | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 4_1_cts | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 4_1_cts | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 41.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_1_grt | 0.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1506076-20296 | 1506076 | sl_run | 0.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1580009-20804 | 1580009 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1630307-6877 | 1630307 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1671383-16550 | 1671383 | pg_run | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1783726-1523 | 1783726 | pg_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-787660-5643 | 787660 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 26.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_2_route | 6.7 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 46.6 | drt_violations best 74 last 74 rows 45 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 33.4 | drt_violations best 5774 last 5774 rows 22 | before-window best 9173, window best 5774 | PROGRESS: drt_violations improved 37.1 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 9.7 | repair_TNS best 143973 last 143973 rows 8 | before-window best 149907, window best 143973 | PROGRESS: repair_TNS improved 4.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 22.5 | drt_violations best 2022 last 2022 rows 10 | before-window best 274404, window best 2022 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 33.6 | drt_violations best 497 last 4052 rows 26 | before-window best 319971, window best 497 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 30.4 | drt_violations best 6081 last 6081 rows 19 | before-window best 16323, window best 6081 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 30.4 | drt_violations best 5483 last 5483 rows 22 | before-window best 12297, window best 5483 | PROGRESS: drt_violations improved 55.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 15.4 | drt_violations best 5491 last 5491 rows 17 | before-window best 18210, window best 5491 | PROGRESS: drt_violations improved 69.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 33.0 | drt_violations best 6223 last 10233 rows 18 | before-window best 12819, window best 6223 | PROGRESS: drt_violations improved 51.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 32.9 | drt_violations best 6223 last 10233 rows 18 | before-window best 12819, window best 6223 | PROGRESS: drt_violations improved 51.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 39.9 | drt_violations best 47 last 47 rows 51 | before-window best 63, window best 47 | PROGRESS: drt_violations improved 25.4 % in window |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 27.3 | drt_violations best 5 last 5 rows 44 | before-window best 11, window best 5 | PROGRESS: drt_violations improved 54.5 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 20.8 | drt_violations best 23 last 23 rows 46 | before-window best 111, window best 23 | PROGRESS: drt_violations improved 79.3 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 38.8 | drt_violations best 5927 last 5927 rows 21 | before-window best 6777, window best 5927 | PROGRESS: drt_violations improved 12.5 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 21.0 | drt_violations best 935 last 935 rows 6 | before-window best 199274, window best 935 | PROGRESS: drt_violations improved 99.5 % in window |  |
