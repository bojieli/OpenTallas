# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 59, 'NO-DATA': 14, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 90.0 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 33.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 80.2 | last meaningful line 17.4 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 17.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 83.7 | last meaningful line 69.0 h ago (281/1380 lines) | NO-PROGRESS: no new non-iteration log line for 69.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 83.6 | last meaningful line 68.2 h ago (282/1370 lines) | NO-PROGRESS: no new non-iteration log line for 68.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | eco2-base-157438 | eco2-base | signoff | 6.1 | last meaningful line 6.0 h ago (2/2 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 27.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 7.6 | drt_violations best 49092 last 49092 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_2_route | 7.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | abstract_exact | 7.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 5_1_grt | 9.1 | last meaningful line 0.0 h ago (1559/1595 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 6_report | 12.1 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 12.7 | drt_violations best 55027 last 55027 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | abstract_exact | 7.4 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | eco2-base-1843576 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | np-2570985 | np | - | 8.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 8.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3932141_pg_86005 | so_3932141_pg_86005 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-3678357 | cbx_q10 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5656/5656 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-3489497 | dsdv_slice_lepe_mu_LP__t2 | 3_3_place_gp | 0.4 | overflow best 0.3367 last 0.3443 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3242066 | sle_ctl | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1761 last 0.1761 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3428482 | sle_fw_v2 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_1_grt | 0.7 | repair_Remaining best 63135 last 63135 rows 91 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-3929031 | sle_su_l1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | postcts_gate_TT | 1.7 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5433/5433 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7437/7437 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-219721 | ot_s81_bftile__t1 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (1231/1232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-224317 | ot_s81_bftile__t1 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (1235/1236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1036/1036 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.4 | overflow best 0.3028 last 0.3354 rows 338 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.0 | overflow best 0.3013 last 0.4837 rows 152 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.0 | overflow best 0.3013 last 0.4689 rows 156 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 23.8 | drt_violations best 490355 last 490355 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-swapB-3434213 | swapB | 4_1_cts | 1.1 | repair_Viol best 1096 last 1096 rows 504 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | nm-t46-hat-override | nm-t46-hat-override | hold_twoscene | 0.2 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | nm-t46-hat-strict | nm-t46-hat-strict | hold_twoscene | 0.2 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1193082-21126 | 1193082 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1838378-5562 | 1838378 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3273843-26135 | 3273843 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_2110138_pg_25429 | so_2110138_pg_25429 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2111022_pg_65230 | so_2111022_pg_65230 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2113196_pg_8016 | so_2113196_pg_8016 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (10531/10531 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 78183.6 last 78183.6 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 23.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 0.9 | last meaningful line 0.1 h ago (1248/1248 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 0.8 | last meaningful line 0.1 h ago (1246/1246 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 3.7 | last meaningful line 0.0 h ago (1435/1435 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 3.7 | last meaningful line 0.0 h ago (1551/1551 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 8.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 8.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 8.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 7.8 | drt_violations best 2359 last 2359 rows 5 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | tt_setup_repair | 1.7 | repair_TNS best 12765.1 last 12765.1 rows 195 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 1.8 | drt_violations best 910 last 910 rows 23 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 4_1_cts | 2.1 | repair_Viol best 4182 last 4182 rows 976 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8306/8306 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (6038/6038 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-1592368-25885 | 1592368 | pg_run | 0.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 9.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 0.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 4_2_tapbal_grt | 0.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 4_2_tapbal_grt | 0.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | tt_setup_repair | 0.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 41.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 0.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 1.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 1.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 1.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1580009-20804 | 1580009 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1630307-6877 | 1630307 | pg_run | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1671383-16550 | 1671383 | pg_run | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1783726-1523 | 1783726 | pg_run | 0.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-787660-5643 | 787660 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 27.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 8.3 | drt_violations best 0 last 0 rows 10 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 47.1 | drt_violations best 74 last 74 rows 45 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 33.9 | drt_violations best 5587 last 5587 rows 23 | before-window best 8168, window best 5587 | PROGRESS: drt_violations improved 31.6 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 10.2 | repair_TNS best 137938 last 137938 rows 15 | before-window best 149907, window best 137938 | PROGRESS: repair_TNS improved 8.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 42.4 | grt_hold_TNS best 148.2 last 148.2 rows 19 | before-window best 3725.1, window best 148.2 | PROGRESS: grt_hold_TNS improved 96.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 23.0 | drt_violations best 3 last 3 rows 19 | before-window best 274404, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 34.1 | drt_violations best 497 last 1484 rows 27 | before-window best 93867, window best 497 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 30.9 | drt_violations best 5803 last 5803 rows 20 | before-window best 14855, window best 5803 | PROGRESS: drt_violations improved 60.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 30.9 | drt_violations best 5390 last 5390 rows 23 | before-window best 10277, window best 5390 | PROGRESS: drt_violations improved 47.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 15.9 | drt_violations best 5491 last 9191 rows 18 | before-window best 17217, window best 5491 | PROGRESS: drt_violations improved 68.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 33.5 | drt_violations best 6223 last 6367 rows 19 | before-window best 10481, window best 6223 | PROGRESS: drt_violations improved 40.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 33.4 | drt_violations best 6223 last 6367 rows 19 | before-window best 12819, window best 6223 | PROGRESS: drt_violations improved 51.5 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 40.4 | drt_violations best 47 last 47 rows 51 | before-window best 48, window best 47 | PROGRESS: drt_violations improved 2.1 % in window |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 27.8 | drt_violations best 5 last 5 rows 45 | before-window best 11, window best 5 | PROGRESS: drt_violations improved 54.5 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 21.3 | drt_violations best 19 last 19 rows 49 | before-window best 89, window best 19 | PROGRESS: drt_violations improved 78.7 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 15.7 | repair_TNS best 34759.4 last 34759.4 rows 9 | before-window best 36912.8, window best 34759.4 | PROGRESS: repair_TNS improved 5.8 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 39.3 | drt_violations best 5774 last 5774 rows 22 | before-window best 6777, window best 5774 | PROGRESS: drt_violations improved 14.8 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 21.5 | drt_violations best 369 last 369 rows 12 | before-window best 199274, window best 369 | PROGRESS: drt_violations improved 99.8 % in window |  |
