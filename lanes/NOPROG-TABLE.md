# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 08:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 55, 'NO-DATA': 14, 'KEEP': 29, 'EXCLUDED': 1, 'PROGRESS': 12}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 93.8 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 26.8 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 37.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 83.9 | last meaningful line 20.0 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 87.4 | last meaningful line 72.0 h ago (281/1381 lines) | NO-PROGRESS: no new non-iteration log line for 72.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 87.4 | last meaningful line 71.1 h ago (282/1371 lines) | NO-PROGRESS: no new non-iteration log line for 71.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-1327011 | cbn_q11 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (267/1276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | tt_setup_repair | 3.9 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 3.8 | last meaningful line 2.8 h ago (56/71 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 12.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1127085_ff_44494 | so_1127085_ff_44494 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_1127085_tt_44494 | so_1127085_tt_44494 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_1299967_ff_31199 | so_1299967_ff_31199 | merged_gds_drc | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1299967_tt_31199 | so_1299967_tt_31199 | merged_gds_drc | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 3.4 | repair_TNS best 7735.38 last 7735.38 rows 9 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 3.6 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-3115902 | dsdv_slice_lepw_mu_LP__t2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2555 last 0.2555 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (11481/11481 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | tt_setup_measure | 3.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 5.0 | drt_violations best 1207 last 1207 rows 12 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 4.4 | drt_violations best 2486 last 2486 rows 8 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_2_route | 3.1 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | tt_setup_repair | 3.9 | repair_TNS best 1.01456e+06 last 1.01456e+06 rows 331 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9938/9938 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 5_2_route | 3.9 | drt_violations best 3839 last 3839 rows 4 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-3046351-12147 | 3046351 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3598196 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.2443 last 0.2443 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | tt_setup_repair | 3.8 | repair_TNS best 1657.85 last 1657.85 rows 88 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 4.7 | repair_Violations best 609 last 609 rows 32 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 3.2 | drt_violations best 698685 last 698685 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | pregrt_ff_hold | 2.9 | repair_TNS best 887435 last 887435 rows 39 | YOUNG: current repair table younger than 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838913 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 3.2 | repair_TNS best 668709 last 668709 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (10910/10910 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (8390/8390 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.3 | repair_TNS best 78514.2 last 78514.2 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (10904/10904 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 4.9 | repair_TNS best 82065.1 last 82065.1 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.9 | repair_TNS best 1.05529e+06 last 1.05529e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2855371-17506 | 2855371 | chk.otrun | 0.4 | last meaningful line 0.3 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2855553-31427 | 2855553 | chk.otrun | 0.4 | last meaningful line 0.3 h ago (112/112 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 46.1 | last meaningful line 1.7 h ago (1296/2325 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | tt_setup_repair | 5.3 | repair_TNS best 2396.92 last 2396.92 rows 695 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 5.4 | last meaningful line 0.5 h ago (1287/2299 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 121200 last 121200 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 55288.6 last 55288.6 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-208277 | ot_s81_bfwing__t1 | merged_gds_drc | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-208322 | ot_s81_bfwing__t1 | merged_gds_drc | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-208373 | ot_s81_bfwing__t1 | merged_gds_drc | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-899562 | ot_s81_bfwing__t1 | pregrt_ff_hold | 0.0 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 4.5 | last meaningful line 0.1 h ago (2020/2020 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 3.6 | last meaningful line 0.0 h ago (1672/1672 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 12.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (1160/1160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5902/5902 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (9988/9988 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-1791878 | ot_s81_bfwing__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-1792517 | ot_s81_bfwing__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 5.6 | drt_violations best 734 last 777 rows 46 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 5_1_grt | 5.9 | last meaningful line 0.7 h ago (286/1295 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 5_1_grt | 5.9 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (2049/2066 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 5.0 | repair_TNS best 4177.57 last 4177.57 rows 10 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-211989 | KIT | 5_1_grt | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | pregrt_ff_hold | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | pregrt_ff_hold | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 12.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 5.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 4.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | pregrt_ff_hold | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | pregrt_ff_hold | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-160083 | KIT | 4_2_tapbal_grt | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | tt_setup_repair | 1.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 1.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 45.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 4.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 0.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1112583 | KIT | 5_1_grt | 0.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 4.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 2.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 2.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | hat_gate_after_TT | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-748151 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-797699 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 31.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 11.4 | drt_violations best 2 last 2 rows 51 | before-window best 189729, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 16.4 | drt_violations best 1 last 1 rows 51 | before-window best 210974, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 4.5 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 13.9 | repair_TNS best 94939.8 last 94939.8 rows 65 | before-window best 149907, window best 94939.8 | PROGRESS: repair_TNS improved 36.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 19.7 | drt_violations best 4837 last 4837 rows 23 | before-window best 8362, window best 4837 | PROGRESS: drt_violations improved 42.2 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 237 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 7.5 | last meaningful line 0.2 h ago (2217/2217 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 25.1 | drt_violations best 19 last 19 rows 49 | before-window best 23, window best 19 | PROGRESS: drt_violations improved 17.4 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 5.0 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 25.3 | drt_violations best 5 last 5 rows 37 | before-window best 199274, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
