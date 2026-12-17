# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 77, 'NO-DATA': 23, 'KEEP': 18, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 40.1 | last meaningful line 24.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 17.7 | last meaningful line 17.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 10.8 | overflow best 0.298 last 0.4695 rows 422 | before-window best 0.298, window best 0.2984 | NO-PROGRESS: overflow best 0.2984 vs 0.298 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 13.6 | grt rounds 3 overflow 5:40000 -> 10:12188 -> 15:7543 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 30.3 | grt rounds 1 overflow 5:65869 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 5_1_grt | 11.2 | last meaningful line 1.5 h ago (331/1338 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 4_1_cts | 10.8 | last meaningful line 1.0 h ago (7091/7091 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 10.4 | last meaningful line 0.1 h ago (9153/9153 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.1 | last meaningful line 2.3 h ago (10141/10141 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | generate_abstract | 10.3 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | abstract_exact | 5.9 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-787341 | ot_s81sl_leaf__t7 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (340/1347 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.3 | overflow best 0.2993 last 0.2993 rows 162 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 4.7 | overflow best 0.297 last 0.2986 rows 199 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-2004542-1211 | 2004542 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2581330-10558 | 2581330 | route | 2.3 | last meaningful line 0.1 h ago (551/551 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-908588-28888 | 908588 | grt | 3.2 | last meaningful line 0.3 h ago (89/90 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hg_v1__r889141819-3645120 | s2eco-dp_kv3_hg_v1__r889141819 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1411584_short_e4071e3b6f | so_1411584_short_e4071e3b6f | generate_abstract | 0.4 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_1565153_short_5e58af2ff1 | so_1565153_short_5e58af2ff1 | abstract_exact | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.4 | last meaningful line 4.5 h ago (258/264 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 5_1_grt | 10.7 | last meaningful line 3.3 h ago (386/1396 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 10.6 | last meaningful line 1.5 h ago (336/336 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 6.3 | last meaningful line 5.0 h ago (1338/2357 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | otc-31120-30570 | 31120 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3250847-5280 | 3250847 | run | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3332241-4339 | 3332241 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-bk_sel__t2-2150081 | s2eco-bk_sel__t2 | route | 3.9 | last meaningful line 0.2 h ago (599/599 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-1316665 | s2eco-dp_kv3_hroot | route | 1.5 | last meaningful line 0.2 h ago (518/518 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1084934 | s2eco-dp_kv3_hub_Ei | route | 2.4 | last meaningful line 0.2 h ago (633/633 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-2450490 | s2eco-dp_kv3_sys_c | route | 0.5 | last meaningful line 0.0 h ago (1226/1226 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2759542_ff_96423 | so_2759542_ff_96423 | sta | 1.1 | last meaningful line 0.1 h ago (85191/85191 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_3760738_ff_86109 | so_3760738_ff_86109 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3760738_tt_86109 | so_3760738_tt_86109 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1183615-10662 | 1183615 | second_scan | 0.1 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 5_1_grt | 10.5 | last meaningful line 0.8 h ago (331/1337 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-3726018 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.1 | overflow best 0.6637 last 0.6637 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1933035 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.8 | last meaningful line 0.8 h ago (342/1347 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (336/337 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 6.0 | last meaningful line 1.5 h ago (6106/6106 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 5_1_grt | 9.1 | last meaningful line 0.5 h ago (335/1339 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2825367 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.5 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.8 | last meaningful line 0.2 h ago (375/376 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-405504 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8477 last 0.8646 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 13.4 | last meaningful line 1.8 h ago (336/1343 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-1452513 | kv3_hgi_v6 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6503 last 0.7087 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1349903 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7324 last 0.7328 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-1423490 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9416 last 0.9416 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1353193 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.2 | overflow best 0.7017 last 0.7065 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3353166 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 2.5 | overflow best 0.64 last 0.64 rows 29 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | otc-1377131-9439 | 1377131 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-1699135-4103 | 1699135 | stage1 | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2224327-7409 | 2224327 | do | 1.7 | last meaningful line 0.0 h ago (1216/1216 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-2536790-13892 | 2536790 | do | 1.6 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 4.8 | last meaningful line 0.1 h ago (510/510 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 2.0 | last meaningful line 0.2 h ago (445/445 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 3.6 | last meaningful line 0.2 h ago (457/457 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 2.0 | last meaningful line 0.2 h ago (447/447 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 2.3 | last meaningful line 0.4 h ago (447/447 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-1149351 | s2eco-dp_kv3_pv_v6n | s2close.queue | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_1148942_short_53e33a6519 | so_1148942_short_53e33a6519 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 9.2 | drt_violations best 173271 last 173271 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 8.9 | last meaningful line 0.7 h ago (389/390 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 8.5 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eco2-trial-865516 | eco2-trial | eco2 | 1.3 | last meaningful line 0.3 h ago (148/148 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-2034396-26888 | 2034396 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2405180 | s2eco-dp_kv3_pc | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-702913 | s2eco-dp_kv3_pc_v1 | route | 1.1 | last meaningful line 0.1 h ago (443/443 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3557898 | s2eco-dp_kv3_pc_v1 | route | 0.5 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 5.4 | last meaningful line 0.2 h ago (464/464 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 9.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1533701 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_1365243_ff_17967 | so_1365243_ff_17967 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_1365243_tt_17967 | so_1365243_tt_17967 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2505432-25325 | 2505432 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1326062 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1161677 | dsdv_slice_c3x_C__t1 | selrange | 2.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (93/93 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-412004 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-75475 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 4.9 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-781747 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 4.7 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-1895078 | sle_su_c | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8341 last 0.8341 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 5.7 | drt_violations best 112183 last 112183 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | otc-117026-32048 | 117026 | route | 2.9 | last meaningful line 0.2 h ago (555/555 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 4.3 | last meaningful line 4.3 h ago (51/51 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | otc-1704007-19373 | 1704007 | merged_34 | 2.3 | last meaningful line -0.0 h ago (743/743 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2432198-15286 | 2432198 | 3_5_place_dp | 4.1 | last meaningful line 2.3 h ago (70/70 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | otc-2766476-4595 | 2766476 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3648244-1186 | 3648244 | 3_5_place_dp | 3.1 | last meaningful line 3.0 h ago (53/53 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-3907134-12979 | 3907134 | do | 3.0 | last meaningful line 1.0 h ago (1714/1714 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 4.7 |  | NO-DATA: no log found |  |
| intel2 | romantic_cannon | romantic_cannon | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_1233291_ff_3813 | so_1233291_ff_3813 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_1233291_tt_3813 | so_1233291_tt_3813 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_1565693_ff_50815 | so_1565693_ff_50815 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_1565693_tt_50815 | so_1565693_tt_50815 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_1647817_pg_66153 | so_1647817_pg_66153 | pg_check | 1.5 | last meaningful line 0.0 h ago (1024/1024 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_2725670_short_fd172368d0 | so_2725670_short_fd172368d0 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-932882 | col_h9_r0_p1__t1 | 5_2_route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1550469 | col_h9_r0_p1__t1 | 5_2_route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1178626-24451 | 1178626 | shorts | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1229005-20810 | 1229005 | parent_only_39 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1253854-31167 | 1253854 | parent_only_38 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1374872-17100 | 1374872 | merged_42 | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p1__t1__pv697f40c9-2479935 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1352408 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 14.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 14.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 35.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 35.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 10.5 | last meaningful line 0.3 h ago (7860/7860 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 9.9 | last meaningful line 8.0 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 8 h < 12 h: silence is not a stall while the CPU work |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.9 | last meaningful line 8.3 h ago (86/86 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 6.4 | last meaningful line 0.3 h ago (150/150 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 7.6 | last meaningful line 0.1 h ago (589/589 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 7.0 | last meaningful line 0.2 h ago (520/520 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 40.3 | last meaningful line 0.3 h ago (3000/3000 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 11.0 | last meaningful line 0.0 h ago (1326/1326 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 10.8 | last meaningful line 0.0 h ago (8205/8205 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 12.0 | drt_violations best 170812 last 170812 rows 1 | before-window best 170812, window best 170812 | PROGRESS: drt_violations: active iteration at 42529 < best completed total 170812 (in-iter |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 10.4 | last meaningful line 9.8 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.1 | repair_Violations best 374320 last 374320 rows 88 | before-window best 563643, window best 374320 | PROGRESS: repair_Violations improved 33.6 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 11.0 | repair_Violations best 472036 last 472036 rows 85 | before-window best 635078, window best 472036 | PROGRESS: repair_Violations improved 25.7 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 10.3 | overflow best 0.3003 last 0.5853 rows 459 | before-window best 0.3138, window best 0.3003 | PROGRESS: overflow improved 4.3 % in window |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 13.6 | last meaningful line 8.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
