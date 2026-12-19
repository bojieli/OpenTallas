# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 42, 'NO-DATA': 16, 'KEEP': 13, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 15.5 | overflow best 0.2964 last 0.3126 rows 295 | before-window best 0.2978, window best 0.2964 | NO-PROGRESS: overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-LEAF-RTL decides; ne |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 52.9 | last meaningful line 20.4 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.0 | last meaningful line 13.5 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.9 | last meaningful line 15.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 14.9 | last meaningful line 13.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 16.9 | last meaningful line 15.3 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 20.1 | last meaningful line 18.5 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 52.4 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 18.7 | last meaningful line 15.8 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 72.3 | grt rounds 4 overflow 5:75981 -> 10:54532 -> 15:46166 -> 20:45474 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 48.4 | last meaningful line 2.0 h ago (1393/2397 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-1472051-11819 | 1472051 | s2close.queue | 2.0 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-331879 | s2eco-dp_kv3_hub_Wo | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v3e-300447 | s2eco-dp_kv3_pv_v3e | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | so_983906_ff_87415 | so_983906_ff_87415 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_983906_tt_87415 | so_983906_tt_87415 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3562697 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3580734 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dplneg2-gw_t1 | dplneg2-gw_t1 | neg | 0.2 | repair_Violations best 1.88266e+06 last 1.88266e+06 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dplneg2-gw_t6 | dplneg2-gw_t6 | neg | 0.1 | repair_Violations best 2.10776e+06 last 2.10776e+06 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | otc-3250163-24183 | 3250163 | merged_3 | 0.6 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3741528-22322 | 3741528 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3741781-31431 | 3741781 | drc_truth | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 5_1_grt | 12.9 | last meaningful line 2.7 h ago (411/1430 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | abstract_exact | 10.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-3210270 | kv3_pv_v2ne | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (384/385 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3083385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.3 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 9.9 | drt_violations best 59 last 59 rows 11 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | ot-rb-2966892-0-check | ot-rb-2966892-0-check | check | 0.4 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 9.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2967822-2429 | 2967822 | route | 0.4 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2967955-2138 | 2967955 | route | 0.4 | last meaningful line 0.1 h ago (372/372 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2968569-18753 | 2968569 | route | 0.4 | last meaningful line 0.0 h ago (339/339 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2969482-13875 | 2969482 | route | 0.4 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3080117-24416 | 3080117 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3084524-25290 | 3084524 | route | 0.3 | last meaningful line 0.1 h ago (356/356 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3084747-12920 | 3084747 | route | 0.3 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3087103-22482 | 3087103 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3112360-19005 | 3112360 | run | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3211459-24798 | 3211459 | base.drc | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3212157-2164 | 3212157 | base.drc | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3221578-9218 | 3221578 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3234198-31082 | 3234198 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3234597-23204 | 3234597 | run | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3290354-8696 | 3290354 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-365517 | kv3_pv_v2e | 5_2_route | 2.3 | last meaningful line 0.3 h ago (445/446 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1929100 | kv3_pv_v4n | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2083046-23769 | 2083046 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2323775-17354 | 2323775 | base.drc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2407773-21429 | 2407773 | base.drc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v4n-947866 | s2eco-dp_kv3_pv_v4n | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-4098824-23061 | 4098824 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | compassionate_wright | compassionate_wright | eco_f1 | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 4.7 | last meaningful line 4.5 h ago (193/193 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1184635 | s2eco-dp_kv3_pv_v3n | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_1481130_ff_73799 | so_1481130_ff_73799 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1481130_tt_73799 | so_1481130_tt_73799 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 5_1_grt | 11.5 | last meaningful line 2.3 h ago (385/1402 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 5_1_grt | 11.5 | last meaningful line 2.3 h ago (351/1366 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 6.9 |  | NO-DATA: no log found |  |
| intel2 | so_1014902_ff_29738 | so_1014902_ff_29738 | s2close.queue | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_1014902_tt_29738 | so_1014902_tt_29738 | s2close.queue | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3627777-12107 | 3627777 | run | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-2665999 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 56.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 77.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 22.9 |  | KEEP: c1x_t6.m11eol	S81-DSDV-PREFLOOR	COORD 12-19 order (1): t6 M11 + 11-30 xrt1 swap  |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-2739775 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-2832851 | col_h10_r0_p1__t1 | 2_2_floorplan_macro | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 10.0 | last meaningful line 8.3 h ago (1399/2418 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 12.1 | drt_violations best 57 last 57 rows 32 | before-window best 45313, window best 57 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
