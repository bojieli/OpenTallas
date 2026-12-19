# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 22:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 40, 'NO-DATA': 18, 'KEEP': 11, 'PROGRESS': 17, 'END-EARLY': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 45.7 | last meaningful line 20.3 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 41.2 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 44.9 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 65.1 | grt rounds 1 overflow 5:75981 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:66969 -> 10:57843 | GRT-LABEL: DESIGN-FAIL: overflow 57843 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v3e-3201707 | kv3_pv_v3e | generate_abstract | 6.8 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 8.3 | overflow best 0.3428 last 0.3428 rows 71 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3850922 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.7 | last meaningful line 1.0 h ago (1399/2406 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dplneg-gw_t1 | dplneg-gw_t1 | neg | 4.1 | repair_Violations best 436476 last 436476 rows 110 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dplneg-gw_t6 | dplneg-gw_t6 | neg | 4.1 | repair_Violations best 318179 last 318179 rows 101 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-3536251-26668 | 3536251 | s2close.queue | 2.0 | last meaningful line 2.0 h ago (15/15 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 6.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t29-3199368 | s2eco-dp_ot_s81sl_leaf__t29 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_36068_short_c1fea24e75 | so_36068_short_c1fea24e75 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | abstract_exact | 11.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 10.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3543345-7645 | 3543345 | merged_23 | 1.0 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3558242-15206 | 3558242 | merged_8 | 1.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3562383-13452 | 3562383 | merged_7 | 1.0 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_2_route | 7.9 | last meaningful line 0.5 h ago (457/458 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 5.7 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | 5_2_route | 2.9 | last meaningful line 0.2 h ago (417/418 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | generate_abstract | 9.4 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | pregrt_ff_hold | 2.6 | repair_TNS best 2927.87 last 2927.87 rows 226 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-3641424 | slw_stm_v1 | postcts_gate_TT | 5.2 | last meaningful line 0.1 h ago (1620/1620 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1686079 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 2.0 | last meaningful line 0.8 h ago (1519/2526 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 13.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2775433-32595 | 2775433 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-538210-20995 | 538210 | route | 3.7 | last meaningful line 0.0 h ago (599/599 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | so_2658879_ff_33751 | so_2658879_ff_33751 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_2658879_tt_33751 | so_2658879_tt_33751 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_2935240_short_62eada47ca | so_2935240_short_62eada47ca | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1766962 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.2 | last meaningful line 1.8 h ago (284/291 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 3_3_place_gp | 6.2 | overflow best 0.0989 last 0.0989 rows 96 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_2_route | 15.8 | last meaningful line 0.5 h ago (419/420 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_2_route | 10.5 | drt_violations best 25912 last 25912 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 14.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v2e-3947844 | s2eco-dp_kv3_pv_v2e | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-183613 | s2eco-dp_kv3_pv_v6n | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 4.8 | drt_violations best 216016 last 216016 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl5e017c6f-2115604 | s2eco-dp_slw_sc_v1 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 5_1_grt | 14.7 | last meaningful line 1.5 h ago (399/1408 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 15.4 | last meaningful line 0.3 h ago (443/444 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 5_1_grt | 14.4 | last meaningful line 2.8 h ago (366/1376 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | generate_abstract | 10.5 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-3177734-0-digest | ot-rb-3177734-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3525425-17522 | 3525425 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3383472 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2929339 | s2eco-dp_ot_s81sl_leaf__t6 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3500622_short_0b6cb667d3 | so_3500622_short_0b6cb667d3 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (439/440 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 5_2_route | 5.5 | drt_violations best 97791 last 97791 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 7.3 | last meaningful line 1.0 h ago (446/1453 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 9.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3549441-18186 | 3549441 | deck_pin | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-445239-10498 | 445239 | run | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-4064536 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 49.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 70.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.7 | last meaningful line 6.3 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.7 | last meaningful line 8.0 h ago (90/90 lines) | PROGRESS: computing (1 cores), quiet 8 h < 12 h: silence is not a stall while the CPU work |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 7.6 | last meaningful line 6.0 h ago (95/95 lines) | PROGRESS: computing (1 cores), quiet 6.03 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.7 | last meaningful line 8.0 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 12.9 | last meaningful line 11.3 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 11.26 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 14.0 | drt_violations best 41 last 41 rows 63 | before-window best 2793, window best 41 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.5 | last meaningful line 8.5 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 8.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 25.6 | last meaningful line 0.2 h ago (1785/1785 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 12.8 | drt_violations best 7 last 7 rows 52 | before-window best 115056, window best 7 | END-EARLY: flat low plateau at 7 violations: would end early (report mode) |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 11.1 | drt_violations best 6 last 6 rows 50 | before-window best 139404, window best 6 | END-EARLY: flat low plateau at 6 violations: would end early (report mode) |  |
