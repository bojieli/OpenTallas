# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 70, 'NO-DATA': 16, 'KEEP': 13, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 16.5 | overflow best 0.2964 last 0.4978 rows 332 | before-window best 0.2978, window best 0.2964 | NO-PROGRESS: overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-LEAF-RTL decides; ne |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 53.9 | last meaningful line 20.4 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.0 | last meaningful line 14.5 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.9 | last meaningful line 16.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 15.9 | last meaningful line 14.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 17.9 | last meaningful line 16.3 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 21.1 | last meaningful line 19.5 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 53.4 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 19.7 | last meaningful line 16.8 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 16.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | 5_1_grt | 12.5 | grt rounds 11 overflow 5:15572 -> 6:6155 -> 7:5112 -> 8:5814 -> 9:4808 -> 10:4375 | GRT-LABEL: DESIGN-FAIL: overflow 4375 at round 10 > 1000 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 49.4 | last meaningful line 3.0 h ago (1393/2398 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-331879 | s2eco-dp_kv3_hub_Wo | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | so_983906_short_ac68edd0d3 | so_983906_short_ac68edd0d3 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3562697 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 1.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3580734 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 1.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dplneg2-gw_t1 | dplneg2-gw_t1 | neg | 1.2 | repair_Violations best 804503 last 804503 rows 39 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dplneg2-gw_t6 | dplneg2-gw_t6 | neg | 1.1 | repair_Violations best 596936 last 596936 rows 37 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dplneg2-lo_t2_z | dplneg2-lo_t2_z | neg | 0.0 | repair_Violations best 4.83949e+06 last 4.83949e+06 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dplneg2-lo_t3_z | dplneg2-lo_t3_z | neg | 0.0 | repair_Violations best 3.67851e+06 last 3.67851e+06 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dplneg2-old_t1 | dplneg2-old_t1 | neg | 0.1 | repair_Violations best 3.70154e+06 last 3.70154e+06 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dplneg2-pl_t1 | dplneg2-pl_t1 | neg | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dplneg2-pl_t1_z | dplneg2-pl_t1_z | neg | 0.0 | repair_Violations best 4.82521e+06 last 4.82521e+06 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dplneg2-pl_t6_z | dplneg2-pl_t6_z | neg | 0.0 | repair_Violations best 9.99378e+06 last 9.99378e+06 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | otc-3741528-22322 | 3741528 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3888517-22631 | 3888517 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | so_3745996_ff_32447 | so_3745996_ff_32447 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | so_3745996_tt_32447 | so_3745996_tt_32447 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v2ne-3210270 | kv3_pv_v2ne | 3_3_place_gp | 1.1 | overflow best 0.6411 last 0.6411 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 3.4 | last meaningful line 0.5 h ago (388/389 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3083385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.3 | last meaningful line 1.0 h ago (286/286 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 10.9 | drt_violations best 59 last 59 rows 11 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3332887 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9359 last 0.9405 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2966892-0-check | ot-rb-2966892-0-check | check | 1.4 | last meaningful line 0.2 h ago (269/269 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | ot-rb-3439949-0-check | ot-rb-3439949-0-check | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3612574-0-check | ot-rb-3612574-0-check | check | 0.6 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | ot-rb-3738366-0-check | ot-rb-3738366-0-check | check | 0.4 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 10.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2967822-2429 | 2967822 | route | 1.4 | last meaningful line 0.1 h ago (421/421 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2968569-18753 | 2968569 | route | 1.4 | last meaningful line 0.2 h ago (496/496 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2969482-13875 | 2969482 | route | 1.4 | last meaningful line 0.1 h ago (463/463 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-3084524-25290 | 3084524 | route | 1.3 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3084747-12920 | 3084747 | route | 1.3 | last meaningful line 0.2 h ago (274/274 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3112360-19005 | 3112360 | run | 1.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-3234198-31082 | 3234198 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3234597-23204 | 3234597 | run | 1.1 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-3290354-8696 | 3290354 | run | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3516383-26381 | 3516383 | route | 0.7 | last meaningful line 0.1 h ago (260/260 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3633748-14092 | 3633748 | route | 0.6 | last meaningful line 0.2 h ago (142/142 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3759278-6507 | 3759278 | route | 0.4 | last meaningful line 0.2 h ago (144/144 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3818806-19895 | 3818806 | route | 0.3 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3869305-3213 | 3869305 | check | 0.2 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3899414-15829 | 3899414 | drc_truth | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3963031-4946 | 3963031 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_3865344_ff_46712 | so_3865344_ff_46712 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3865344_tt_46712 | so_3865344_tt_46712 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3968915 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4094463 | kv3_hub_Wi | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-365517 | kv3_pv_v2e | 5_2_route | 3.3 | drt_violations best 114370 last 114370 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1929100 | kv3_pv_v4n | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 0.6 | last meaningful line 0.2 h ago (8595/8595 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3126827-15940 | 3126827 | route | 0.7 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3146205-8542 | 3146205 | route | 0.7 | last meaningful line 0.1 h ago (409/409 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3316469-32590 | 3316469 | route | 0.6 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3681127-26819 | 3681127 | route | 0.4 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3707041-25193 | 3707041 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3797156-1114 | 3797156 | route | 0.3 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3825914-27029 | 3825914 | route | 0.3 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3836155-26025 | 3836155 | route | 0.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3886218-18357 | 3886218 | route | 0.2 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4159993-10806 | 4159993 | route | 0.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4174036-17706 | 4174036 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4177005-13609 | 4177005 | route | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v4n-947866 | s2eco-dp_kv3_pv_v4n | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-1007553-8710 | 1007553 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1036310-11938 | 1036310 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1061618-23176 | 1061618 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-954780-26336 | 954780 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-979159-23356 | 979159 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | compassionate_wright | compassionate_wright | eco_f1 | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 5.7 | last meaningful line 5.5 h ago (193/193 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | otc-59053-17073 | 59053 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1184635 | s2eco-dp_kv3_pv_v3n | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-4033153 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 0.8 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-2261840 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-2207720 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | 5_1_grt | 12.5 | last meaningful line 3.3 h ago (351/1368 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-4070157 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8751 last 0.8751 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-1259894 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-1014902-0-digest | ot-rb-1014902-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 7.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-178090-29357 | 178090 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_4143802_ff_17221 | so_4143802_ff_17221 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_4143802_tt_17221 | so_4143802_tt_17221 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3421501 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.5 |  | KEEP: t6_live/m11	S81-DSDV-PREFLOOR	COORD 12-19 order (1): t6 live-plan regen M11 meas |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 57.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 78.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 23.9 |  | KEEP: c1x_t6.m11eol	S81-DSDV-PREFLOOR	COORD 12-19 order (1): t6 M11 + 11-30 xrt1 swap  |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 13.1 | drt_violations best 35 last 35 rows 47 | before-window best 5373, window best 35 | PROGRESS: drt_violations improved 99.3 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
