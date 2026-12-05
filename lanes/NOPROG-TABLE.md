# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 03:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 4, 'YOUNG': 48, 'NO-DATA': 19, 'KEEP': 25, 'EXCLUDED': 1, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 27.9 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 41.1 | repair_TNS best 148.24 last 148.24 rows 15 | before-window best 148.24, window best 148.24 | NO-PROGRESS: repair_TNS best 148.24 vs 148.24 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 88.8 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 32.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 78.9 | last meaningful line 16.1 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 16.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 82.4 | last meaningful line 68.0 h ago (281/1379 lines) | NO-PROGRESS: no new non-iteration log line for 68.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 82.4 | last meaningful line 67.2 h ago (282/1369 lines) | NO-PROGRESS: no new non-iteration log line for 67.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 21.8 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 26.3 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 7.1 | drt_violations best 98627 last 98627 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 6.4 | drt_violations best 189729 last 189729 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_1_grt | 6.4 | last meaningful line 0.5 h ago (2080/2113 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_2_route | 5.9 | drt_violations best 79877 last 79877 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-759340 | hd_lep0N | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (387/387 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 5_1_grt | 7.9 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_2_route | 10.9 | drt_violations best 72972 last 72972 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-974856 | sle_su_c | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 11.4 | drt_violations best 210974 last 210974 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-1013529 | slw_su_c | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | lfp-748972 | lfp | probe | 0.3 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3932141_ff_86005 | so_3932141_ff_86005 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc10 | so_3932141_tt_86005 | so_3932141_tt_86005 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc10 | so_397728_pg_19787 | so_397728_pg_19787 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_4083812_pg_73862 | so_4083812_pg_73862 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1636818 | sle_st_a_v2 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_2_route | 4.0 | drt_violations best 13282 last 13282 rows 7 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1619771 | slw_fe_v1 | 3_3_place_gp | 0.2 | overflow best 0.4348 last 0.4348 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-1960058 | slw_hc2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5543/5543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_2_route | 29.3 | drt_violations best 21013 last 21013 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.1994 last 0.1994 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1787854 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9089 last 0.9089 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1788391 | ot_s81sl_leaf__t75 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.2 h ago (1240/1240 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1244/1244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.9 | overflow best 0.5662 last 0.5662 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 22.5 | last meaningful line 0.5 h ago (334/335 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-1838378-5562 | 1838378 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2845502-10816 | 2845502 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-942808-32399 | 942808 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (1308/1336 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3931/3931 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 21.8 | drt_violations best 5822 last 5822 rows 6 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (918/918 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (1008/1008 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | postcts_gate_TT | 8.0 | last meaningful line 0.1 h ago (496/496 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 2.8 | last meaningful line 0.0 h ago (1419/1419 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 2.8 | last meaningful line 0.0 h ago (1418/1418 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 2.5 | last meaningful line 0.0 h ago (1310/1310 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 2.5 | last meaningful line 0.2 h ago (1311/1311 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 7.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 6.5 | drt_violations best 123603 last 123603 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6277/6277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6619/6619 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 0.6 | drt_violations best 2193 last 2193 rows 12 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5544 last 0.5544 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7682 last 0.7682 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 3_4_place_resized | 0.9 | repair_Remaining best 100800 last 100800 rows 183 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | cs_dump_ff_1841533 | cs_dump_ff_1841533 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | cs_dump_tt_1841533 | cs_dump_tt_1841533 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 14.4 | repair_TNS best 42863.9 last 42863.9 rows 4 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 20.3 | drt_violations best 24264 last 24264 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 4.8 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | hei_dump_ff_1801621 | hei_dump_ff_1801621 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | hei_dump_tt_1801621 | hei_dump_tt_1801621 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | dpkit-KIT-2824399 | KIT | tt_setup_repair | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | dpkit-KIT-3881954 | KIT | tt_setup_repair | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | otc-2206054-10974 | 2206054 | sl_run | 0.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | otc-2824897-15152 | 2824897 | sl_run | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | otc-3882111-16743 | 3882111 | sl_run | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 7.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 40.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-787660-5643 | 787660 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 0.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 26.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 5_2_route | 6.2 | drt_violations best 0 last 0 rows 22 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 45.6 | drt_violations best 74 last 74 rows 45 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 32.7 | drt_violations best 6148 last 6148 rows 20 | before-window best 12869, window best 6148 | PROGRESS: drt_violations improved 52.2 % in window |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2249729 | ot_s81_bftile__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2250192 | ot_s81_bftile__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2250481 | ot_s81_bftile__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 8.9 | repair_TNS best 152482 last 152482 rows 97 | before-window best 236173, window best 152482 | PROGRESS: repair_TNS improved 35.4 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 32.8 | drt_violations best 800 last 875 rows 21 | before-window best 319971, window best 800 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 29.7 | drt_violations best 6224 last 8015 rows 18 | before-window best 17066, window best 6224 | PROGRESS: drt_violations improved 63.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 29.7 | drt_violations best 5803 last 5803 rows 20 | before-window best 14855, window best 5803 | PROGRESS: drt_violations improved 60.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 14.7 | drt_violations best 5818 last 5818 rows 16 | before-window best 19097, window best 5818 | PROGRESS: drt_violations improved 69.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 32.2 | drt_violations best 6223 last 10233 rows 18 | before-window best 15293, window best 6223 | PROGRESS: drt_violations improved 59.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 32.1 | drt_violations best 6223 last 10233 rows 18 | before-window best 15293, window best 6223 | PROGRESS: drt_violations improved 59.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3947518 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 39.2 | drt_violations best 47 last 47 rows 51 | before-window best 242, window best 47 | PROGRESS: drt_violations improved 80.6 % in window |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 20.9 | drt_violations best 71456 last 71456 rows 4 | before-window best 395117, window best 71456 | PROGRESS: drt_violations improved 81.9 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 26.5 | drt_violations best 5 last 5 rows 44 | before-window best 43, window best 5 | PROGRESS: drt_violations improved 88.4 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 20.1 | drt_violations best 23 last 23 rows 46 | before-window best 242, window best 23 | PROGRESS: drt_violations improved 90.5 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 38.0 | drt_violations best 6148 last 6148 rows 20 | before-window best 7454, window best 6148 | PROGRESS: drt_violations improved 17.5 % in window |  |
