# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 30, 'NO-DATA': 20, 'KEEP': 10, 'PROGRESS': 17, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 48.4 | last meaningful line 20.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 43.9 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 15.6 | last meaningful line 14.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 47.9 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1766962 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:87804 -> 10:47379 | GRT-LABEL: DESIGN-FAIL: overflow 47379 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 67.8 | grt rounds 3 overflow 5:75981 -> 10:54532 -> 15:46166 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1544535 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 2.5 | last meaningful line 1.5 h ago (1518/2527 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.5 | last meaningful line 3.8 h ago (1399/2412 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3536083 | s2eco-dp_kv3_pv_v6n | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1090030_ff_45315 | so_1090030_ff_45315 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | so_1090030_tt_45315 | so_1090030_tt_45315 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | so_1916641_ff_30749 | so_1916641_ff_30749 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1916641_tt_30749 | so_1916641_tt_30749 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | so_956061_ff_21209 | so_956061_ff_21209 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_956061_tt_21209 | so_956061_tt_21209 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3464500-13490 | 3464500 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3478091-30886 | 3478091 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3479230-12202 | 3479230 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2164696_pg_82887 | so_2164696_pg_82887 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_2_route | 10.7 | drt_violations best 149642 last 149642 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | 5_2_route | 5.7 | drt_violations best 133072 last 133072 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 5.4 | last meaningful line 0.1 h ago (365/366 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-3641424 | slw_stm_v1 | 5_2_route | 8.0 | drt_violations best 9910 last 9910 rows 3 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1686079 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 4.8 | last meaningful line 3.5 h ago (1519/2532 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 16.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 5.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_coll_core-3303603 | s2eco-dp_coll_core | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | so_4056960_ff_33080 | so_4056960_ff_33080 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_4056960_tt_33080 | so_4056960_tt_33080 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 3_4_place_resized | 9.2 | last meaningful line 1.3 h ago (654/654 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | generate_abstract | 13.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | abstract_exact_cuts | 15.8 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1234811-20861 | 1234811 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v2e-3947844 | s2eco-dp_kv3_pv_v2e | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-183613 | s2eco-dp_kv3_pv_v6n | - | 5.3 |  | NO-DATA: no log found |  |
| epyc7 | so_689038_short_702ee622f3 | so_689038_short_702ee622f3 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.6 | drt_violations best 4653 last 4653 rows 8 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | so_2123997_pg_4783 | so_2123997_pg_4783 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2404361_ff_15397 | so_2404361_ff_15397 | sta | 0.6 | last meaningful line 0.1 h ago (6379/6379 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_2404361_tt_15397 | so_2404361_tt_15397 | sta | 0.6 | last meaningful line 0.1 h ago (6929/6929 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 18.2 | drt_violations best 393415 last 393415 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | ot-rb-310741-0-digest | ot-rb-310741-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v2e-4017689 | s2eco-dp_kv3_pv_v2e | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | so_2960320_ff_46437 | so_2960320_ff_46437 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2960320_tt_46437 | so_2960320_tt_46437 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.0 | last meaningful line 0.1 h ago (9066/9066 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.0 | last meaningful line 0.1 h ago (9095/9095 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_2_route | 9.0 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 5_2_route | 8.3 | drt_violations best 383 last 383 rows 11 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 10.1 | last meaningful line 3.8 h ago (446/1461 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 2.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3478699-1779 | 3478699 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-2105936 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 52.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 73.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 11.0 | overflow best 0.2978 last 0.5632 rows 151 | before-window best 0.895, window best 0.2978 | PROGRESS: overflow improved 66.7 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.5 | last meaningful line 9.0 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.4 | last meaningful line 10.8 h ago (90/90 lines) | PROGRESS: computing (0.99 cores), quiet 10.76 h < 12 h: silence is not a stall while the C |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 10.4 | last meaningful line 8.8 h ago (95/95 lines) | PROGRESS: computing (0.99 cores), quiet 8.78 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 12.4 | last meaningful line 10.8 h ago (83/83 lines) | PROGRESS: computing (0.98 cores), quiet 10.76 h < 12 h: silence is not a stall while the C |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 8.4 | last meaningful line 0.5 h ago (127/127 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_2_route | 18.8 | drt_violations best 149143 last 149143 rows 1 | before-window best 149143, window best 149143 | PROGRESS: drt_violations: active iteration at 79304 < best completed total 149143 (in-iter |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 14.2 | last meaningful line 11.3 h ago (98/98 lines) | PROGRESS: computing (1.02 cores), quiet 11.26 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 13.8 | drt_violations best 6 last 6 rows 54 | before-window best 139404, window best 6 | END-EARLY: flat low plateau at 6 violations: would end early (report mode) |  |
