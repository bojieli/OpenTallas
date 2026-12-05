# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 68, 'NO-DATA': 17, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 19}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 91.3 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 24.3 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 35.1 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 81.4 | last meaningful line 18.6 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 18.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 84.9 | last meaningful line 70.0 h ago (281/1380 lines) | NO-PROGRESS: no new non-iteration log line for 70.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 84.9 | last meaningful line 69.2 h ago (282/1370 lines) | NO-PROGRESS: no new non-iteration log line for 69.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 28.8 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 8.9 | drt_violations best 1139 last 1139 rows 10 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | 5_2_route | 8.9 | drt_violations best 75184 last 75184 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (872/872 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (58/59 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (56/59 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | postcts_gate_TT | 10.4 | last meaningful line -0.0 h ago (57495/57495 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-r8b421e514.ctl-3041245 | r8b421e514.ctl | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6727 last 0.6727 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-r8b421e514.pipe-3041287 | r8b421e514.pipe | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7685 last 0.7685 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 13.9 | drt_violations best 141 last 141 rows 16 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | eco2-base-1843576 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3402172 | eco2-base | signoff | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 9.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 9.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3419887-22119 | 3419887 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2882572_pg_72593 | so_2882572_pg_72593 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3403295_ff_59304 | so_3403295_ff_59304 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | so_3403295_tt_59304 | so_3403295_tt_59304 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-3678357 | cbx_q10 | tt_setup_repair_grt | 1.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair | 0.9 | repair_TNS best 37924.9 last 37924.9 rows 133 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | pregrt_ff_hold | 1.1 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-965433 | kv3_pv_v3e | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (5785/5785 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | postcts_gate_FF | 1.9 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (9341/9341 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5168/5168 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1615079 | slw_su_l1 | 5_2_route | 3.0 | drt_violations best 128681 last 128681 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | postcts_gate_FF | 1.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-791131-3906 | 791131 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-937294-29738 | 937294 | macros_only_0 | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3598196 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.3 | overflow best 0.3001 last 0.4142 rows 308 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2551545 | ot_s81sl_leaf__t24 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (7598/7598 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 3_3_place_gp | 2.2 | overflow best 0.2962 last 0.565 rows 574 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 2.2 | overflow best 0.2962 last 0.5752 rows 562 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 3_3_place_gp | 0.7 | overflow best 0.4159 last 0.4159 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838913 | ot_s81sl_leaf__t60 | 3_3_place_gp | 0.7 | overflow best 0.3436 last 0.3436 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.7 | last meaningful line 1.0 h ago (361/361 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (11002/11002 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-r872e39b5a.ctl-3225953 | r872e39b5a.ctl | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1351/1351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-r872e39b5a.pipe-3226044 | r872e39b5a.pipe | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1351/1351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 25.0 | drt_violations best 490355 last 490355 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | otc-2790148-13973 | 2790148 | signoff_20261205_125244_224317 | 0.7 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3615534-10596 | 3615534 | signoff_20261205_132250_219721 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3691161-21481 | 3691161 | session | 0.0 | last meaningful line 0.0 h ago (3004/3004 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3734624-22796 | 3734624 | dd2.otrun | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_nm_a_12051014-1360582 | QC-DRT-ECO-kv3_sys_c_nm_a_12051014 | 5_2_route | 3.0 | drt_violations best 948 last 948 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | so_3592915_pg_75409 | so_3592915_pg_75409 | signoff_20261205_132250_219721 | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | tt_setup_repair_grt | 43.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 0.5 h ago (72/79 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 40559.7 last 40559.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 16222.3 last 16222.3 rows 380 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 56628.2 last 56628.2 rows 189 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-892497 | ot_s81_bfwing__t1 | 3_2_place_iop | 0.0 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 2.1 | last meaningful line 0.0 h ago (1310/1310 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 2.0 | last meaningful line 0.1 h ago (1308/1308 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 5.0 | last meaningful line 0.0 h ago (1914/1914 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 1.1 | last meaningful line 0.2 h ago (1248/1248 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 9.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 9.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 9.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | abstract_exact | 9.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 142156 last 142156 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 170804 last 170804 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 3.1 | drt_violations best 746 last 803 rows 35 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (11114/11114 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (11138/11138 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-472119 | ot_s81sl_leaf__t75 | tt_setup_repair | 3.4 | repair_Violations best 17114 last 17114 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | tt_setup_repair | 3.4 | repair_TNS best 108.351 last 108.351 rows 457 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | pregrt_ff_hold | 2.8 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel2 | otc-1679531-28018 | 1679531 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | so_1288625_ff_60631 | so_1288625_ff_60631 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_1288625_tt_60631 | so_1288625_tt_60631 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-1592368-25885 | 1592368 | pg_run | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-441739-27204 | 441739 | pg_run | 3.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 10.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-1541256-22898 | 1541256 | pg_run | 3.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1542104-5489 | 1542104 | pg_run | 3.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-1544284-4202 | 1544284 | pg_run | 3.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | tt_setup_repair | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | tt_setup_repair | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | pregrt_ff_hold | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 42.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | otc-1594629-26162 | 1594629 | pg_run | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3774414-25978 | 3774414 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3777358-31790 | 3777358 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3778809-32064 | 3778809 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3790059-75 | 3790059 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3796478-3354 | 3796478 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | otc-3799552-22480 | 3799552 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | postcts_gate_TT | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | pregrt_ff_hold | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | hold_gate | 0.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1580009-20804 | 1580009 | pg_run | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1671383-16550 | 1671383 | pg_run | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-1783726-1523 | 1783726 | pg_run | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-783803-15800 | 783803 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-784926-12480 | 784926 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785419-3038 | 785419 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-785659-14343 | 785659 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-789573-29968 | 789573 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793318-2246 | 793318 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | otc-793379-3489 | 793379 | pg_run | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 28.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | pregrt_ff_hold | 0.6 | repair_TNS best 0 last 0 rows 124 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | tt_setup_repair | 2.3 | repair_TNS best 0 last 0 rows 101 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 35.2 | drt_violations best 4699 last 4699 rows 30 | before-window best 7454, window best 4699 | PROGRESS: drt_violations improved 37.0 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 11.4 | repair_TNS best 123320 last 123320 rows 32 | before-window best 149907, window best 123320 | PROGRESS: repair_TNS improved 17.7 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 24.3 | drt_violations best 1 last 1 rows 53 | before-window best 274404, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 35.3 | drt_violations best 497 last 681 rows 32 | before-window best 8564, window best 497 | PROGRESS: drt_violations improved 94.2 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 0 last 0 rows 62 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 32.2 | drt_violations best 5390 last 5390 rows 23 | before-window best 8837, window best 5390 | PROGRESS: drt_violations improved 39.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 17.2 | drt_violations best 5491 last 9191 rows 18 | before-window best 13811, window best 5491 | PROGRESS: drt_violations improved 60.2 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 34.7 | drt_violations best 5672 last 5672 rows 21 | before-window best 8949, window best 5672 | PROGRESS: drt_violations improved 36.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 34.6 | drt_violations best 5819 last 5819 rows 20 | before-window best 8949, window best 5819 | PROGRESS: drt_violations improved 35.0 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 41.7 | drt_violations best 47 last 47 rows 51 | before-window best 48, window best 47 | PROGRESS: drt_violations improved 2.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 29.0 | drt_violations best 5 last 5 rows 49 | before-window best 6, window best 5 | PROGRESS: drt_violations improved 16.7 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 22.6 | drt_violations best 19 last 19 rows 49 | before-window best 28, window best 19 | PROGRESS: drt_violations improved 32.1 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 16.9 | repair_TNS best 28149.7 last 28149.7 rows 12 | before-window best 30390, window best 28149.7 | PROGRESS: repair_TNS improved 7.4 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 40.5 | drt_violations best 5462 last 5462 rows 25 | before-window best 6337, window best 5462 | PROGRESS: drt_violations improved 13.8 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 4_1_cts | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 4_1_cts | 2.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 22.8 | drt_violations best 41 last 41 rows 19 | before-window best 199274, window best 41 | PROGRESS: drt_violations improved 100.0 % in window |  |
