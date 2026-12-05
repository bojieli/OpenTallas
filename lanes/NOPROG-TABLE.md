# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 5, 'YOUNG': 46, 'NO-DATA': 18, 'KEEP': 28, 'EXCLUDED': 1, 'PROGRESS': 16}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 94.0 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 27.0 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 37.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 84.2 | last meaningful line 20.0 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 87.7 | last meaningful line 72.2 h ago (281/1381 lines) | NO-PROGRESS: no new non-iteration log line for 72.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | 5_1_grt | 4.4 | grt rounds 2 overflow 5:62831 -> 10:50646 | GRT-LABEL: DESIGN-FAIL: overflow 50646 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:167399 -> 10:10365 | GRT-LABEL: DESIGN-FAIL: overflow 10365 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-1327011 | cbn_q11 | 3_3_place_gp | 0.3 | overflow best 0.2491 last 0.2532 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | tt_setup_repair | 4.1 | repair_Violations best 30235 last 30235 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 4.1 | last meaningful line 3.0 h ago (56/71 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (5580/5580 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1485554 | kit | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (5569/5569 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 12.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1299967-0-digest | ot-rb-1299967-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1127085_pg_44494 | so_1127085_pg_44494 | - | 0.0 |  | NO-DATA: no log found |  |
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
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 4.1 | repair_TNS best 612025 last 612025 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 5.0 | last meaningful line -0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 3.4 | drt_violations best 698685 last 698685 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | pregrt_ff_hold | 3.1 | repair_TNS best 552597 last 552597 rows 585 | YOUNG: current repair table younger than 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838913 | ot_s81sl_leaf__t60 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (10972/10972 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (10415/10416 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.6 | repair_TNS best 1.07969e+06 last 1.07969e+06 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (11003/11003 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.2 | repair_TNS best 1.05466e+06 last 1.05466e+06 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.2 | repair_TNS best 1.03444e+06 last 1.03444e+06 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.1 | repair_TNS best 1.05529e+06 last 1.05529e+06 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | drcinteg-r01 | drcinteg-r01 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-170924-1812 | 170924 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 46.4 | last meaningful line 2.0 h ago (1296/2328 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 78063.8 last 78063.8 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 5.6 | last meaningful line 0.8 h ago (1287/2303 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 11869.3 last 11869.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-899562 | ot_s81_bfwing__t1 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | drcinteg-r21 | drcinteg-r21 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 4.8 | last meaningful line 0.1 h ago (2118/2118 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 3.9 | last meaningful line 0.0 h ago (1840/1840 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 12.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (1172/1172 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | tt_setup_repair | 1.2 | repair_Remaining best 114695 last 114695 rows 124 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (10043/10043 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-1791878 | ot_s81_bfwing__t1 | 6_report | 0.4 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-1792517 | ot_s81_bfwing__t1 | 5_3_fillcell | 0.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 5.8 | drt_violations best 734 last 777 rows 47 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 5_1_grt | 6.1 | last meaningful line 0.1 h ago (286/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | hat_gate_after_FF | 5.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | drcinteg-r20 | drcinteg-r20 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | drcinteg-r22 | drcinteg-r22 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1945047-4016 | 1945047 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1945573-30697 | 1945573 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 5.3 | repair_TNS best 3050.31 last 3050.31 rows 4 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-211989 | KIT | tt_setup_repair_grt | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 0.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 0.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | pregrt_ff_hold | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 13.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 4.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1317147 | KIT | tt_setup_repair | 0.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 4.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 4.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_1_grt | 4.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 1.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 45.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1112583 | KIT | 5_1_grt | 1.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 5.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 2.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | postcts_gate_TT | 2.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 2.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 2.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-748151 | KIT | 5_1_grt | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-797699 | KIT | 5_1_grt | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 31.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 11.6 | drt_violations best 2 last 2 rows 51 | before-window best 189729, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 16.7 | drt_violations best 1 last 1 rows 51 | before-window best 210974, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 4.5 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 5.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 3.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 14.2 | repair_TNS best 91539.1 last 91539.1 rows 69 | before-window best 149907, window best 91539.1 | PROGRESS: repair_TNS improved 38.9 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 19.9 | drt_violations best 4837 last 4837 rows 23 | before-window best 6657, window best 4837 | PROGRESS: drt_violations improved 27.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 0 last 0 rows 455 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 7.7 | last meaningful line 0.0 h ago (2324/2324 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 5.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 25.3 | drt_violations best 19 last 19 rows 49 | before-window best 23, window best 19 | PROGRESS: drt_violations improved 17.4 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 5.3 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 87.6 | repair_Remaining best 416852 last 416852 rows 24 | before-window best 439852, window best 416852 | PROGRESS: repair_Remaining improved 5.2 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 25.5 | drt_violations best 5 last 5 rows 39 | before-window best 34916, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
