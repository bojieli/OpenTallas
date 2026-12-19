# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 21:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 47, 'NO-DATA': 15, 'KEEP': 11, 'PROGRESS': 17, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 45.2 | last meaningful line 20.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 40.7 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 44.4 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 64.6 | grt rounds 1 overflow 5:75981 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3251477 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:63043 -> 10:15475 | GRT-LABEL: DESIGN-FAIL: overflow 15475 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v3e-3201707 | kv3_pv_v3e | 6_report | 6.3 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 7.8 | overflow best 0.6396 last 0.6396 rows 59 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3850922 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (97/97 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3068200 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 3.3 | last meaningful line 2.3 h ago (358/1377 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 7.1 | last meaningful line 5.5 h ago (95/95 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.2 | last meaningful line 0.5 h ago (1399/1403 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dplneg-gw_t1 | dplneg-gw_t1 | neg | 3.6 | repair_Violations best 474812 last 474812 rows 94 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dplneg-gw_t6 | dplneg-gw_t6 | neg | 3.6 | repair_Violations best 349480 last 349480 rows 87 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-3536251-26668 | 3536251 | s2close.queue | 1.5 | last meaningful line 1.5 h ago (15/15 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 5.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t29-3199368 | s2eco-dp_ot_s81sl_leaf__t29 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | abstract_exact | 11.4 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 10.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3543345-7645 | 3543345 | macros_only_16 | 0.5 | last meaningful line 0.0 h ago (2123/2123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3558242-15206 | 3558242 | landing | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3562383-13452 | 3562383 | macros_only_15 | 0.5 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_2_route | 7.4 | last meaningful line 0.3 h ago (455/456 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 5.2 | last meaningful line 0.7 h ago (117/117 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | 5_2_route | 2.4 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 6_report | 8.9 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9310/9310 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-3641424 | slw_stm_v1 | postcts_gate_FF | 4.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1686079 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (1519/1521 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 12.9 |  | NO-DATA: no log found |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-2408856-746 | 2408856 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-396287-16105 | 396287 | route | 3.4 | last meaningful line 0.1 h ago (515/515 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-538210-20995 | 538210 | route | 3.2 | last meaningful line 0.1 h ago (485/485 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | so_2658879_ff_33751 | so_2658879_ff_33751 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_2658879_tt_33751 | so_2658879_tt_33751 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1766962 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.7 | last meaningful line 1.3 h ago (284/290 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 3_3_place_gp | 5.7 | overflow best 0.0989 last 0.0989 rows 96 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_2_route | 15.3 | last meaningful line 0.5 h ago (417/418 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_2_route | 10.0 | drt_violations best 170812 last 170812 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 14.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v2e-3947844 | s2eco-dp_kv3_pv_v2e | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-183613 | s2eco-dp_kv3_pv_v6n | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 4.3 | drt_violations best 216016 last 216016 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-489001 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 5.8 | last meaningful line 5.0 h ago (368/1387 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | so_2621418_short_47b285ddb4 | so_2621418_short_47b285ddb4 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 5_1_grt | 14.2 | last meaningful line 1.8 h ago (359/1368 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 5_1_grt | 14.2 | last meaningful line 1.0 h ago (399/1407 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 14.9 | last meaningful line 0.4 h ago (437/438 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 5_1_grt | 13.9 | last meaningful line 2.3 h ago (366/1375 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | abstract_exact | 10.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 6_report | 10.0 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2929342-23671 | 2929342 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_2642658_short_a1afab101c | so_2642658_short_a1afab101c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3177734_ff_27927 | so_3177734_ff_27927 | abstract_exact | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3177734_tt_27927 | so_3177734_tt_27927 | abstract_exact | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 3.8 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 3.7 | last meaningful line 0.4 h ago (50/50 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_2_route | 5.7 | last meaningful line 0.2 h ago (435/436 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 5_2_route | 5.0 | drt_violations best 97791 last 97791 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 6.8 | last meaningful line 0.5 h ago (446/450 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | optimistic_mendeleev | optimistic_mendeleev | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 9.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-3485080-0-digest | ot-rb-3485080-0-digest | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3549441-18186 | 3549441 | macros_only_11 | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3822830-9049 | 3822830 | run | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 48.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 69.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.2 | last meaningful line 5.8 h ago (99/99 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.2 | last meaningful line 7.5 h ago (90/90 lines) | PROGRESS: computing (1.02 cores), quiet 7.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.2 | last meaningful line 7.5 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 7.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 12.4 | last meaningful line 10.8 h ago (98/98 lines) | PROGRESS: computing (1.03 cores), quiet 10.76 h < 12 h: silence is not a stall while the C |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 13.5 | drt_violations best 41 last 41 rows 63 | before-window best 3378, window best 41 | PROGRESS: drt_violations improved 98.8 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.0 | last meaningful line 8.0 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 25.1 | last meaningful line 0.2 h ago (1739/1739 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 10.6 | drt_violations best 6 last 6 rows 50 | before-window best 139404, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 12.3 | drt_violations best 7 last 7 rows 52 | before-window best 115056, window best 7 | END-EARLY: flat low plateau at 7 violations: would end early (report mode) |  |
