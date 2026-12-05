# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 3, 'YOUNG': 51, 'NO-DATA': 13, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 17}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 92.5 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 25.5 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 36.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 82.7 | last meaningful line 19.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 19.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair_grt | 30.1 | repair_Violations best 1551 last 1595 rows 99 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -498.31 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 86.2 | last meaningful line 71.0 h ago (281/1381 lines) | NO-PROGRESS: no new non-iteration log line for 71.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 86.1 | last meaningful line 70.2 h ago (282/1371 lines) | NO-PROGRESS: no new non-iteration log line for 70.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:3313 -> 10:3355 | GRT-LABEL: DESIGN-FAIL: overflow 3355 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_2_route | 10.2 | drt_violations best 11760 last 11760 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 4_2_tapbal_grt | 2.6 | last meaningful line 1.5 h ago (58/62 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 2.6 | last meaningful line 1.5 h ago (56/65 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | eco2-base-3402172 | eco2-base | signoff | 1.3 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | np-2571190 | np | - | 10.9 |  | NO-DATA: no log found |  |
| epyc10 | nprep-176019-cts-FF | nprep-176019-cts-FF | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3884894-0-digest | ot-rb-3884894-0-digest | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_3403295_pg_59304 | so_3403295_pg_59304 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 2.6 | last meaningful line 1.0 h ago (272/1282 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | pregrt_ff_hold | 2.2 | repair_TNS best 190.477 last 190.477 rows 351 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (5851/5851 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | tt_setup_repair | 2.8 | repair_TNS best 64067.9 last 64067.9 rows 183 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 3.8 | drt_violations best 14623 last 14623 rows 2 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 3.2 | drt_violations best 71054 last 71054 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (5462/5462 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 5_2_route | 4.2 | drt_violations best 1233 last 1233 rows 7 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 5_2_route | 2.6 | drt_violations best 128681 last 128681 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 28160 last 28160 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3598196 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 4_1_cts | 3.5 | last meaningful line -0.0 h ago (7093/7093 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 4_1_cts | 3.5 | repair_Viol best 947 last 947 rows 615 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (9638/9638 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (8639/8639 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838913 | ot_s81sl_leaf__t60 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (8718/8719 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (11050/11050 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (11088/11088 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (11062/11062 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (11247/11247 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-r872e39b5a.ctl-3225953 | r872e39b5a.ctl | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-r872e39b5a.pipe-3226044 | r872e39b5a.pipe | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-292200-16283 | 292200 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_2_route | 4.3 | drt_violations best 2 last 2 rows 25 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 44.9 | last meaningful line 0.5 h ago (1296/2308 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 121200 last 121200 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 55288.6 last 55288.6 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 6506.69 last 6506.69 rows 1106 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 3.4 | last meaningful line 0.0 h ago (1775/1775 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 3.3 | last meaningful line 0.0 h ago (1595/1595 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 2.4 | last meaningful line 0.1 h ago (1311/1311 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 10.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 10.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 7684.12 last 7684.12 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 170804 last 170804 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-607833 | ot_s81_bfwing__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (966/966 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 4.3 | drt_violations best 734 last 784 rows 44 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 3.9 | repair_TNS best 1.07049e+06 last 1.07049e+06 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 3.9 | repair_TNS best 1.05777e+06 last 1.05777e+06 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 4.6 | repair_TNS best 1.0428e+06 last 1.0428e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 4.6 | repair_TNS best 1.04061e+06 last 1.04061e+06 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | tt_setup_repair_grt | 4.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3921642_pg_30508 | so_3921642_pg_30508 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 4.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-211989 | KIT | tt_setup_repair | 0.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-1592368-25885 | 1592368 | pg_run | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 11.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 4.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 4.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 4.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | pregrt_ff_hold | 3.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 3.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | pregrt_ff_hold | 3.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | 4_1_cts | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | pregrt_ff_hold | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2601527 | KIT | 4_2_tapbal_grt | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | tt_setup_repair | 0.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 44.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 3.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_1_grt | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | tt_setup_repair_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_1_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_1_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | pregrt_ff_hold | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1783726-1523 | 1783726 | pg_run | 3.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 29.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 10.1 | drt_violations best 4 last 4 rows 42 | before-window best 189729, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | pregrt_ff_hold | 2.9 | repair_TNS best 0 last 0 rows 71 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 15.2 | drt_violations best 2 last 2 rows 43 | before-window best 210974, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | tt_setup_repair_grt | 2.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | tt_setup_repair | 3.3 | repair_TNS best 0 last 0 rows 1570 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 26.3 | drt_violations best 204608 last 204608 rows 2 | before-window best 490355, window best 204608 | PROGRESS: drt_violations improved 58.3 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 12.7 | repair_TNS best 109519 last 109519 rows 48 | before-window best 149907, window best 109519 | PROGRESS: repair_TNS improved 26.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 36.6 | drt_violations best 497 last 1465 rows 36 | before-window best 3027, window best 497 | PROGRESS: drt_violations improved 83.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 18.4 | drt_violations best 5159 last 5159 rows 20 | before-window best 9239, window best 5159 | PROGRESS: drt_violations improved 44.2 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 36.0 | drt_violations best 5351 last 5351 rows 25 | before-window best 6923, window best 5351 | PROGRESS: drt_violations improved 22.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 35.9 | drt_violations best 5510 last 5510 rows 23 | before-window best 7507, window best 5510 | PROGRESS: drt_violations improved 26.6 % in window |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 6.2 | last meaningful line 0.2 h ago (2154/2154 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 30.3 | drt_violations best 5 last 5 rows 49 | before-window best 6, window best 5 | PROGRESS: drt_violations improved 16.7 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 23.8 | drt_violations best 19 last 19 rows 49 | before-window best 23, window best 19 | PROGRESS: drt_violations improved 17.4 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 24.0 | drt_violations best 14 last 14 rows 26 | before-window best 199274, window best 14 | PROGRESS: drt_violations improved 100.0 % in window |  |
