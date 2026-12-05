# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 73, 'NO-DATA': 44, 'KEEP': 28, 'EXCLUDED': 1, 'PROGRESS': 14}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 94.5 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 27.5 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 38.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 84.7 | last meaningful line 20.0 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 88.2 | last meaningful line 72.6 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 72.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | postcts_gate_FF | 4.9 | last meaningful line -0.0 h ago (21604/21604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | tt_setup_repair | 4.6 | repair_Violations best 26318 last 26318 rows 111 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 4.6 | last meaningful line 3.5 h ago (56/432 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7333/7333 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kit-1485554 | kit | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7333/7333 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_bfwing__t1-2049261 | ot_s81_bfwing__t1 | tt_setup_measure | 0.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_bfwing__t1-2049516 | ot_s81_bfwing__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | drcinteg-r34 | drcinteg-r34 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-whatif-1808654 | eco2-whatif | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 12.9 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1299967-0-digest | ot-rb-1299967-0-digest | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1650281-13841 | 1650281 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1662866-22516 | 1662866 | run | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1812015-12392 | 1812015 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1838042-10921 | 1838042 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1857277-14546 | 1857277 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2094041-11301 | 2094041 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2158349-15974 | 2158349 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2200924-5841 | 2200924 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_1127085_pg_44494 | so_1127085_pg_44494 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 4.2 | repair_TNS best 5054.16 last 5054.16 rows 3 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 4.3 | last meaningful line 0.3 h ago (288/289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (11618/11618 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3432761 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.7 | overflow best 0.3132 last 0.4645 rows 165 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 5.8 | drt_violations best 482 last 482 rows 15 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 5.2 | drt_violations best 545 last 545 rows 13 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_2_route | 3.9 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | hat_gate_before_TT | 5.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | tt_setup_repair | 4.6 | repair_TNS best 116676 last 116676 rows 1886 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (10096/10096 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 5_3_fillcell | 4.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | drcinteg-r29 | drcinteg-r29 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-18063-19850 | 18063 | parent | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3666666-9363 | 3666666 | macros_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-3759915-8697 | 3759915 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3760067-30404 | 3760067 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3882779-32609 | 3882779 | openroad | 0.3 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3883367-24495 | 3883367 | openroad | 0.3 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3996061-21881 | 3996061 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4030423-12050 | 4030423 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-45240-20268 | 45240 | run | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-arm-1822108 | arm | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (356/356 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 5.6 | last meaningful line 0.2 h ago (1284/2292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 2_1_floorplan | 0.1 | repair_Viol best 8517 last 8517 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 4.6 | repair_Violations best 609 last 609 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 5.5 | repair_TNS best 184.119 last 184.119 rows 4 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1308/1480 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 3.9 | drt_violations best 698685 last 698685 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | pregrt_ff_hold | 3.6 | repair_TNS best 67745 last 67745 rows 2185 | YOUNG: current repair table younger than 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (1315/1811 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838913 | ot_s81sl_leaf__t60 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (281/1289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | tt_setup_repair | 5.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (10580/10580 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.1 | repair_TNS best 1.07969e+06 last 1.07969e+06 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (11103/11103 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.7 | repair_TNS best 1.05466e+06 last 1.05466e+06 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.7 | repair_TNS best 1.03444e+06 last 1.03444e+06 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.6 | repair_Violations best 1300 last 1300 rows 17 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | drcinteg-r01 | drcinteg-r01 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | drcinteg-r04 | drcinteg-r04 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | drcinteg-r28 | drcinteg-r28 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-west_d1b_-1568747 | kvcore-west_d1b_ | 3_3_place_gp | 0.1 | overflow best 0.2976 last 0.4249 rows 99 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvpcstruct-census-FF-1860217 | kvpcstruct-census-FF | FF | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvpcstruct-census-TT-1860217 | kvpcstruct-census-TT | FF | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1204292-932 | 1204292 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7269 last 0.7269 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-1857099-6888 | 1857099 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1857100-30906 | 1857100 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1857101-13985 | 1857101 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1867462-29944 | 1867462 | phy_delay.FF | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-479574-19276 | 479574 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-518432-25986 | 518432 | route | 0.4 | last meaningful line 0.3 h ago (80/89 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-548912-30633 | 548912 | route2 | 0.4 | last meaningful line 0.3 h ago (80/89 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-940858-20614 | 940858 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 46.9 | last meaningful line 2.5 h ago (1296/2331 lines) | YOUNG: evidence 2.8 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 78063.8 last 78063.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 6.1 | last meaningful line 1.3 h ago (1287/2308 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (2314/3316 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2464896 | col_h9_r2__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-1848098 | ot_s81_bfwing__t1 | 3_1_place_gp_skip_io | 0.3 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | drcinteg-r27 | drcinteg-r27 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | drcinteg-r32 | drcinteg-r32 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 5.3 | last meaningful line 0.1 h ago (2128/2128 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 4.4 | last meaningful line 0.1 h ago (2008/2008 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 12.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1802988-11735 | 1802988 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 6.2 | last meaningful line 0.3 h ago (1286/2294 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | tt_setup_repair | 0.2 | repair_Violations best 4791 last 4791 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (10213/10213 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-2642717 | ot_s81_bfwing__t1 | pregrt_ff_hold | 0.1 | repair_Violations best 10 last 10 rows 74 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (286/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 5.9 | last meaningful line 0.5 h ago (286/1295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 5_1_grt | 6.6 | last meaningful line 0.5 h ago (286/1294 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (733/733 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | drcinteg-r20 | drcinteg-r20 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | drcinteg-r22 | drcinteg-r22 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1091/1091 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2431575-4165 | 2431575 | deck_pin | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2686998-28123 | 2686998 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2797824-20035 | 2797824 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2799128-2662 | 2799128 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 5.8 | repair_TNS best 981.004 last 981.004 rows 4 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | tt_setup_repair_grt | 5.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-211989 | KIT | 5_1_grt | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 0.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 13.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 5.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 0.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_1_grt | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 2.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 46.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 1.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1112583 | KIT | 5_1_grt | 1.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 5.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 2.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-748151 | KIT | 5_1_grt | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-797699 | KIT | 5_1_grt | 1.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 31.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 12.1 | drt_violations best 2 last 2 rows 51 | before-window best 189729, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 17.2 | drt_violations best 1 last 1 rows 51 | before-window best 210974, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 214 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 4.8 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 14.7 | repair_TNS best 86476.1 last 86476.1 rows 75 | before-window best 149907, window best 86476.1 | PROGRESS: repair_TNS improved 42.3 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 20.4 | drt_violations best 4831 last 4831 rows 24 | before-window best 6657, window best 4831 | PROGRESS: drt_violations improved 27.4 % in window |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 8.2 | last meaningful line 0.1 h ago (2380/2380 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | tt_setup_repair | 1.7 | repair_TNS best 0 last 0 rows 170 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 25.8 | drt_violations best 19 last 19 rows 49 | before-window best 23, window best 19 | PROGRESS: drt_violations improved 17.4 % in window |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 88.1 | repair_Remaining best 197852 last 197852 rows 243 | before-window best 439852, window best 197852 | PROGRESS: repair_Remaining improved 55.0 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 26.0 | drt_violations best 5 last 5 rows 42 | before-window best 34916, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
