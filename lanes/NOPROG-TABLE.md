# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'NO-DATA': 25, 'YOUNG': 118, 'KEEP': 12, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 33.1 | last meaningful line 22.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1086754 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.1 | grt rounds 1 overflow 5:18811 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:89002 -> 10:36952 | GRT-LABEL: DESIGN-FAIL: overflow 36952 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 23.3 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | ap-ageom-kw-kv3-pv-v3-dump-1966817 | kv3-pv-v3-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.5 | overflow best 0.6033 last 0.6033 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 3.8 | last meaningful line 0.2 h ago (51/51 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-3891409 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.4 | overflow best 0.6927 last 0.7692 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3617182 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.9 | overflow best 0.6469 last 0.6469 rows 24 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-4069916 | kv3_pv_v4n | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3627677 | kv3_pv_v4ne | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 3.3 | last meaningful line 0.2 h ago (376/377 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-1434425 | slw_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 2.9 | last meaningful line 1.0 h ago (83/83 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.9 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3803402 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2133530 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.6 | overflow best 0.3013 last 0.3013 rows 94 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | ot-rb-1782243-1-seed.drc | ot-rb-1782243-1-seed.drc | seed.drc | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1473493-24313 | 1473493 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2724024-16890 | 2724024 | do | 3.2 | last meaningful line 0.0 h ago (6159/6159 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | otc-3288720-11574 | 3288720 | do | 3.0 | last meaningful line 0.1 h ago (6038/6038 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-3314573-27571 | 3314573 | run | 1.2 | last meaningful line 1.0 h ago (11/11 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 1.1 | last meaningful line 0.0 h ago (1854/1854 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-3386528-31357 | 3386528 | do | 1.1 | repair_Remaining best 240762 last 240762 rows 126 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-36205-5847 | 36205 | shorts | 2.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-3881598-24002 | 3881598 | shorts | 0.9 |  | NO-DATA: empty log |  |
| epyc10 | otc-3947691-2322 | 3947691 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4105455-24126 | 4105455 | do | 0.8 | last meaningful line 0.1 h ago (1077/1077 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-1858624 | s2eco-dp_kv3_pc_v1 | route | 1.1 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 0.6 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 4.0 | last meaningful line 0.2 h ago (152/153 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | so_3240392_ff_61433 | so_3240392_ff_61433 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | so_3240392_tt_61433 | so_3240392_tt_61433 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 5_1_grt | 8.1 | last meaningful line 1.3 h ago (336/1347 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 5_1_grt | 8.1 | last meaningful line 2.3 h ago (336/1351 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 3_4_place_resized | 3.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-1784850 | dsdv_slice_c3x_C__t1 | 5_1_grt | 5.9 | last meaningful line 4.5 h ago (372/1382 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-2851626 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 2.8 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-2969002 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 6.3 | last meaningful line 0.1 h ago (7442/7442 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.6 | last meaningful line 0.0 h ago (1008/1008 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-3424283 | ot_s81sl_leaf__t29 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1484/1484 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3148505 | ot_s81sl_leaf__t7 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1907800 | ot_s81sl_leaf__t72 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (347/1354 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1898300 | ot_s81sl_leaf__t8 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 3.4 | last meaningful line 1.7 h ago (359/1370 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-315958 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.6 | last meaningful line 5.5 h ago (95/95 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | otc-243245-5590 | 243245 | shorts | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-3243827-18986 | 3243827 | drv | 0.3 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3635435-26800 | 3635435 | check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3647801-7857 | 3647801 | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3668463-2024 | 3668463 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3669239-22591 | 3669239 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ppr-dsdv-spread1217_c3x-3646804 | ppr-dsdv-spread1217_c3x | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ppr-dsdv-spread1217_lepe_mu-3631496 | ppr-dsdv-spread1217_lepe_mu | tcl | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-2711612 | s2eco-dp_kv3_hroot | route | 0.6 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 3.5 | last meaningful line 0.2 h ago (641/641 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-2016245 | s2eco-dp_kv3_pc | route | 1.9 | last meaningful line 0.1 h ago (518/518 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-3345770 | s2eco-dp_kv3_sys_c | route | 2.3 | last meaningful line 0.2 h ago (1427/1427 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 7.2 | drt_violations best 128735 last 128735 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-1183463-27476 | 1183463 | route | 0.5 | last meaningful line 0.0 h ago (400/400 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1345276-28885 | 1345276 | sta | 0.2 | last meaningful line 0.2 h ago (11242/11244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1365116-18174 | 1365116 | sta | 0.2 | last meaningful line 0.1 h ago (559/559 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1367077-26897 | 1367077 | sta | 0.2 | last meaningful line 0.1 h ago (553/553 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-284934-26813 | 284934 | resume | 2.0 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-316390-24947 | 316390 | route | 1.9 | last meaningful line 0.1 h ago (555/555 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-647530-3734 | 647530 | join | 1.4 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-984638-29372 | 984638 | route | 0.8 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 3.5 | overflow best 0.6564 last 0.7992 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 3_4_place_resized | 3.8 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1478818 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2404207 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2874226 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 6.4 | last meaningful line 0.1 h ago (7604/7604 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 5.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-715436 | kv3_pv_v1n | 3_3_place_gp | 3.7 | overflow best 0.0994 last 0.0994 rows 40 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 3.4 | last meaningful line 2.8 h ago (99/99 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.1 | repair_Violations best 669301 last 669301 rows 24 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 4.0 | repair_Violations best 685688 last 685688 rows 33 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 19.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 19.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4162961 | s2eco-dp_kv3_pc | route | 4.0 | last meaningful line 0.1 h ago (478/478 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 3.4 | last meaningful line 0.2 h ago (430/430 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-225004 | s2eco-dp_kv3_pc_v1 | route | 3.8 | last meaningful line 0.2 h ago (473/473 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 3.3 | last meaningful line 0.2 h ago (432/432 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 3.9 | last meaningful line 0.2 h ago (432/432 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 3.9 | last meaningful line 0.4 h ago (434/434 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 3.9 | last meaningful line 0.2 h ago (432/432 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 3.6 | last meaningful line 0.4 h ago (434/434 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 4.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.6 | last meaningful line 3.3 h ago (299/307 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (1376/1377 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1882440 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 4.0 | overflow best 0.3036 last 0.3159 rows 135 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | synth_odb_v | 3.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.3 | overflow best 0.8046 last 0.8046 rows 23 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.8 | overflow best 0.6309 last 0.6309 rows 29 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 3.0 | overflow best 0.8167 last 0.8167 rows 21 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-1874704-8009 | 1874704 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1885132-18720 | 1885132 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-2499781-2814 | 2499781 | do | 2.0 | last meaningful line 0.2 h ago (1559/1559 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-281975-2397 | 281975 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (6060/6060 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-2828386-24022 | 2828386 | route36 | 3.7 | last meaningful line 0.1 h ago (1490/1490 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-3328202-18473 | 3328202 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3414796-31185 | 3414796 | route3d | 3.5 | last meaningful line 0.4 h ago (1448/1448 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-3933090-19916 | 3933090 | do | 3.3 | last meaningful line 0.0 h ago (6081/6081 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2522496 | s2eco-dp_kv3_pc | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 3.0 | last meaningful line 0.2 h ago (420/420 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 2.6 | last meaningful line 0.5 h ago (318/318 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 3.6 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t12-302204 | s2eco-dp_ot_s81sl_leaf__t12 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t50-1307649 | s2eco-ot_s81sl_leaf__t50 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3102508_short_3c69bd6864 | so_3102508_short_3c69bd6864 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2225480-9765 | 2225480 | drv | 0.6 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-2892319 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-3490713 | s2eco-dp_ot_s81sl_leaf__t6 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3017507_short_2aca52547f | so_3017507_short_2aca52547f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.6 | last meaningful line 1.8 h ago (290/301 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3436479 | dsdv_slice_iq_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2225089 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.6 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-277530 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-3138374 | slw_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2727771-5642 | 2727771 | trial | 0.4 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2941769-31665 | 2941769 | trial | 0.2 | last meaningful line 0.0 h ago (935/935 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-3285082-22236 | 3285082 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3287344-7743 | 3287344 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3530879-31498 | 3530879 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3880811-21344 | 3880811 | grt | 1.6 | last meaningful line 0.2 h ago (80/81 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3101156 | col_h9_r0_p1__t1 | 5_1_grt | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 7.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 28.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 28.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-260297 | col_h9_r0_p2__t1 | 5_1_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 5_2_route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 33.3 | last meaningful line 4.8 h ago (2934/2934 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 10.7 | last meaningful line 10.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.54 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 9.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 8.8 | drt_violations best 54 last 54 rows 28 | before-window best 99564, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.7 | last meaningful line 7.0 h ago (98/98 lines) | PROGRESS: computing (1.03 cores), quiet 7.03 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
