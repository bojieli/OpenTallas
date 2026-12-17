# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 3, 'YOUNG': 44, 'NO-DATA': 17, 'KEEP': 15, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 42.1 | last meaningful line 24.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 19.7 | last meaningful line 19.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 12.3 | overflow best 0.3003 last 0.5616 rows 648 | before-window best 0.3003, window best 0.3009 | NO-PROGRESS: overflow best 0.3009 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:43093 -> 10:29002 | GRT-LABEL: DESIGN-FAIL: overflow 29002 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 15.6 | grt rounds 3 overflow 5:40000 -> 10:12188 -> 15:7543 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 32.3 | grt rounds 2 overflow 5:65869 -> 10:54166 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 5_1_grt | 12.5 | last meaningful line 1.2 h ago (330/1337 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 4_1_cts | 12.8 | last meaningful line 3.0 h ago (7091/7091 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 5_1_grt | 12.4 | last meaningful line 1.3 h ago (345/1352 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 8.1 | last meaningful line 0.1 h ago (374/375 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.7 | overflow best 0.297 last 0.3179 rows 403 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hg_v1__r889141819-3645120 | s2eco-dp_kv3_hg_v1__r889141819 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-234423 | s2eco-dp_kv3_pc_v1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2295285_pg_6804 | so_2295285_pg_6804 | pg_check | 1.1 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_3367441_pg_93847 | so_3367441_pg_93847 | pg_check | 0.4 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_858371_ff_94727 | so_858371_ff_94727 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_858371_tt_94727 | so_858371_tt_94727 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 12.6 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-1409844-12278 | 1409844 | drv | 0.8 | last meaningful line 0.8 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1990317-4362 | 1990317 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1084934 | s2eco-dp_kv3_hub_Ei | route | 4.4 | last meaningful line 0.1 h ago (700/700 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-2450490 | s2eco-dp_kv3_sys_c | route | 2.5 | last meaningful line 0.1 h ago (1476/1476 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | s2wide_1514089 | s2wide_1514089 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 5_1_grt | 12.8 | last meaningful line 1.2 h ago (378/1384 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c3x_C__t1-2726719 | dsdv_slice_c3x_C__t1 | selrange | 1.6 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1933035 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.8 | last meaningful line 2.7 h ago (342/1351 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 5_1_grt | 10.3 | last meaningful line 2.0 h ago (336/1344 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 5_1_grt | 11.1 | last meaningful line 2.5 h ago (335/1343 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2825367 | dsdv_slice_lepw_mu_C__t1 | 3_4_place_resized | 3.5 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.8 | last meaningful line 0.5 h ago (387/388 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3353166 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1377131-9439 | 1377131 | do | 3.9 | last meaningful line 0.1 h ago (8024/8024 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1529130-16133 | 1529130 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1533086-17710 | 1533086 | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2536790-13892 | 2536790 | do | 3.6 | last meaningful line 0.1 h ago (6787/6787 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | ppr-dpkit-dsdv_slice_lepw_mus_C__t1-2310808-1440288 | ppr-dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ppr-dsdv-iqPlainplainBIN1217_iq-1533751 | ppr-dsdv-iqPlainplainBIN1217_iq | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | ppr-dsdv-musEdgeedgeFit1217_mus-1531272 | ppr-dsdv-musEdgeedgeFit1217_mus | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 4.0 | last meaningful line 0.2 h ago (457/457 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 5.6 | last meaningful line 0.2 h ago (508/508 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 4.0 | last meaningful line 0.1 h ago (459/459 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 4.3 | last meaningful line 0.4 h ago (457/457 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1149351 | s2eco-dp_kv3_pv_v6n | s2close.queue | 2.3 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | so_2721073_pg_92086 | so_2721073_pg_92086 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 10.9 | drt_violations best 195632 last 195632 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | eco2-trial-865516 | eco2-trial | eco2 | 3.3 | last meaningful line 0.1 h ago (535/535 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-2034396-26888 | 2034396 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3195895-2116 | 3195895 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-702913 | s2eco-dp_kv3_pc_v1 | route | 3.1 | last meaningful line 0.2 h ago (459/459 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3557898 | s2eco-dp_kv3_pc_v1 | route | 2.5 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1533701 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | so_1365243_pg_17967 | so_1365243_pg_17967 | pg_check | 0.9 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_2989683_ff_39428 | so_2989683_ff_39428 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2989683_tt_39428 | so_2989683_tt_39428 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2505432-25325 | 2505432 | s2close.queue | 4.1 | last meaningful line 4.0 h ago (7/7 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1161677 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 4.5 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.0 | last meaningful line 0.5 h ago (346/1350 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-412004 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 4.8 | last meaningful line 1.0 h ago (374/1381 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-117026-32048 | 117026 | route | 4.9 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 6.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-932882 | col_h9_r0_p1__t1 | abstract_exact | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1550469 | col_h9_r0_p1__t1 | abstract_exact | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2218986-14193 | 2218986 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2260527-22981 | 2260527 | abstract_exact | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1825428_short_19b98519e9 | so_1825428_short_19b98519e9 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 16.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 16.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 37.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 37.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.9 | last meaningful line 10.3 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 8.4 | last meaningful line 0.5 h ago (157/157 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 42.3 | last meaningful line 0.1 h ago (3114/3114 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 13.0 | last meaningful line 0.0 h ago (2297/2297 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 12.4 | last meaningful line 6.5 h ago (258/266 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 8.0 | last meaningful line 0.0 h ago (6143/6143 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 14.0 | drt_violations best 61 last 61 rows 10 | before-window best 170812, window best 61 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 12.4 | last meaningful line 11.8 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 11.76 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 13.1 | repair_Violations best 347809 last 347809 rows 108 | before-window best 447299, window best 347809 | PROGRESS: repair_Violations improved 22.2 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 13.0 | repair_Violations best 443186 last 443186 rows 100 | before-window best 561416, window best 443186 | PROGRESS: repair_Violations improved 21.1 % in window |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 6.8 | last meaningful line 0.0 h ago (1335/1335 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 11.2 | drt_violations best 173271 last 173271 rows 1 | before-window best 173271, window best 173271 | PROGRESS: drt_violations: active iteration at 60476 < best completed total 173271 (in-iter |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 7.4 | last meaningful line 0.2 h ago (518/518 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 7.4 | last meaningful line 7.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 15.6 | last meaningful line 10.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 7.7 | drt_violations best 15952 last 15952 rows 2 | before-window best 112183, window best 15952 | PROGRESS: drt_violations improved 85.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
