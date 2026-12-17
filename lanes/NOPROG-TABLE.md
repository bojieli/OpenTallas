# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 4, 'YOUNG': 107, 'NO-DATA': 32, 'KEEP': 19, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 31.6 | last meaningful line 22.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1086754 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.6 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495020 | ot_s81sl_leaf__t8 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:47013 -> 10:19850 | GRT-LABEL: DESIGN-FAIL: overflow 19850 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495365 | ot_s81sl_leaf__t8 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:37171 -> 10:14801 | GRT-LABEL: DESIGN-FAIL: overflow 14801 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 21.8 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.6679 last 0.6679 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 1.0 h ago (135/135 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 2.3 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3617182 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_pv_v2ne-44553 | kv3_pv_v2ne | 3_1_place_gp_skip_io | 1.1 | overflow best 0.1091 last 0.1091 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3-117988 | kv3_pv_v3 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2374 last 0.2374 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3629545 | kv3_pv_v4n | 3_3_place_gp | 1.4 | overflow best 0.1961 last 0.1961 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3627677 | kv3_pv_v4ne | 3_3_place_gp | 1.4 | overflow best 0.4248 last 0.4248 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1470836 | ot_s81sl_leaf__t29 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (340/1347 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.4 | overflow best 0.2 last 0.2 rows 157 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2634045 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9976 last 0.9976 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2133530 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (485/485 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1860085-31370 | 1860085 | drv | 0.3 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2102065-8118 | 2102065 | merged_31 | 2.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2443786-29601 | 2443786 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2724024-16890 | 2724024 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5767/5767 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3288720-11574 | 3288720 | do | 1.5 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-36205-5847 | 36205 | macros_only_22 | 1.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-3335269 | s2eco-dp_kv3_pc_v1 | route | 1.2 | last meaningful line 0.1 h ago (316/316 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 2.5 | last meaningful line 0.1 h ago (132/133 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | so_1273196_pg_4786 | so_1273196_pg_4786 | pg_check | 1.5 | last meaningful line 0.8 h ago (36/36 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | so_1620872_pg_58515 | so_1620872_pg_58515 | pg_check | 1.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | so_698770_ff_7115 | so_698770_ff_7115 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_698770_tt_7115 | so_698770_tt_7115 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1947491 | dsdv_slice_c1x_C__t1 | 5_1_grt | 7.2 | last meaningful line 1.8 h ago (330/1339 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1973988 | dsdv_slice_c1x_C__t1 | 5_1_grt | 7.2 | last meaningful line 1.3 h ago (359/1369 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.6 | last meaningful line 2.5 h ago (289/296 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 5_1_grt | 6.6 | last meaningful line 0.8 h ago (336/1345 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.7 h ago (150/150 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 1_2_yosys | 2.2 | last meaningful line 0.1 h ago (409/409 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-1784850 | dsdv_slice_c3x_C__t1 | 5_1_grt | 4.4 | last meaningful line 3.0 h ago (372/1380 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-2851626 | dsdv_slice_c3x_C__t1 | selrange | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-839759 | dsdv_slice_c3x_C__t1 | 3_4_place_resized | 2.5 | repair_Remaining best 23239 last 23239 rows 374 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-2969002 | dsdv_slice_lepe_mu_C__t1 | selrange | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-502515 | dsdv_slice_lepe_mu_C__t1 | 3_4_place_resized | 2.7 | last meaningful line 0.1 h ago (430/430 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (6979/6979 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (8139/8139 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.0 h ago (863/863 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2781476 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.4 | last meaningful line 0.7 h ago (282/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2624085 | ot_s81sl_leaf__t72 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (359/361 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-315958 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.1 | last meaningful line 4.0 h ago (95/95 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-1174028-10055 | 1174028 | shorts | 2.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-243245-5590 | 243245 | merged.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-2900876-5404 | 2900876 | run | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-565887 | s2eco-dp_kv3_hroot | route | 2.6 | last meaningful line 0.0 h ago (1360/1360 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 2.0 | last meaningful line 0.4 h ago (629/629 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-2016245 | s2eco-dp_kv3_pc | route | 0.4 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-3345770 | s2eco-dp_kv3_sys_c | route | 0.8 | last meaningful line 0.0 h ago (1287/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-eng__t1-1715352 | s2eco-eng__t1 | route | 2.0 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | so_1516984_pg_27117 | so_1516984_pg_27117 | pg_check | 0.9 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_recut_m817_tiles_plan | tiles_recut_m817_tiles_plan | plan | 1.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 5.7 | drt_violations best 128735 last 128735 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-284934-26813 | 284934 | resume | 0.5 | last meaningful line 0.2 h ago (353/353 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-316390-24947 | 316390 | route | 0.4 | last meaningful line 0.0 h ago (530/530 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-364840-27090 | 364840 | check | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-562127-7602 | 562127 | connect | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | recursing_chaplygin | recursing_chaplygin | connect | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_460865_ff_76733 | so_460865_ff_76733 | sta | 0.2 | last meaningful line 0.0 h ago (60797/60797 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.8 h ago (129/129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1760061 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 7.5 | last meaningful line 0.2 h ago (7478/7478 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (1444/1557 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-715436 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.2 | overflow best 0.5283 last 0.5283 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 7.3 | drt_violations best 12616 last 12616 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 1.9 | last meaningful line 1.3 h ago (99/99 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.2 | last meaningful line 5.5 h ago (98/98 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 2.6 | repair_Violations best 1.09636e+06 last 1.09636e+06 rows 12 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 2.5 | repair_Violations best 786914 last 786914 rows 23 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 18.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 18.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2649033-24234 | 2649033 | do | 1.2 | last meaningful line 0.1 h ago (1478/1478 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4162961 | s2eco-dp_kv3_pc | route | 2.5 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 1.9 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-225004 | s2eco-dp_kv3_pc_v1 | route | 2.3 | last meaningful line 0.2 h ago (422/422 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 1.8 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 2.4 | last meaningful line 0.2 h ago (424/424 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 2.4 | last meaningful line 0.2 h ago (426/426 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 2.4 | last meaningful line 0.1 h ago (424/424 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 2.1 | last meaningful line 0.2 h ago (424/424 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.1 | last meaningful line 1.8 h ago (299/305 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1882440 | dsdv_slice_lepe_nh_mus_C__t1 | port_bind | 2.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 1.8 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | selrange | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.0 h ago (642/642 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.7193 last 0.7193 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (562/562 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1425371 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | eco2-trial-330315 | eco2-trial | eco2 | 1.5 | last meaningful line 0.1 h ago (438/438 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1109891-22507 | 1109891 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1307842-8848 | 1307842 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1365255-8669 | 1365255 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1665261-9030 | 1665261 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-2499781-2814 | 2499781 | do | 0.5 | last meaningful line 0.0 h ago (526/526 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2538377-27493 | 2538377 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-281975-2397 | 281975 | do | 1.5 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2828386-24022 | 2828386 | route36 | 2.2 | last meaningful line 0.1 h ago (1478/1478 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3185264-12096 | 3185264 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3328202-18473 | 3328202 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3414796-31185 | 3414796 | route3d | 2.0 | last meaningful line 0.2 h ago (1440/1440 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-3933090-19916 | 3933090 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5591/5591 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 1.5 | last meaningful line 0.2 h ago (289/289 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 1.1 | last meaningful line 0.2 h ago (177/177 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 2.1 | last meaningful line 0.4 h ago (420/420 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t12-302204 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3102508_ff_70253 | so_3102508_ff_70253 | sta | 2.1 | last meaningful line -0.0 h ago (118075/118075 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | so_3102508_tt_70253 | so_3102508_tt_70253 | sta | 2.1 | last meaningful line -0.0 h ago (97650/97650 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | so_3439956_pg_32079 | so_3439956_pg_32079 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4168946_pg_49699 | so_4168946_pg_49699 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-683340 | ot_s81sl_leaf__t6 | abstract_exact | 5.0 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | otc-2038754-9356 | 2038754 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-529859 | s2eco-dp_kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1782033 | s2eco-dp_kv3_pc_v3 | route | 2.4 | last meaningful line 0.1 h ago (533/533 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3073482 | s2eco-dp_ot_s81sl_leaf__t56 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-2498154 | s2eco-dp_ot_s81sl_leaf__t69 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.1 | last meaningful line 0.3 h ago (290/293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1803672-11733 | 1803672 | drt | 1.7 | last meaningful line 0.0 h ago (688/688 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-3880811-21344 | 3880811 | grt | 0.1 | last meaningful line 0.1 h ago (52/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-4148197-30007 | 4148197 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3101156 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-840631 | col_h9_r0_p1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-840508 | col_h9_r0_p1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-869645 | col_h9_r0_p1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-840046 | col_h9_r0_p1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1068591-24426 | 1068591 | shorts | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1075485-24733 | 1075485 | shorts | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1083457-6182 | 1083457 | shorts | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 27.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 26.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-260297 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 30.4 | last meaningful line 5.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_1_grt | 1.8 | grt_overflow best 0 last 43 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 31.8 | last meaningful line 3.3 h ago (2934/2934 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 9.2 | last meaningful line 9.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 9.04 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
