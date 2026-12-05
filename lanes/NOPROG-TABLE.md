# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 57, 'NO-DATA': 15, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 47.6 | drt_violations best 74 last 74 rows 45 | before-window best 74, window best 74 | NO-PROGRESS: drt_violations best 74 vs 74 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 42.9 | repair_TNS best 148.24 last 148.24 rows 24 | before-window best 148.24, window best 148.24 | NO-PROGRESS: repair_TNS best 148.24 vs 148.24 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 90.5 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 23.5 | repair_Violations best 4821 last 4891 rows 63 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 34.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 80.7 | last meaningful line 17.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 17.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 84.2 | last meaningful line 69.4 h ago (281/1380 lines) | NO-PROGRESS: no new non-iteration log line for 69.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 84.1 | last meaningful line 68.6 h ago (282/1370 lines) | NO-PROGRESS: no new non-iteration log line for 68.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 28.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | abstract_exact | 8.8 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 8.1 | drt_violations best 38193 last 38193 rows 3 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_2_route | 8.2 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (536/536 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (10865/10865 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (8494/8494 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | postcts_gate_FF | 9.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | generate_abstract | 12.6 | last meaningful line 0.2 h ago (47/47 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 13.2 | drt_violations best 5720 last 5720 rows 4 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | eco2-base-1843576 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | np-2570985 | np | - | 8.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 8.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2735079-21068 | 2735079 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2461381_pg_35131 | so_2461381_pg_35131 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2473008_ff_51411 | so_2473008_ff_51411 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_2473008_tt_51411 | so_2473008_tt_51411 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6456/6456 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-3678357 | cbx_q10 | tt_setup_repair | 0.8 | repair_Viol best 234 last 234 rows 100 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4430/4430 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4155/4155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3242066 | sle_ctl | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | postcts_gate_TT | 1.8 | last meaningful line 0.0 h ago (513/513 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (9170/9170 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (273/274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (279/1284 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-219721 | ot_s81_bftile__t1 | 6_report | 1.3 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-224317 | ot_s81_bftile__t1 | merged_gds_drc | 1.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.6 | overflow best 0.3112 last 0.524 rows 59 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.5 | overflow best 0.2962 last 0.2962 rows 311 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.5 | overflow best 0.2962 last 0.5587 rows 312 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.0 | last meaningful line 0.5 h ago (387/387 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (361/361 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 24.3 | drt_violations best 490355 last 490355 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-swapB-3434213 | swapB | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (9721/9721 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | nm-t46-hat-override | nm-t46-hat-override | hat_gate_after_FF | 0.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1193082-21126 | 1193082 | gen_lint_yosys | 1.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2532858-23457 | 2532858 | session | 0.1 | last meaningful line 0.1 h ago (2983/2983 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2599912-15205 | 2599912 | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3273843-26135 | 3273843 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (10912/10912 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | tt_setup_measure | 2.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 5072.51 last 5072.51 rows 382 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 1.4 | last meaningful line 0.2 h ago (1254/1254 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 1.3 | last meaningful line 0.1 h ago (1254/1254 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 4.2 | last meaningful line 0.0 h ago (1674/1674 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 0.4 | last meaningful line 0.1 h ago (1238/1238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 8.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 8.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 8.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 8.3 | drt_violations best 64 last 64 rows 12 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 142156 last 142156 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | tt_setup_repair | 2.2 | repair_TNS best 680.237 last 680.237 rows 358 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 2.3 | drt_violations best 809 last 809 rows 29 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (440/440 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (11122/11122 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (11109/11109 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (6119/6119 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 4_1_cts | 1.8 | repair_Viol best 4047 last 4047 rows 331 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | eco2-fin-36528 | eco2-fin | 6_report | 0.4 | last meaningful line 0.2 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1592368-25885 | 1592368 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 9.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 2.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 2.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 2.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 4_2_tapbal_grt | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 4_2_tapbal_grt | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | tt_setup_repair | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 42.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | hat_gate_before_TT | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1580009-20804 | 1580009 | pg_run | 1.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1630307-6877 | 1630307 | pg_run | 1.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1671383-16550 | 1671383 | pg_run | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1783726-1523 | 1783726 | pg_run | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-787660-5643 | 787660 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 27.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 34.4 | drt_violations best 5462 last 5462 rows 25 | before-window best 8168, window best 5462 | PROGRESS: drt_violations improved 33.1 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 10.7 | repair_TNS best 132800 last 132800 rows 21 | before-window best 149907, window best 132800 | PROGRESS: repair_TNS improved 11.4 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 23.5 | drt_violations best 2 last 2 rows 40 | before-window best 274404, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 34.6 | drt_violations best 497 last 874 rows 29 | before-window best 63836, window best 497 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 31.4 | drt_violations best 5651 last 5651 rows 21 | before-window best 12297, window best 5651 | PROGRESS: drt_violations improved 54.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 31.4 | drt_violations best 5366 last 5366 rows 25 | before-window best 8837, window best 5366 | PROGRESS: drt_violations improved 39.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 16.4 | drt_violations best 5491 last 9191 rows 18 | before-window best 16400, window best 5491 | PROGRESS: drt_violations improved 66.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 34.0 | drt_violations best 5819 last 5819 rows 20 | before-window best 9729, window best 5819 | PROGRESS: drt_violations improved 40.2 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 33.9 | drt_violations best 6223 last 6367 rows 19 | before-window best 10481, window best 6223 | PROGRESS: drt_violations improved 40.6 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 40.9 | drt_violations best 47 last 47 rows 51 | before-window best 48, window best 47 | PROGRESS: drt_violations improved 2.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 28.3 | drt_violations best 5 last 5 rows 46 | before-window best 10, window best 5 | PROGRESS: drt_violations improved 50.0 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 21.8 | drt_violations best 19 last 19 rows 49 | before-window best 48, window best 19 | PROGRESS: drt_violations improved 60.4 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 16.2 | repair_TNS best 31977.4 last 31977.4 rows 7 | before-window best 33339.5, window best 31977.4 | PROGRESS: repair_TNS improved 4.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 39.8 | drt_violations best 5587 last 5587 rows 23 | before-window best 6337, window best 5587 | PROGRESS: drt_violations improved 11.8 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 4_1_cts | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 22.0 | drt_violations best 90 last 90 rows 16 | before-window best 199274, window best 90 | PROGRESS: drt_violations improved 100.0 % in window |  |
