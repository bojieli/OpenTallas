# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 12:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 62, 'NO-DATA': 15, 'KEEP': 14, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 41.3 | last meaningful line 24.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 19.0 | last meaningful line 18.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 18.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 11.5 | overflow best 0.3003 last 0.4588 rows 572 | before-window best 0.3003, window best 0.3009 | NO-PROGRESS: overflow best 0.3009 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 14.9 | grt rounds 3 overflow 5:40000 -> 10:12188 -> 15:7543 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 31.6 | grt rounds 1 overflow 5:65869 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 5_1_grt | 12.4 | last meaningful line 2.8 h ago (331/1341 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 5_1_grt | 11.8 | last meaningful line 0.5 h ago (330/1334 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 4_1_cts | 12.0 | last meaningful line 2.3 h ago (7091/7091 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 5_1_grt | 11.7 | last meaningful line 0.5 h ago (345/1350 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 7.4 | last meaningful line 3.5 h ago (10141/10141 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | abstract_exact | 11.6 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.0 | overflow best 0.297 last 0.5085 rows 315 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | otc-2643154-32541 | 2643154 | abstract_exact | 0.8 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-908588-28888 | 908588 | grt | 4.5 | last meaningful line 0.1 h ago (107/108 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hg_v1__r889141819-3645120 | s2eco-dp_kv3_hg_v1__r889141819 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2295285_pg_6804 | so_2295285_pg_6804 | pg_check | 0.3 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3367441_ff_93847 | so_3367441_ff_93847 | sta | 0.4 | last meaningful line 0.0 h ago (5692/5692 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3367441_tt_93847 | so_3367441_tt_93847 | sta | 0.4 | last meaningful line 0.0 h ago (6105/6105 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.6 | last meaningful line 5.8 h ago (258/265 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.9 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-1409844-12278 | 1409844 | drv | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3332241-4339 | 3332241 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-1316665 | s2eco-dp_kv3_hroot | route | 2.7 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1084934 | s2eco-dp_kv3_hub_Ei | route | 3.7 | last meaningful line 0.2 h ago (641/641 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-2450490 | s2eco-dp_kv3_sys_c | route | 1.8 | last meaningful line 0.0 h ago (1421/1421 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | so_2759542_pg_96423 | so_2759542_pg_96423 | pg_check | 1.1 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_448932_ff_17697 | so_448932_ff_17697 | sta | 1.0 | last meaningful line 0.8 h ago (62/62 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1270768-14558 | 1270768 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 5_1_grt | 11.8 | last meaningful line 2.0 h ago (331/1341 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 5_1_grt | 12.0 | last meaningful line 0.5 h ago (378/1382 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c3x_C__t1-2726719 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1933035 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.0 | last meaningful line 2.0 h ago (342/1350 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 5_1_grt | 9.5 | last meaningful line 1.3 h ago (336/1342 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 5_1_grt | 10.3 | last meaningful line 1.8 h ago (335/1342 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2825367 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.7 | last meaningful line 0.2 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.0 | last meaningful line 0.4 h ago (383/384 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 14.7 | last meaningful line 3.0 h ago (336/1345 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-1452513 | kv3_hgi_v6 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6218/6218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3353166 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1377131-9439 | 1377131 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (7832/7832 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-1699135-4103 | 1699135 | stage1 | 1.3 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2536790-13892 | 2536790 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (6667/6667 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 6.0 | last meaningful line 0.2 h ago (518/518 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 3.3 | last meaningful line 0.4 h ago (451/451 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 4.9 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 3.2 | last meaningful line 0.2 h ago (453/453 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 3.6 | last meaningful line 0.4 h ago (453/453 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1149351 | s2eco-dp_kv3_pv_v6n | s2close.queue | 1.6 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_2721073_short_32f18cae4d | so_2721073_short_32f18cae4d | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 10.5 | drt_violations best 173271 last 173271 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 10.2 | drt_violations best 195632 last 195632 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | eco2-trial-865516 | eco2-trial | eco2 | 2.5 | last meaningful line 0.2 h ago (527/527 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-2034396-26888 | 2034396 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2405180 | s2eco-dp_kv3_pc | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-702913 | s2eco-dp_kv3_pc_v1 | route | 2.4 | last meaningful line 0.2 h ago (453/453 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3557898 | s2eco-dp_kv3_pc_v1 | route | 1.7 | last meaningful line 0.2 h ago (449/449 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1533701 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | so_1365243_pg_17967 | so_1365243_pg_17967 | pg_check | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2989683_ff_39428 | so_2989683_ff_39428 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2989683_tt_39428 | so_2989683_tt_39428 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2505432-25325 | 2505432 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (7/7 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1326062 | s2eco-dp_kv3_pc | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1161677 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 3.7 | last meaningful line 0.2 h ago (80/80 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-412004 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 4.0 | last meaningful line 0.3 h ago (374/1378 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-1895078 | sle_su_c | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 7.0 | drt_violations best 112183 last 112183 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | otc-117026-32048 | 117026 | route | 4.1 | last meaningful line 0.2 h ago (615/615 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 5.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | otc-3473457-30009 | 3473457 | ppr | 1.0 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3648244-1186 | 3648244 | 3_5_place_dp | 4.4 | last meaningful line 4.3 h ago (53/53 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | otc-3971615-29679 | 3971615 | do | 0.8 | last meaningful line 0.5 h ago (1816/1816 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-577317-22127 | 577317 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-661448-25602 | 661448 | - | 6.0 |  | NO-DATA: no log found |  |
| intel2 | so_1233291_short_e471aa405c | so_1233291_short_e471aa405c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-932882 | col_h9_r0_p1__t1 | 5_3_fillcell | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1550469 | col_h9_r0_p1__t1 | 5_2_route | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-2479935 | s2eco-dp_col_h9_r0_p1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1352408 | col_h10_r0_p1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 15.5 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 15.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 36.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 36.7 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 11.1 | last meaningful line 9.3 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 9.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.2 | last meaningful line 9.5 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 9.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 7.7 | last meaningful line 0.7 h ago (153/153 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 41.5 | last meaningful line 1.0 h ago (3054/3054 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 12.2 | last meaningful line 0.0 h ago (1804/1804 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 7.6 | last meaningful line 6.3 h ago (1338/2357 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 7.3 | last meaningful line 2.8 h ago (6106/6106 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 13.2 | drt_violations best 14919 last 14919 rows 3 | before-window best 170812, window best 14919 | PROGRESS: drt_violations improved 91.3 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.6 | last meaningful line 11.0 h ago (99/99 lines) | PROGRESS: computing (1.01 cores), quiet 11.01 h < 12 h: silence is not a stall while the C |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 12.4 | repair_Violations best 357210 last 357210 rows 101 | before-window best 484329, window best 357210 | PROGRESS: repair_Violations improved 26.2 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 12.2 | repair_Violations best 453575 last 453575 rows 94 | before-window best 586879, window best 453575 | PROGRESS: repair_Violations improved 22.7 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 6.6 | last meaningful line 0.2 h ago (512/512 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 14.8 | last meaningful line 10.0 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
