# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 51, 'NO-DATA': 19, 'KEEP': 15, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 15.8 | overflow best 0.2964 last 0.4842 rows 304 | before-window best 0.2978, window best 0.2964 | NO-PROGRESS: overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-LEAF-RTL decides; ne |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 53.2 | last meaningful line 20.4 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.2 | last meaningful line 13.8 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.2 | last meaningful line 15.5 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 15.1 | last meaningful line 13.5 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 17.2 | last meaningful line 15.5 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 20.4 | last meaningful line 18.8 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 18.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 52.6 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 18.9 | last meaningful line 16.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 72.6 | grt rounds 4 overflow 5:75981 -> 10:54532 -> 15:46166 -> 20:45474 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 48.7 | last meaningful line 2.3 h ago (1393/2397 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-331879 | s2eco-dp_kv3_hub_Wo | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | so_983906_ff_87415 | so_983906_ff_87415 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_983906_tt_87415 | so_983906_tt_87415 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3562697 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3580734 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dplneg2-gw_t1 | dplneg2-gw_t1 | neg | 0.4 | repair_Violations best 1.3759e+06 last 1.3759e+06 rows 19 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dplneg2-gw_t6 | dplneg2-gw_t6 | neg | 0.4 | repair_Violations best 1.10837e+06 last 1.10837e+06 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | otc-3250163-24183 | 3250163 | merged_3 | 0.8 | last meaningful line 0.0 h ago (2123/2123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3741528-22322 | 3741528 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3888517-22631 | 3888517 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_3745996_ff_32447 | so_3745996_ff_32447 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3745996_tt_32447 | so_3745996_tt_32447 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 5_1_grt | 13.2 | last meaningful line 3.0 h ago (411/1430 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1110804 | kv3_pv_v2ne | stage1 | 10.4 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-3210270 | kv3_pv_v2ne | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 2.7 | last meaningful line 0.5 h ago (384/385 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3083385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.5 | last meaningful line 0.3 h ago (286/286 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 10.1 | drt_violations best 59 last 59 rows 11 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3332887 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (401/401 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2966892-0-check | ot-rb-2966892-0-check | check | 0.7 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | ot-rb-3439949-0-check | ot-rb-3439949-0-check | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 9.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-2967822-2429 | 2967822 | route | 0.7 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2967955-2138 | 2967955 | route | 0.7 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2968569-18753 | 2968569 | route | 0.7 | last meaningful line 0.1 h ago (490/490 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2969482-13875 | 2969482 | route | 0.7 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3080117-24416 | 3080117 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3084524-25290 | 3084524 | route | 0.5 | last meaningful line 0.1 h ago (364/364 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3084747-12920 | 3084747 | route | 0.5 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3087103-22482 | 3087103 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3112360-19005 | 3112360 | run | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3212157-2164 | 3212157 | base.drc | 0.4 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3234198-31082 | 3234198 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3234597-23204 | 3234597 | run | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3290354-8696 | 3290354 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3486378-2295 | 3486378 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | practical_wright | practical_wright | short | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-365517 | kv3_pv_v2e | 5_2_route | 2.6 | last meaningful line 0.2 h ago (447/448 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1929100 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9099 last 0.9099 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | otc-2083046-23769 | 2083046 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2323775-17354 | 2323775 | base.drc | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2407773-21429 | 2407773 | base.drc | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2497501-9857 | 2497501 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2628574-29673 | 2628574 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2689319-26145 | 2689319 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2857779-21710 | 2857779 | base.drc | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3006924-5941 | 3006924 | base.drc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3039838-29117 | 3039838 | base.drc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v4n-947866 | s2eco-dp_kv3_pv_v4n | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-183800-11218 | 183800 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4098824-23061 | 4098824 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | compassionate_wright | compassionate_wright | eco_f1 | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 5.0 | last meaningful line 4.8 h ago (193/193 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1184635 | s2eco-dp_kv3_pv_v3n | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1481130_ff_73799 | so_1481130_ff_73799 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1481130_tt_73799 | so_1481130_tt_73799 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-4033153 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 5_1_grt | 11.8 | last meaningful line 2.5 h ago (385/1404 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 5_1_grt | 11.7 | last meaningful line 2.5 h ago (351/1366 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-4070157 | dsdv_slice_iq_C__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 7.2 |  | NO-DATA: no log found |  |
| intel2 | so_1014902_ff_29738 | so_1014902_ff_29738 | s2close.queue | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_1014902_tt_29738 | so_1014902_tt_29738 | s2close.queue | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3970230-26804 | 3970230 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-2665999 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 56.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 77.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 23.2 |  | KEEP: c1x_t6.m11eol	S81-DSDV-PREFLOOR	COORD 12-19 order (1): t6 M11 + 11-30 xrt1 swap  |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-2739775 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3908575 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-2832851 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-4011141 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1525215 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 10.2 | last meaningful line 8.5 h ago (1399/2418 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 12.3 | drt_violations best 47 last 47 rows 36 | before-window best 29362, window best 47 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
