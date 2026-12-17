# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 4, 'YOUNG': 91, 'NO-DATA': 18, 'KEEP': 19, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 38.6 | last meaningful line 23.7 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.7 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 16.2 | last meaningful line 16.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 12.6 | grt rounds 1 overflow 5:95672 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:7578 -> 10:4089 | GRT-LABEL: DESIGN-FAIL: overflow 4089 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 12.1 | grt rounds 3 overflow 5:40000 -> 10:12188 -> 15:7543 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 28.8 | grt rounds 4 overflow 5:62363 -> 10:54938 -> 15:46278 -> 20:45697 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 5_1_grt | 9.7 | last meaningful line 0.1 h ago (331/332 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 9.0 | last meaningful line 0.0 h ago (7596/7596 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 4_1_cts | 9.3 | last meaningful line 0.0 h ago (7058/7058 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 8.9 | last meaningful line 0.2 h ago (8772/8772 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.6 | last meaningful line 0.8 h ago (10141/10141 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_3_fillcell | 8.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_2_route | 4.4 | drt_violations best 44353 last 44353 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3022703 | ot_s81sl_leaf__t7 | postplace_setup | 2.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.8 | overflow best 0.3225 last 0.3225 rows 37 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 4.9 | last meaningful line 0.8 h ago (148/148 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.2 | overflow best 0.297 last 0.5484 rows 67 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-2581330-10558 | 2581330 | route | 0.8 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2773211-27561 | 2773211 | measure | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 6.6 | last meaningful line 5.0 h ago (2302/2302 lines) | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc10 | otc-3645131-25826 | 3645131 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-908588-28888 | 908588 | grt | 1.7 | last meaningful line 0.1 h ago (73/74 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 5.5 | last meaningful line 0.2 h ago (508/508 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.9 | last meaningful line 3.0 h ago (258/263 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 5_1_grt | 9.2 | last meaningful line 1.8 h ago (386/1394 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.8 | last meaningful line 2.3 h ago (333/1342 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 9.1 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 4.8 | last meaningful line 3.5 h ago (1338/2353 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1894527-2864 | 1894527 | dump_FF_min | 0.4 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1894528-28506 | 1894528 | dump_FF_min | 0.4 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2076607-17639 | 2076607 | witness | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2090174-13831 | 2090174 | drv | 0.2 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-924573-12511 | 924573 | run | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-bk_sel__t2-2150081 | s2eco-bk_sel__t2 | route | 2.4 | last meaningful line 0.1 h ago (585/585 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1084934 | s2eco-dp_kv3_hub_Ei | route | 0.9 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-3224427 | s2eco-dp_kv3_pc | route | 2.2 | last meaningful line 0.2 h ago (602/602 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 5.5 | last meaningful line 0.0 h ago (1230/1230 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | so_573234_pg_27322 | so_573234_pg_27322 | abstract_exact | 1.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | abstract_exact | 12.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-166736-19955 | 166736 | probe_ap | 0.6 | last meaningful line 0.5 h ago (31/31 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-392429-21867 | 392429 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 5_1_grt | 9.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 9.3 | last meaningful line 0.1 h ago (7858/7858 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1933035 | dsdv_slice_kv512_C__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5877/5877 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 4.5 | last meaningful line 0.2 h ago (6106/6106 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2451622 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.9 | last meaningful line 0.3 h ago (336/338 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3625073 | kv3_hgi_v6 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.192 last 0.192 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v8-509696 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 10.5 | drt_violations best 170812 last 170812 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1843291 | kv3_pv_v4n | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | stage1 | 14.3 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-425445 | ot_s81sl_leaf__t16 | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-428745 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4776 last 4776 rows 1265 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1169656 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3353166 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 1.0 | repair_Viol best 4116 last 4116 rows 456 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | otc-1377131-9439 | 1377131 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1389483-9386 | 1389483 | stage1 | 1.5 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2224327-7409 | 2224327 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2536790-13892 | 2536790 | do | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2770298-6831 | 2770298 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3484524-16009 | 3484524 | 3_5_place_dp | 2.3 | last meaningful line 0.5 h ago (55/55 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 3.3 | last meaningful line 0.2 h ago (500/500 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 0.5 | last meaningful line 0.1 h ago (176/176 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 2.1 | last meaningful line 0.2 h ago (449/449 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3660361 | s2eco-dp_kv3_pc_v1 | route | 0.5 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 0.8 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2286965_ff_52322 | so_2286965_ff_52322 | sta | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2286965_tt_52322 | so_2286965_tt_52322 | sta | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (390/391 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (383/384 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 8.8 | overflow best 0.3003 last 0.4013 rows 332 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 7.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3555788-4561 | 3555788 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2405180 | s2eco-dp_kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3889463 | s2eco-dp_kv3_pc_v1 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 3.9 | last meaningful line 0.4 h ago (454/454 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 7.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc9 | goofy_rosalind | goofy_rosalind | route | 0.8 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2505432-25325 | 2505432 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 3.9 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2372256 | s2eco-dp_kv3_pc | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | busy_jemison | busy_jemison | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1161677 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (84/84 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-814360 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-412004 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-75475 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 3.4 | overflow best 0.2994 last 0.3253 rows 59 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-781747 | dsdv_slice_lepe_nh_mus_C__t1 | 2_4_floorplan_pdn | 3.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-970482 | sle_su_c | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 4.2 | last meaningful line 0.2 h ago (374/375 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-117026-32048 | 117026 | route | 1.4 | last meaningful line 0.1 h ago (541/541 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-1179715-4239 | 1179715 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 2.8 | last meaningful line 2.8 h ago (51/51 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | otc-1704007-19373 | 1704007 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| intel2 | otc-218694-22223 | 218694 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (6088/6088 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | otc-2432198-15286 | 2432198 | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (70/70 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3262923-11252 | 3262923 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (50/50 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3648244-1186 | 3648244 | 3_5_place_dp | 1.6 | last meaningful line 1.5 h ago (53/53 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3705354-26299 | 3705354 | report | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3907134-12979 | 3907134 | 3_3_place_gp | 1.5 | overflow best 0.1991 last 0.2812 rows 72 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | so_1647817_tt_66153 | so_1647817_tt_66153 | sta | 0.8 | last meaningful line 0.0 h ago (65831/65831 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_2550438_ff_25637 | so_2550438_ff_25637 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_2550438_tt_25637 | so_2550438_tt_25637 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_2725670_pg_26017 | so_2725670_pg_26017 | pg_check | 1.0 | last meaningful line 0.8 h ago (19/19 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-932882 | col_h9_r0_p1__t1 | 5_2_route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1550469 | col_h9_r0_p1__t1 | 5_2_route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1407984-0-digest | ot-rb-1407984-0-digest | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1178626-24451 | 1178626 | macros_only_19 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1229005-20810 | 1229005 | macros_only_2 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1253854-31167 | 1253854 | macros_only_2 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1374872-17100 | 1374872 | macros_only.clip | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1790191 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 12.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 13.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 34.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 33.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | otc-3649959-5105 | 3649959 | abstract_exact | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 8.4 | last meaningful line 6.5 h ago (83/83 lines) | PROGRESS: computing (1 cores), quiet 6.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.4 | last meaningful line 6.8 h ago (86/86 lines) | PROGRESS: computing (0.97 cores), quiet 6.76 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 6.1 | last meaningful line 0.1 h ago (511/511 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 38.8 | last meaningful line 3.8 h ago (2994/2994 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 9.5 | last meaningful line 0.0 h ago (970/970 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | abstract_exact | 11.1 | last meaningful line 0.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 6.8 | last meaningful line 3.0 h ago (6097/6097 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (6182/6183 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.9 | last meaningful line 8.3 h ago (99/99 lines) | PROGRESS: computing (1.01 cores), quiet 8.26 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 9.6 | repair_Violations best 395856 last 395856 rows 74 | before-window best 745952, window best 395856 | PROGRESS: repair_Violations improved 46.9 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 9.5 | repair_Violations best 500471 last 500471 rows 74 | before-window best 709829, window best 500471 | PROGRESS: repair_Violations improved 29.5 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 9.3 | overflow best 0.298 last 0.4088 rows 336 | before-window best 0.8189, window best 0.298 | PROGRESS: overflow improved 63.6 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 8.5 | last meaningful line 0.1 h ago (1354/1354 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 8.1 | last meaningful line 0.4 h ago (513/513 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 9.1 | last meaningful line 0.4 h ago (492/492 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 12.1 | last meaningful line 7.3 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
