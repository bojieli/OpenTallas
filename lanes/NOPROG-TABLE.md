# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 3, 'YOUNG': 101, 'NO-DATA': 19, 'KEEP': 11, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 37.1 | last meaningful line 23.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 14.7 | last meaningful line 14.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 11.1 | grt rounds 3 overflow 5:89002 -> 10:36952 -> 15:29035 | GRT-LABEL: DESIGN-FAIL: overflow 36952 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:40000 -> 10:12188 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 27.3 | grt rounds 4 overflow 5:62363 -> 10:54938 -> 15:46278 -> 20:45697 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | acl-2371390 | acl | s2close.queue | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 4_1_cts | 8.2 | last meaningful line 0.2 h ago (6921/6921 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 7.5 | last meaningful line 0.0 h ago (7341/7341 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 7.8 | last meaningful line 4.0 h ago (51/51 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-3891409 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 4.9 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.4 | last meaningful line 0.1 h ago (8549/8549 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3859742 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.1 | overflow best 0.6367 last 0.6367 rows 24 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3-2210518 | kv3_pv_v3 | 5_1_grt | 3.9 | last meaningful line 1.3 h ago (366/1385 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 7.3 | drt_violations best 100409 last 100409 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_2_route | 2.9 | last meaningful line 0.3 h ago (355/356 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3022703 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.4 | last meaningful line 0.8 h ago (286/286 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 6.9 | last meaningful line 5.0 h ago (83/83 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.9 | last meaningful line 5.3 h ago (86/86 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 3_2_place_iop | 2.3 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 3.4 | last meaningful line 1.0 h ago (146/146 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9829 last 0.9829 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 5.1 | last meaningful line 3.5 h ago (2302/2302 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-444665-25714 | 444665 | place | 0.5 | repair_Remaining best 190487 last 190487 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | otc-908588-28888 | 908588 | grt | 0.2 | last meaningful line 0.2 h ago (55/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 7.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 4.6 | last meaningful line 0.2 h ago (461/461 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 4.0 | last meaningful line 0.4 h ago (457/457 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 7.4 | last meaningful line 1.5 h ago (258/261 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 5_1_grt | 7.7 | last meaningful line 0.3 h ago (386/1390 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 10.3 | last meaningful line 0.8 h ago (333/1339 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 6_report | 9.6 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 7.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 3.3 | last meaningful line 2.0 h ago (1338/2349 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-3841011-4105 | 3841011 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | prd-s2eco-bk_sel__t2-2150081 | s2eco-bk_sel__t2 | route | 0.9 | last meaningful line 0.1 h ago (526/526 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-3224427 | s2eco-dp_kv3_pc | route | 0.7 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 4.0 | last meaningful line 0.1 h ago (510/510 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | so_196308_ff_17674 | so_196308_ff_17674 | sta | 0.3 | last meaningful line 0.0 h ago (38896/38896 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_196308_tt_17674 | so_196308_tt_17674 | sta | 0.3 | last meaningful line 0.0 h ago (39003/39003 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_2125330_short_f840e71d2d | so_2125330_short_f840e71d2d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_394716_ff_20868 | so_394716_ff_20868 | sta | 0.1 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_394716_tt_20868 | so_394716_tt_20868 | sta | 0.1 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | generate_abstract | 11.2 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3146541-7670 | 3146541 | before | 1.2 | last meaningful line 1.0 h ago (216/216 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-3427283-24037 | 3427283 | route | 0.7 | last meaningful line 0.1 h ago (460/460 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3551203-29261 | 3551203 | route | 0.5 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3840634-6589 | 3840634 | check | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3734147_short_08671ec210 | so_3734147_short_08671ec210 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 4_1_cts | 7.5 | last meaningful line 2.2 h ago (6758/6758 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 7.8 | last meaningful line 0.0 h ago (7612/7612 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 5.3 | last meaningful line 1.5 h ago (6097/6097 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 6.1 | last meaningful line 2.3 h ago (6113/6113 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 13.0 | last meaningful line 3.8 h ago (332/1342 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (341/1346 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 9.0 | drt_violations best 170812 last 170812 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | stage1 | 12.8 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1089252-27528 | 1089252 | check | 0.1 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 23.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 23.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3484524-16009 | 3484524 | do | 0.8 | last meaningful line 0.1 h ago (655/655 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3574396-25258 | 3574396 | 3_3_place_gp | 0.7 | last meaningful line 0.2 h ago (217/217 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3707021-30120 | 3707021 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ppr-dsdv-kvCapcapRows1217_kv-1084624 | ppr-dsdv-kvCapcapRows1217_kv | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 1.8 | last meaningful line 0.2 h ago (447/447 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3426540 | s2eco-dp_kv3_pc_v1 | route | 2.8 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2946455 | s2eco-dp_kv3_pc_v1 | route | 0.6 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 6.2 | last meaningful line 0.3 h ago (380/381 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.9 | last meaningful line 0.1 h ago (374/374 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.3 | overflow best 0.3003 last 0.3927 rows 239 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 7.8 | overflow best 0.298 last 0.5897 rows 255 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.5 | overflow best 0.2971 last 0.4544 rows 140 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 7.0 | overflow best 0.1985 last 0.1985 rows 234 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2522496 | s2eco-dp_kv3_pc | - | 5.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3889463 | s2eco-dp_kv3_pc_v1 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 2.4 | last meaningful line 0.5 h ago (319/319 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 6.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t50-978660 | s2eco-ot_s81sl_leaf__t50 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2711628 | s2eco-dp_kv3_pc | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-2223994 | s2eco-dp_kv3_pc_v3 | route | 1.9 | last meaningful line 0.1 h ago (557/557 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2161919 | s2eco-dp_ot_s81sl_leaf__t6 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.6 | last meaningful line 5.8 h ago (290/311 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-925684 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 3.3 | last meaningful line 0.1 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1043721 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 1.5 | repair_Remaining best 94301 last 94301 rows 397 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3851291 | dsdv_slice_iq_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-814360 | dsdv_slice_iq_C__t1 | selrange | 0.7 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-1647041 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-75475 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.8 h ago (153/153 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-781747 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-4013169 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8477 last 0.8691 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-303676 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (535/535 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3470735 | kv3_hgi_v8 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-539408 | sle_su_c | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-1674926 | slw_su_c | 3_3_place_gp | 1.3 | overflow best 0.0981 last 0.0981 rows 49 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_2_route | 2.7 | last meaningful line 0.2 h ago (364/365 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2659051 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.2343 last 0.241 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | otc-1184285-475 | 1184285 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1248796-28089 | 1248796 | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1608633-24868 | 1608633 | 3_5_place_dp | 1.3 | last meaningful line 1.3 h ago (51/51 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-218694-22223 | 218694 | do | 1.9 | last meaningful line 0.0 h ago (5758/5758 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-2432198-15286 | 2432198 | 3_3_place_gp | 1.1 | overflow best 0.1984 last 0.1984 rows 76 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | otc-3262923-11252 | 3262923 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3568670-1184 | 3568670 | 3_3_place_gp | 0.2 | overflow best 0.2343 last 0.241 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | otc-3648244-1186 | 3648244 | 3_5_place_dp | 0.1 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-366378-5373 | 366378 | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3907134-12979 | 3907134 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3923650-23542 | 3923650 | bank | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | serene_goldstine | serene_goldstine | probe | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1097123_ff_59141 | so_1097123_ff_59141 | resume_fp | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_1097123_tt_59141 | so_1097123_tt_59141 | resume_fp | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2725670_ff_26017 | so_2725670_ff_26017 | sta | 0.4 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_2725670_tt_26017 | so_2725670_tt_26017 | sta | 0.4 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_3919418_ff_42310 | so_3919418_ff_42310 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3919418_tt_42310 | so_3919418_tt_42310 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3692931 | col_h9_r0_p1__t1 | 6_report | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 32.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 32.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 5_2_route | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 37.3 | last meaningful line 2.3 h ago (2994/2994 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 8.0 | last meaningful line 0.0 h ago (549/549 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 10.4 | last meaningful line 0.2 h ago (7900/7900 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.4 | last meaningful line 6.8 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.7 | last meaningful line 11.0 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 11.03 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.1 | repair_Violations best 425421 last 425421 rows 60 | before-window best 4.60625e+06, window best 425421 | PROGRESS: repair_Violations improved 90.8 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 8.0 | repair_Violations best 534567 last 534567 rows 63 | before-window best 839903, window best 534567 | PROGRESS: repair_Violations improved 36.4 % in window |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 7.4 | last meaningful line 0.4 h ago (486/486 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 7.9 | last meaningful line 0.2 h ago (494/494 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 7.9 | last meaningful line 0.4 h ago (490/490 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 7.0 | last meaningful line 0.2 h ago (485/485 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 6.6 | last meaningful line 0.0 h ago (505/505 lines) | PROGRESS: log still growing |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 7.6 | last meaningful line 0.4 h ago (484/484 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
