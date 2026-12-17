# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 3, 'YOUNG': 116, 'NO-DATA': 19, 'KEEP': 17, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 34.6 | last meaningful line 22.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 12.2 | last meaningful line 12.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:89002 -> 10:36952 | GRT-LABEL: DESIGN-FAIL: overflow 36952 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:40000 -> 10:12188 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 24.8 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 4_1_cts | 5.7 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.3 | last meaningful line 1.5 h ago (51/51 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-3891409 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 1.0 h ago (135/135 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 4.9 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3859742 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-1967745 | kv3_pv_v2ne | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6383/6383 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-2210518 | kv3_pv_v3 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (10306/10306 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-4069916 | kv3_pv_v4n | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (361/1372 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3426977 | kv3_pv_v4ne | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (91/91 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 4.8 | last meaningful line 0.2 h ago (388/389 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-1434425 | slw_su_c | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 4.4 | last meaningful line 2.5 h ago (83/83 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.4 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (142/142 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2133530 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 5.1 | overflow best 0.3001 last 0.3341 rows 201 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-240469-4136 | 240469 | run | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-269329-26093 | 269329 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 2.6 | last meaningful line 1.0 h ago (2302/2302 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-4105455-24126 | 4105455 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-819022-24476 | 819022 | render | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 2.1 | last meaningful line 0.2 h ago (449/449 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 1.5 | last meaningful line 0.2 h ago (445/445 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 5.5 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.3 | last meaningful line 2.5 h ago (336/1351 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.3 | last meaningful line 3.5 h ago (336/1355 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (3623/3623 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (6061/6061 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 7.5 | last meaningful line 0.1 h ago (7561/7561 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-4170203 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.892 last 0.892 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 5_2_route | 6.9 | last meaningful line 0.3 h ago (296/297 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.9 | last meaningful line 0.0 h ago (1129/1129 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3148505 | ot_s81sl_leaf__t7 | 5_1_grt | 1.6 | last meaningful line 1.0 h ago (342/1361 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1907800 | ot_s81sl_leaf__t72 | 5_1_grt | 2.5 | last meaningful line 1.5 h ago (347/1362 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-4090463 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 4.7 | last meaningful line 3.0 h ago (359/1374 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (8283/8283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3696652-27859 | 3696652 | run | 1.2 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-2711612 | s2eco-dp_kv3_hroot | route | 1.9 | last meaningful line 0.1 h ago (544/544 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 4.7 | last meaningful line 0.1 h ago (700/700 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-2016245 | s2eco-dp_kv3_pc | route | 3.1 | last meaningful line 0.1 h ago (582/582 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 1.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-3345770 | s2eco-dp_kv3_sys_c | route | 3.5 | last meaningful line 0.2 h ago (1483/1483 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | so_454411_ff_90290 | so_454411_ff_90290 | sta | 0.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_454411_tt_90290 | so_454411_tt_90290 | sta | 0.3 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 8.7 | drt_violations best 128735 last 128735 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-1183463-27476 | 1183463 | route | 2.0 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-1901079-28065 | 1901079 | restart | 0.8 | last meaningful line 0.1 h ago (1348/1348 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1984457-25267 | 1984457 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-2092064-28554 | 2092064 | route | 0.5 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2117211-28314 | 2117211 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2230956-10820 | 2230956 | q | 0.3 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2375207-23393 | 2375207 | trial | 0.0 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-284934-26813 | 284934 | resume | 3.5 | last meaningful line 0.1 h ago (427/427 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-316390-24947 | 316390 | route | 3.4 | last meaningful line 0.1 h ago (620/620 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-647530-3734 | 647530 | join | 2.9 | last meaningful line 0.0 h ago (899/899 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | prd-s2eco-eng__t1-1890088 | s2eco-eng__t1 | route | 0.7 | last meaningful line 0.1 h ago (423/423 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3426458 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (6103/6103 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 10.5 | last meaningful line 1.3 h ago (332/1338 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3872228 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 7.9 | last meaningful line 0.2 h ago (7734/7734 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 6.5 | last meaningful line 0.5 h ago (410/411 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.9 | last meaningful line 4.3 h ago (99/99 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.6 | repair_Violations best 522043 last 522043 rows 37 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 5.5 | repair_Violations best 611325 last 611325 rows 44 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 21.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 21.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3341736-12182 | 3341736 | do | 0.6 | last meaningful line 0.1 h ago (1652/1652 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-4010904-10713 | 4010904 | drv | 0.2 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 4.9 | last meaningful line 0.2 h ago (472/472 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3426540 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 4.8 | last meaningful line 0.2 h ago (486/486 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 5.4 | last meaningful line 0.2 h ago (480/480 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 5.4 | last meaningful line 0.4 h ago (476/476 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 5.4 | last meaningful line 0.2 h ago (480/480 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 5.1 | last meaningful line 0.2 h ago (487/487 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 5.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 5_1_grt | 5.7 | last meaningful line 1.5 h ago (1376/2384 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1882440 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 5.5 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 4.8 | overflow best 0.2976 last 0.4538 rows 210 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.7 | last meaningful line 1.3 h ago (342/1351 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.4 | last meaningful line 0.8 h ago (341/1347 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.8 | overflow best 0.3138 last 0.5153 rows 88 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.3 | overflow best 0.298 last 0.3155 rows 115 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.0 | last meaningful line 0.0 h ago (440/440 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 4.5 | overflow best 0.2972 last 0.3138 rows 80 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-281975-2397 | 281975 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (6143/6143 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | otc-3893644-6566 | 3893644 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914483-3432 | 3914483 | drv | 0.3 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3933090-19916 | 3933090 | do | 4.8 | last meaningful line 0.1 h ago (6205/6205 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2522496 | s2eco-dp_kv3_pc | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 4.5 | last meaningful line 0.2 h ago (428/428 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 4.1 | last meaningful line 0.4 h ago (451/451 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 5.1 | last meaningful line 0.2 h ago (434/434 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t50-1307649 | s2eco-ot_s81sl_leaf__t50 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | so_4042748_ff_27141 | so_4042748_ff_27141 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_4042748_tt_27141 | so_4042748_tt_27141 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2225480-9765 | 2225480 | drv | 2.1 | last meaningful line 2.0 h ago (37/37 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-425583 | s2eco-dp_kv3_pc | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-3490713 | s2eco-dp_ot_s81sl_leaf__t6 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.1 | last meaningful line 3.3 h ago (290/308 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-925684 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3436479 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-545924 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.0 | overflow best 0.2756 last 0.2756 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_su_c-487428 | sle_su_c | 3_3_place_gp | 1.0 | overflow best 0.2303 last 0.2336 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (8390/8390 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2637393 | slw_su_c | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1494199-29064 | 1494199 | do | 0.6 | last meaningful line 0.0 h ago (587/587 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1989333-26968 | 1989333 | 3_3_place_gp | 0.4 | overflow best 0.6351 last 0.6351 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | otc-226735-29180 | 226735 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-2369924-12026 | 2369924 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2647099-26915 | 2647099 | 3_4_place_resized | 0.1 | repair_Remaining best 23611 last 23611 rows 334 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | otc-3285082-22236 | 3285082 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3287344-7743 | 3287344 | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3782761-30555 | 3782761 | do | 1.4 | last meaningful line 0.3 h ago (1149/1149 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3880811-21344 | 3880811 | grt | 3.1 | last meaningful line 0.2 h ago (98/99 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3101156 | col_h9_r0_p1__t1 | 5_1_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3692931 | col_h9_r0_p1__t1 | 5_2_route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-237816-5703 | 237816 | parent | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-239441-12034 | 239441 | parent | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4093192-3167 | 4093192 | merged.clip | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-531588-26985 | 531588 | def | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3806356 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 30.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 29.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 5_2_route | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 34.8 | last meaningful line 0.1 h ago (2984/2984 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 10.3 | drt_violations best 54 last 54 rows 53 | before-window best 99564, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 9.2 | last meaningful line 8.5 h ago (98/98 lines) | PROGRESS: computing (0.99 cores), quiet 8.53 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
