# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 65, 'NO-DATA': 19, 'KEEP': 14, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 41.1 | last meaningful line 24.2 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 18.7 | last meaningful line 18.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 11.3 | overflow best 0.3003 last 0.4409 rows 547 | before-window best 0.3003, window best 0.3009 | NO-PROGRESS: overflow best 0.3009 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 14.6 | grt rounds 3 overflow 5:40000 -> 10:12188 -> 15:7543 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 31.3 | grt rounds 1 overflow 5:65869 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 5_1_grt | 12.2 | last meaningful line 2.5 h ago (331/1340 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 5_1_grt | 11.5 | last meaningful line 0.3 h ago (330/332 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 4_1_cts | 11.8 | last meaningful line 2.0 h ago (7091/7091 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 5_1_grt | 11.4 | last meaningful line 0.3 h ago (345/1349 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 7.1 | last meaningful line 3.3 h ago (10141/10141 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | abstract_exact | 11.3 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 5.7 | overflow best 0.297 last 0.62 rows 288 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | otc-2643154-32541 | 2643154 | abstract_exact | 0.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-908588-28888 | 908588 | grt | 4.2 | last meaningful line 0.2 h ago (101/102 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hg_v1__r889141819-3645120 | s2eco-dp_kv3_hg_v1__r889141819 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2156819_ff_8548 | so_2156819_ff_8548 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2156819_tt_8548 | so_2156819_tt_8548 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2295285_pg_6804 | so_2295285_pg_6804 | pg_check | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3367441_ff_93847 | so_3367441_ff_93847 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3367441_tt_93847 | so_3367441_tt_93847 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ap-render-so_3760738_ff_86109-1033987 | ap-render-so_3760738_ff_86109 | dump | 0.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.4 | last meaningful line 5.5 h ago (258/265 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.6 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-3250847-5280 | 3250847 | run | 1.7 | last meaningful line 0.2 h ago (32/32 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-3332241-4339 | 3332241 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-1316665 | s2eco-dp_kv3_hroot | route | 2.5 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1084934 | s2eco-dp_kv3_hub_Ei | route | 3.4 | last meaningful line 0.2 h ago (639/639 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-2450490 | s2eco-dp_kv3_sys_c | route | 1.5 | last meaningful line 0.1 h ago (1415/1415 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_2759542_pg_96423 | so_2759542_pg_96423 | pg_check | 0.9 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_448932_ff_17697 | so_448932_ff_17697 | sta | 0.8 | last meaningful line 0.5 h ago (62/62 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1270768-14558 | 1270768 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 5_1_grt | 11.5 | last meaningful line 1.8 h ago (331/1340 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 5_1_grt | 11.8 | last meaningful line 0.2 h ago (378/380 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c3x_C__t1-2726719 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1933035 | dsdv_slice_kv512_C__t1 | 5_1_grt | 2.8 | last meaningful line 1.7 h ago (342/1349 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 5_1_grt | 9.3 | last meaningful line 1.0 h ago (336/1342 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 5_1_grt | 10.1 | last meaningful line 1.5 h ago (335/1342 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2825367 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.5 | overflow best 0.7177 last 0.7177 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2310808 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 6.8 | last meaningful line 0.1 h ago (383/384 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-405504 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 14.4 | last meaningful line 2.8 h ago (336/1345 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-1452513 | kv3_hgi_v6 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1349903 | kv3_pv_v4n | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3353166 | svc_lo_dsdv_svc_rs__t5 | 3_4_place_resized | 3.5 | repair_Remaining best 692677 last 692677 rows 602 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-1377131-9439 | 1377131 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (7805/7805 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1699135-4103 | 1699135 | stage1 | 1.0 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2536790-13892 | 2536790 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (6641/6641 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 5.8 | last meaningful line 0.2 h ago (516/516 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 3.0 | last meaningful line 0.1 h ago (451/451 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 4.6 | last meaningful line 0.4 h ago (461/461 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 3.0 | last meaningful line 0.2 h ago (451/451 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 3.3 | last meaningful line 0.2 h ago (453/453 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1149351 | s2eco-dp_kv3_pv_v6n | s2close.queue | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 10.2 | drt_violations best 173271 last 173271 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 9.9 | drt_violations best 195632 last 195632 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | eco2-trial-865516 | eco2-trial | eco2 | 2.3 | last meaningful line 0.0 h ago (518/518 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-2034396-26888 | 2034396 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2405180 | s2eco-dp_kv3_pc | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-702913 | s2eco-dp_kv3_pc_v1 | route | 2.1 | last meaningful line 0.2 h ago (451/451 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3557898 | s2eco-dp_kv3_pc_v1 | route | 1.5 | last meaningful line 0.2 h ago (447/447 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1533701 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_1365243_ff_17967 | so_1365243_ff_17967 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2989683_ff_39428 | so_2989683_ff_39428 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2989683_tt_39428 | so_2989683_tt_39428 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2505432-25325 | 2505432 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (7/7 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1326062 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1161677 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-412004 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (374/376 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-1895078 | sle_su_c | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 6.7 | drt_violations best 112183 last 112183 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | ot-rb-1233291-1-seed.drc | ot-rb-1233291-1-seed.drc | seed.drc | 0.0 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-117026-32048 | 117026 | route | 3.9 | last meaningful line 0.2 h ago (613/613 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 5.3 | last meaningful line 5.3 h ago (51/51 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | otc-1704007-19373 | 1704007 | shorts | 3.3 |  | NO-DATA: empty log |  |
| intel2 | otc-3473457-30009 | 3473457 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-3648244-1186 | 3648244 | 3_5_place_dp | 4.1 | last meaningful line 4.0 h ago (53/53 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-3971615-29679 | 3971615 | do | 0.5 | last meaningful line 0.3 h ago (1816/1816 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-577317-22127 | 577317 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-661448-25602 | 661448 | - | 5.7 |  | NO-DATA: no log found |  |
| intel2 | so_1565693_short_7215392e16 | so_1565693_short_7215392e16 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1647817_short_fc1b978957 | so_1647817_short_fc1b978957 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-932882 | col_h9_r0_p1__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1550469 | col_h9_r0_p1__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-2479935 | s2eco-dp_col_h9_r0_p1__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1352408 | col_h10_r0_p1__t1 | 3_5_place_dp | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_2_route | 15.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 15.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 36.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 36.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 10.9 | last meaningful line 9.0 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 9 h < 12 h: silence is not a stall while the CPU work |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.9 | last meaningful line 9.3 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 7.4 | last meaningful line 0.8 h ago (152/152 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 41.3 | last meaningful line 0.8 h ago (3054/3054 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 12.0 | last meaningful line 0.0 h ago (1732/1732 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 7.3 | last meaningful line 6.0 h ago (1338/2357 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 7.0 | last meaningful line 2.5 h ago (6106/6106 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 13.0 | drt_violations best 25912 last 25912 rows 2 | before-window best 170812, window best 25912 | PROGRESS: drt_violations improved 84.8 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.4 | last meaningful line 10.8 h ago (99/99 lines) | PROGRESS: computing (0.99 cores), quiet 10.76 h < 12 h: silence is not a stall while the C |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 12.1 | repair_Violations best 361081 last 361081 rows 98 | before-window best 489820, window best 361081 | PROGRESS: repair_Violations improved 26.3 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 12.0 | repair_Violations best 457050 last 457050 rows 92 | before-window best 591883, window best 457050 | PROGRESS: repair_Violations improved 22.8 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 6.4 | last meaningful line 0.2 h ago (510/510 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 14.6 | last meaningful line 9.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
