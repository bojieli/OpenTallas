# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 08:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 57, 'NO-DATA': 54, 'KEEP': 28, 'EXCLUDED': 1, 'PROGRESS': 14}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 94.3 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 27.3 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 38.1 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 84.4 | last meaningful line 20.0 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 87.9 | last meaningful line 72.4 h ago (281/1381 lines) | NO-PROGRESS: no new non-iteration log line for 72.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.8 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.8 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-1327011 | cbn_q11 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1948468 | hd_lep0N | postcts_gate_FF | 4.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | tt_setup_repair | 4.4 | repair_Violations best 26827 last 26827 rows 66 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 4.3 | last meaningful line 3.3 h ago (56/431 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7264/7264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kit-1485554 | kit | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (7264/7264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | drcinteg-r02 | drcinteg-r02 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | drcinteg-r12 | drcinteg-r12 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | eco2-whatif-1808654 | eco2-whatif | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 12.7 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1299967-0-digest | ot-rb-1299967-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1650281-13841 | 1650281 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1662866-22516 | 1662866 | run | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1812015-12392 | 1812015 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1838042-10921 | 1838042 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1847648-28231 | 1847648 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1857277-14546 | 1857277 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_1127085_pg_44494 | so_1127085_pg_44494 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-otc-3632458-16302-3693315 | ap-render-otc-3632458-16302 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 3.9 | repair_TNS best 5593.72 last 5593.72 rows 10 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (11614/11614 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3432761 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.5 | overflow best 0.3185 last 0.436 rows 76 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | pregrt_ff_hold | 3.7 | repair_TNS best 14763.3 last 14763.3 rows 1695 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 4.5 | last meaningful line 0.4 h ago (291/1843 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 5.5 | drt_violations best 482 last 482 rows 15 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 4.9 | drt_violations best 716 last 716 rows 12 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_2_route | 3.6 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | tt_setup_repair_grt | 5.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | tt_setup_repair | 4.4 | repair_TNS best 291906 last 291906 rows 1238 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (10041/10041 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 5_2_route | 4.4 | drt_violations best 5 last 5 rows 17 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | drcinteg-r16 | drcinteg-r16 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | drcinteg-r38 | drcinteg-r38 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3654959-20966 | 3654959 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3666666-9363 | 3666666 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-3759915-8697 | 3759915 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3760067-30404 | 3760067 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3820428-6227 | 3820428 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3824093-32190 | 3824093 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3872244-7742 | 3872244 | run | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3882779-32609 | 3882779 | openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3883367-24495 | 3883367 | openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3921521-5190 | 3921521 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3922252-22077 | 3922252 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3940672-4655 | 3940672 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3940673-20938 | 3940673 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3940892-22452 | 3940892 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3940893-6909 | 3940893 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 4.3 | repair_TNS best 612025 last 612025 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 5.2 | repair_Remaining best 88787 last 88787 rows 140 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 3.7 | drt_violations best 698685 last 698685 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | pregrt_ff_hold | 3.4 | repair_TNS best 286939 last 286939 rows 1227 | YOUNG: current repair table younger than 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838913 | ot_s81sl_leaf__t60 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (281/1285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (11083/11083 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (10504/10504 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.8 | repair_TNS best 1.07969e+06 last 1.07969e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (11074/11074 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.5 | repair_TNS best 1.05466e+06 last 1.05466e+06 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.4 | repair_TNS best 1.03444e+06 last 1.03444e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.4 | repair_TNS best 1.05529e+06 last 1.05529e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | drcinteg-r01 | drcinteg-r01 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | drcinteg-r04 | drcinteg-r04 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | drcinteg-r13 | drcinteg-r13 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-170924-1812 | 170924 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-479574-19276 | 479574 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-518432-25986 | 518432 | route | 0.2 | last meaningful line 0.1 h ago (80/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-548912-30633 | 548912 | route2 | 0.2 | last meaningful line 0.1 h ago (80/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-940858-20614 | 940858 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 46.6 | last meaningful line 2.2 h ago (1296/2330 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 78063.8 last 78063.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 5.9 | last meaningful line 1.0 h ago (1287/2306 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-1848098 | ot_s81_bfwing__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | drcinteg-r06 | drcinteg-r06 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | drcinteg-r21 | drcinteg-r21 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 5.0 | last meaningful line 0.1 h ago (2124/2124 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-3141287 | mdrcproof-FIXRT | route_arm | 4.1 | last meaningful line 0.0 h ago (1902/1902 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 12.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1443495-30356 | 1443495 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1572402-5834 | 1572402 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1572751-27903 | 1572751 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1573711-29245 | 1573711 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1621417-30927 | 1621417 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1778559-4925 | 1778559 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1802988-11735 | 1802988 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (1286/1287 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (10186/10186 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-1791878 | ot_s81_bfwing__t1 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-1792517 | ot_s81_bfwing__t1 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-827376 | ot_s81_bfwing__t1 | 5_2_route | 6.1 | drt_violations best 734 last 777 rows 47 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (286/287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 5.7 | last meaningful line 0.3 h ago (286/1292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 5_1_grt | 6.4 | last meaningful line 0.3 h ago (286/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | postcts_gate_FF | 5.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | drcinteg-r20 | drcinteg-r20 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | drcinteg-r22 | drcinteg-r22 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2431575-4165 | 2431575 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2448188-13035 | 2448188 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2448194-26299 | 2448194 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2448710-28725 | 2448710 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2448711-22628 | 2448711 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 5.5 | repair_TNS best 1708.51 last 1708.51 rows 10 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (2176/2182 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-211989 | KIT | 5_1_grt | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 0.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 0.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | pregrt_ff_hold | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 13.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | otc-243305-1595 | 243305 | pg_run | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1317147 | KIT | pregrt_ff_hold | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_1_grt | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 1.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 45.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1112583 | KIT | 5_1_grt | 1.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | postcts_gate_FF | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-748151 | KIT | 5_1_grt | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-797699 | KIT | 5_1_grt | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 31.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 11.9 | drt_violations best 2 last 2 rows 51 | before-window best 189729, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 16.9 | drt_violations best 1 last 1 rows 51 | before-window best 210974, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 5.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 3.7 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 14.4 | repair_TNS best 89005.6 last 89005.6 rows 72 | before-window best 149907, window best 89005.6 | PROGRESS: repair_TNS improved 40.6 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 20.2 | drt_violations best 4831 last 4831 rows 24 | before-window best 6657, window best 4831 | PROGRESS: drt_violations improved 27.4 % in window |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 8.0 | last meaningful line 0.1 h ago (2332/2332 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | tt_setup_repair | 1.5 | repair_TNS best 0 last 0 rows 71 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 25.6 | drt_violations best 19 last 19 rows 49 | before-window best 23, window best 19 | PROGRESS: drt_violations improved 17.4 % in window |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 87.9 | repair_Remaining best 241852 last 241852 rows 199 | before-window best 439852, window best 241852 | PROGRESS: repair_Remaining improved 45.0 % in window |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 25.8 | drt_violations best 5 last 5 rows 41 | before-window best 34916, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
