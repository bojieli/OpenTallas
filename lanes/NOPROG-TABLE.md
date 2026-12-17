# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 3, 'YOUNG': 100, 'NO-DATA': 15, 'KEEP': 17, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 38.1 | last meaningful line 23.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 15.7 | last meaningful line 15.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 12.7 | last meaningful line 12.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 11.8 | grt rounds 3 overflow 5:89002 -> 10:36952 -> 15:29035 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.6 | grt rounds 3 overflow 5:40000 -> 10:12188 -> 15:7543 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 28.3 | grt rounds 4 overflow 5:62363 -> 10:54938 -> 15:46278 -> 20:45697 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | acl-2371390 | acl | s2close.queue | 2.7 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 5_1_grt | 9.2 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 8.5 | last meaningful line 0.1 h ago (7513/7513 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 4_1_cts | 8.8 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 8.4 | last meaningful line 0.1 h ago (8742/8742 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (10141/10141 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_2_route | 3.9 | drt_violations best 44353 last 44353 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3022703 | ot_s81sl_leaf__t7 | 3_3_place_gp | 2.4 | last meaningful line 1.8 h ago (287/287 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 3.3 | overflow best 0.6678 last 0.6678 rows 27 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 4.4 | last meaningful line 1.3 h ago (147/147 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.7 | overflow best 0.6414 last 0.6414 rows 29 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | otc-2581330-10558 | 2581330 | route | 0.3 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2773211-27561 | 2773211 | measure | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-2949928-3528 | 2949928 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 6.1 | last meaningful line 4.5 h ago (2302/2302 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | otc-444665-25714 | 444665 | place | 1.5 | last meaningful line 0.0 h ago (1440/1440 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-908588-28888 | 908588 | grt | 1.2 | last meaningful line 0.3 h ago (67/68 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 5.6 | last meaningful line 0.1 h ago (507/507 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 5.0 | last meaningful line 0.1 h ago (504/504 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | so_2304872_ff_10809 | so_2304872_ff_10809 | sta | 0.5 | last meaningful line 0.0 h ago (66303/66303 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_2304872_tt_10809 | so_2304872_tt_10809 | sta | 0.5 | last meaningful line 0.0 h ago (66351/66351 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.2 | last meaningful line 2.3 h ago (258/263 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 5_1_grt | 8.5 | last meaningful line 1.0 h ago (386/1392 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.0 | last meaningful line 1.5 h ago (333/1341 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 8.4 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 4.1 | last meaningful line 2.8 h ago (1338/2353 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-3841011-4105 | 3841011 | merged_2 | 1.4 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-924573-12511 | 924573 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-bk_sel__t2-2150081 | s2eco-bk_sel__t2 | route | 1.7 | last meaningful line 0.1 h ago (536/536 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1084934 | s2eco-dp_kv3_hub_Ei | route | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-3224427 | s2eco-dp_kv3_pc | route | 1.5 | last meaningful line 0.1 h ago (545/545 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 4.7 | last meaningful line 0.2 h ago (518/518 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | so_1328319_ff_77002 | so_1328319_ff_77002 | sta | 0.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1328319_tt_77002 | so_1328319_tt_77002 | sta | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_196308_pg_17674 | so_196308_pg_17674 | pg_check | 0.6 | last meaningful line 0.1 h ago (477/477 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_573234_pg_27322 | so_573234_pg_27322 | abstract_exact | 0.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | abstract_exact | 12.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-166736-19955 | 166736 | probe_ap | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 4_1_cts | 8.5 | last meaningful line 3.2 h ago (6758/6758 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 8.8 | last meaningful line 0.0 h ago (7786/7786 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (312/312 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-2451622 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.75 last 0.75 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.8 | last meaningful line 1.5 h ago (341/1351 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.4 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3625073 | kv3_hgi_v6 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (499/499 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v8-509696 | kv3_hgi_v8 | 2_1_floorplan | 0.1 | repair_Viol best 1097 last 1097 rows 143 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 10.0 | drt_violations best 170812 last 170812 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | abstract_exact | 13.8 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-425445 | ot_s81sl_leaf__t16 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1159/1159 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-428745 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3353166 | svc_lo_dsdv_svc_rs__t5 | 1_synth | 0.5 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1389483-9386 | 1389483 | abstract_exact | 1.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3484524-16009 | 3484524 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3574396-25258 | 3574396 | do | 1.7 | last meaningful line 0.0 h ago (2459/2459 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3663466-17852 | 3663466 | drv | 0.4 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3707021-30120 | 3707021 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-904974-17352 | 904974 | render | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-922421-17560 | 922421 | render | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 2.8 | last meaningful line 0.2 h ago (457/457 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3958134 | s2eco-dp_kv3_pc_v1 | route | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3426540 | s2eco-dp_kv3_pc_v1 | route | 3.8 | last meaningful line 0.4 h ago (461/461 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 1.6 | last meaningful line 0.4 h ago (445/445 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-2808246 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 7.2 | last meaningful line 0.5 h ago (386/387 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (379/380 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 8.3 | overflow best 0.3003 last 0.3132 rows 292 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 8.8 | overflow best 0.298 last 0.4773 rows 309 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 6.5 | repair_Remaining best 720393 last 720393 rows 70 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-3555788-4561 | 3555788 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2405180 | s2eco-dp_kv3_pc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3889463 | s2eco-dp_kv3_pc_v1 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 3.4 | last meaningful line 0.4 h ago (452/452 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 7.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t50-978660 | s2eco-ot_s81sl_leaf__t50 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_hgi_v8-1923636 | kv3_hgi_v8 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | goofy_rosalind | goofy_rosalind | route | 0.3 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2505432-25325 | 2505432 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2372256 | s2eco-dp_kv3_pc | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1161677 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-925684 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-814360 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-412004 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-75475 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 2.9 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-781747 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 1.2 h ago (134/134 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-4013169 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-303676 | kv3_hgi_v8 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-970482 | sle_su_c | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8329 last 0.8371 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 3.7 | last meaningful line 0.5 h ago (370/371 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-117026-32048 | 117026 | route | 0.9 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1179715-4239 | 1179715 | 3_5_place_dp | 0.5 | last meaningful line 0.3 h ago (71/71 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1184285-475 | 1184285 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 2.3 | last meaningful line 2.3 h ago (51/51 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-1704007-19373 | 1704007 | deck_pin | 0.3 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-218694-22223 | 218694 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (6002/6002 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-2432198-15286 | 2432198 | 3_5_place_dp | 2.1 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3262923-11252 | 3262923 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3648244-1186 | 3648244 | 3_5_place_dp | 1.1 | last meaningful line 1.0 h ago (53/53 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3907134-12979 | 3907134 | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | so_1097123_short_cbc0ab95d0 | so_1097123_short_cbc0ab95d0 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1647817_ff_66153 | so_1647817_ff_66153 | sta | 0.3 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1647817_tt_66153 | so_1647817_tt_66153 | sta | 0.3 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2725670_pg_26017 | so_2725670_pg_26017 | pg_check | 0.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3919418_short_2b3bf614f0 | so_3919418_short_2b3bf614f0 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-932882 | col_h9_r0_p1__t1 | 5_2_route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1178626-24451 | 1178626 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1229005-20810 | 1229005 | merged.clip | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1253854-31167 | 1253854 | merged.clip | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1310804-10804 | 1310804 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1374872-17100 | 1374872 | core_ot_v41_bf16_half | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 12.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 33.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 33.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3649959-5105 | 3649959 | abstract_exact | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 8.3 | drt_violations best 5978 last 5978 rows 3 | before-window best 100409, window best 5978 | PROGRESS: drt_violations improved 94.0 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 7.9 | last meaningful line 6.0 h ago (83/83 lines) | PROGRESS: computing (0.99 cores), quiet 6 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.9 | last meaningful line 6.3 h ago (86/86 lines) | PROGRESS: computing (0.98 cores), quiet 6.26 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 38.3 | last meaningful line 3.3 h ago (2994/2994 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 9.0 | last meaningful line 0.0 h ago (794/794 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | abstract_exact | 10.4 | last meaningful line 0.2 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 6.3 | last meaningful line 2.5 h ago (6097/6097 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 7.1 | last meaningful line 3.3 h ago (6113/6113 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.4 | last meaningful line 7.8 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 9.1 | repair_Violations best 404677 last 404677 rows 69 | before-window best 825931, window best 404677 | PROGRESS: repair_Violations improved 51.0 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 9.0 | repair_Violations best 511986 last 511986 rows 70 | before-window best 737426, window best 511986 | PROGRESS: repair_Violations improved 30.6 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 8.0 | last meaningful line 0.2 h ago (493/493 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 7.6 | last meaningful line 0.2 h ago (511/511 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 8.6 | last meaningful line 0.2 h ago (490/490 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.6 | last meaningful line 6.8 h ago (290/311 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
