# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 4, 'YOUNG': 58, 'NO-DATA': 22, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 27.9 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 40.9 | repair_TNS best 148.24 last 148.24 rows 7 | before-window best 148.24, window best 148.24 | NO-PROGRESS: repair_TNS best 148.24 vs 148.24 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 88.5 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 32.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 78.7 | last meaningful line 15.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 15.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 82.2 | last meaningful line 67.8 h ago (281/1379 lines) | NO-PROGRESS: no new non-iteration log line for 67.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 82.1 | last meaningful line 67.0 h ago (282/1369 lines) | NO-PROGRESS: no new non-iteration log line for 67.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 21.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 26.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 6.8 | drt_violations best 98627 last 98627 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 6.1 | drt_violations best 189729 last 189729 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_1_grt | 6.2 | last meaningful line 0.3 h ago (2080/2112 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_2_route | 5.7 | drt_violations best 79877 last 79877 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | hat_gate_before_FF | 7.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_2_route | 10.6 | drt_violations best 72972 last 72972 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 11.2 | drt_violations best 210974 last 210974 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 5_2_route | 5.9 | drt_violations best 16 last 16 rows 14 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | lf-A_ft2-524040 | lf-A_ft2 | probe | 0.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | lf-B_cland-524075 | lf-B_cland | probe | 0.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | lf-C_allneg-524004 | lf-C_allneg | probe | 0.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | lfp-748972 | lfp | probe | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc10 | nprep-421384-grt-FF | nprep-421384-grt-FF | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3932141_ff_86005 | so_3932141_ff_86005 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc10 | so_3932141_tt_86005 | so_3932141_tt_86005 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc10 | so_397728_ff_19787 | so_397728_ff_19787 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_397728_tt_19787 | so_397728_tt_19787 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_4083812_pg_73862 | so_4083812_pg_73862 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1636818 | sle_st_a_v2 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_2_route | 4.0 | drt_violations best 13282 last 13282 rows 7 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1619771 | slw_fe_v1 | 3_3_place_gp | 0.2 | overflow best 0.4348 last 0.4348 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-1960058 | slw_hc2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5543/5543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_2_route | 29.1 | drt_violations best 21013 last 21013 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2249729 | ot_s81_bftile__t1 | 2_2_floorplan_macro | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2250192 | ot_s81_bftile__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (1018/1018 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2250481 | ot_s81_bftile__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (1016/1016 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1787854 | ot_s81sl_leaf__t75 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1788391 | ot_s81sl_leaf__t75 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 22.3 | last meaningful line 0.5 h ago (332/333 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | kvcore-kit_armD_-865188 | kvcore-kit_armD_ | 6_report | 0.6 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1385957-3752 | 1385957 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1838378-5562 | 1838378 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-942783-10728 | 942783 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-942808-32399 | 942808 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2103264_pg_41205 | so_2103264_pg_41205 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2116028_pg_75649 | so_2116028_pg_75649 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2228513_pg_79872 | so_2228513_pg_79872 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 21.5 | drt_violations best 7638 last 7638 rows 5 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3947518 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4973 last 0.4973 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kit-3936915 | kit | postcts_gate_FF | 7.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 2.6 | last meaningful line 0.0 h ago (1363/1363 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 2.5 | last meaningful line 0.0 h ago (1362/1362 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 2.2 | last meaningful line 0.3 h ago (1304/1304 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 2.2 | last meaningful line 0.2 h ago (1307/1307 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | phscan-207066 | phscan | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 6.3 | drt_violations best 123603 last 123603 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (667/667 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (521/521 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 20.7 | drt_violations best 71456 last 71456 rows 4 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 0.3 | drt_violations best 2728 last 2728 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827794 | ot_s81_bfwing__t1 | 5_2_route | 0.3 | drt_violations best 1471 last 1471 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.6 | overflow best 0.455 last 0.4894 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.6 | overflow best 0.6347 last 0.6347 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 6.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-1235280 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8856 last 0.912 rows 14 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | cs_dump_ff_1070929 | cs_dump_ff_1070929 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | cs_dump_tt_1070929 | cs_dump_tt_1070929 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 14.2 | repair_TNS best 44231.1 last 44231.1 rows 11 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 20.0 | drt_violations best 34916 last 34916 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 4.6 | last meaningful line 4.5 h ago (2/2 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | hei_dump_ff_1029475 | hei_dump_ff_1029475 | signoff | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | hei_dump_ff_1051747 | hei_dump_ff_1051747 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | hei_dump_tt_1029475 | hei_dump_tt_1029475 | signoff | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | hei_dump_tt_1051747 | hei_dump_tt_1051747 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | dpkit-KIT-2824399 | KIT | pregrt_ff_hold | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | otc-2206054-10974 | 2206054 | sl_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc2 | otc-2824897-15152 | 2824897 | sl_run | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 7.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 0.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 40.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-787660-5643 | 787660 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 25.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 45.6 | drt_violations best 74 last 74 rows 45 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 32.4 | drt_violations best 6148 last 6148 rows 20 | before-window best 12869, window best 6148 | PROGRESS: drt_violations improved 52.2 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 8.7 | repair_TNS best 155911 last 155911 rows 93 | before-window best 236173, window best 155911 | PROGRESS: repair_TNS improved 34.0 % in window |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_1_grt | 0.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 32.6 | drt_violations best 800 last 973 rows 20 | before-window best 319971, window best 800 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 29.4 | drt_violations best 6224 last 6224 rows 17 | before-window best 17657, window best 6224 | PROGRESS: drt_violations improved 64.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 29.4 | drt_violations best 6081 last 6081 rows 19 | before-window best 16323, window best 6081 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 14.4 | drt_violations best 6657 last 6657 rows 15 | before-window best 20068, window best 6657 | PROGRESS: drt_violations improved 66.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 32.0 | drt_violations best 6223 last 10233 rows 18 | before-window best 16700, window best 6223 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 31.9 | drt_violations best 6223 last 10233 rows 18 | before-window best 16700, window best 6223 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 38.9 | drt_violations best 47 last 47 rows 51 | before-window best 264, window best 47 | PROGRESS: drt_violations improved 82.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 32.6 | drt_violations best 4723 last 4723 rows 30 | before-window best 8949, window best 4723 | PROGRESS: drt_violations improved 47.2 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 26.3 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 19.8 | drt_violations best 23 last 23 rows 46 | before-window best 421, window best 23 | PROGRESS: drt_violations improved 94.5 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 37.8 | drt_violations best 6148 last 6148 rows 20 | before-window best 7454, window best 6148 | PROGRESS: drt_violations improved 17.5 % in window |  |
