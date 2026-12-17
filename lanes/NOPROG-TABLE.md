# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 4, 'NO-DATA': 24, 'YOUNG': 104, 'KEEP': 16, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 35.1 | last meaningful line 23.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 12.7 | last meaningful line 12.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:89002 -> 10:36952 | GRT-LABEL: DESIGN-FAIL: overflow 36952 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:40000 -> 10:12188 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 25.3 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:5599 -> 10:2336 | GRT-LABEL: DESIGN-FAIL: overflow 2336 at round 10 > 1000 |  |
| epyc10 | ap-ageom-lo17m9_t6-dump-1788894 | ap-ageom-lo17m9_t6-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (6535/6536 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.8 | last meaningful line 2.0 h ago (51/51 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-3891409 | dsdv_slice_c1x_C__t6 | 2_3_floorplan_tapcell | 2.9 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3859742 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-1967745 | kv3_pv_v2ne | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (234/234 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-2210518 | kv3_pv_v3 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (238/238 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-4069916 | kv3_pv_v4n | 5_1_grt | 2.8 | last meaningful line 0.8 h ago (361/1382 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3426977 | kv3_pv_v4ne | 4_1_cts | 1.3 | last meaningful line 0.2 h ago (7251/7251 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 5.3 | drt_violations best 100409 last 100409 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (339/1356 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 4.9 | last meaningful line 3.0 h ago (83/83 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.9 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.4 | last meaningful line 1.0 h ago (143/143 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1592699-18093 | 1592699 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-240469-4136 | 240469 | run | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-269329-26093 | 269329 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 3.1 | last meaningful line 1.5 h ago (2302/2302 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 2.6 | last meaningful line 0.4 h ago (451/451 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 2.0 | last meaningful line 0.4 h ago (447/447 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 6.0 | last meaningful line 0.2 h ago (432/432 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.8 | last meaningful line 3.0 h ago (336/1353 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.8 | last meaningful line 4.0 h ago (336/1355 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 4_1_cts | 5.2 | last meaningful line 0.0 h ago (3652/3652 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 4_1_cts | 5.5 | last meaningful line 0.1 h ago (6406/6406 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 8.0 | last meaningful line 0.2 h ago (7580/7580 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-4170203 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.7832 last 0.7834 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 5_2_route | 7.4 | drt_violations best 242669 last 242669 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.4 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1907800 | ot_s81sl_leaf__t72 | 5_1_grt | 3.0 | last meaningful line 2.0 h ago (347/1366 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-4090463 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.5 | overflow best 0.239 last 0.239 rows 36 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 5.2 | last meaningful line 3.5 h ago (359/1376 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (1206/1206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1506510-20098 | 1506510 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1598339-12984 | 1598339 | route | 0.0 | last meaningful line 0.0 h ago (1312/1312 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3696652-27859 | 3696652 | run | 1.7 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 5.2 | last meaningful line 0.2 h ago (702/702 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-2016245 | s2eco-dp_kv3_pc | route | 3.6 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 1.7 | last meaningful line 0.2 h ago (447/447 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-3345770 | s2eco-dp_kv3_sys_c | route | 4.1 | last meaningful line 0.0 h ago (1819/1819 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | so_454411_pg_90290 | so_454411_pg_90290 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 9.2 | drt_violations best 13179 last 13179 rows 2 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | otc-1901079-28065 | 1901079 | restart | 1.3 | last meaningful line 0.1 h ago (1356/1356 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-1984457-25267 | 1984457 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2092064-28554 | 2092064 | route | 1.0 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2669004-29298 | 2669004 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-284934-26813 | 284934 | resume | 4.0 | last meaningful line 0.0 h ago (545/545 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-647530-3734 | 647530 | join | 3.4 | last meaningful line 0.0 h ago (1143/1143 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-eng__t1-1890088 | s2eco-eng__t1 | route | 1.2 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 4_1_cts | 5.5 | last meaningful line 0.2 h ago (6758/6758 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-322753 | dsdv_slice_iq_C__t1 | selrange | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3426458 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (6113/6113 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.0 | last meaningful line 1.8 h ago (332/1339 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3872228 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.222 last 0.222 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 8.4 | last meaningful line 0.1 h ago (7782/7782 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 7.0 | last meaningful line 0.2 h ago (414/415 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 6_report | 10.8 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.4 | last meaningful line 4.8 h ago (99/99 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.1 | repair_Violations best 495487 last 495487 rows 41 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 6.0 | repair_Violations best 596782 last 596782 rows 47 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 21.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 21.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3341736-12182 | 3341736 | do | 1.1 | last meaningful line 0.0 h ago (2107/2107 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-4010904-10713 | 4010904 | drv | 0.7 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 5.4 | last meaningful line 0.4 h ago (474/474 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3426540 | s2eco-dp_kv3_pc_v1 | route | 0.8 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 5.3 | last meaningful line 0.2 h ago (490/490 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 5.9 | last meaningful line 0.4 h ago (482/482 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 5.9 | last meaningful line 0.2 h ago (480/480 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 5.9 | last meaningful line 0.4 h ago (482/482 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 5.6 | last meaningful line 0.2 h ago (491/491 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 6.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 5_1_grt | 6.2 | last meaningful line 2.0 h ago (1376/2385 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 5.3 | overflow best 0.2976 last 0.3299 rows 302 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.9 | last meaningful line 1.3 h ago (341/1349 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 5.3 | overflow best 0.3003 last 0.4617 rows 120 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.8 | overflow best 0.298 last 0.3988 rows 145 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.5 | overflow best 0.6337 last 0.6337 rows 29 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 5.0 | overflow best 0.2942 last 0.2942 rows 110 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-281975-2397 | 281975 | 4_1_cts | 5.0 | last meaningful line 0.5 h ago (6143/6143 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | otc-3933090-19916 | 3933090 | do | 5.3 | last meaningful line 0.1 h ago (6271/6271 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2522496 | s2eco-dp_kv3_pc | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3889463 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 5.0 | last meaningful line 0.2 h ago (432/432 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 4.6 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 5.6 | last meaningful line 0.4 h ago (436/436 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 0.4 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-ot_s81sl_leaf__t50-1307649 | s2eco-ot_s81sl_leaf__t50 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | so_4042748_pg_27141 | so_4042748_pg_27141 | pg_check | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1131850-3077 | 1131850 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2225480-9765 | 2225480 | drv | 2.6 | last meaningful line 0.0 h ago (685/685 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_618594_ff_21597 | so_618594_ff_21597 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_618594_tt_21597 | so_618594_tt_21597 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.6 | last meaningful line 3.8 h ago (290/310 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-925684 | dsdv_slice_c3x_C__t1 | selrange | 1.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-545924 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-487428 | sle_su_c | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2637393 | slw_su_c | 3_3_place_gp | 0.6 | overflow best 0.4466 last 0.4466 rows 5 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | otc-1989333-26968 | 1989333 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2369924-12026 | 2369924 | do | 0.8 | last meaningful line 0.0 h ago (600/600 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2647099-26915 | 2647099 | do | 0.6 | last meaningful line 0.3 h ago (506/506 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3287344-7743 | 3287344 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3503275-11279 | 3503275 | 3_4_place_resized | 0.3 | last meaningful line 0.1 h ago (439/439 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3782761-30555 | 3782761 | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3880811-21344 | 3880811 | grt | 3.6 | last meaningful line 0.2 h ago (106/107 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | otc-4050932-21267 | 4050932 | render | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3692931 | col_h9_r0_p1__t1 | 5_2_route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1124704-6260 | 1124704 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-237816-5703 | 237816 | merged.clip | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-239441-12034 | 239441 | parent_only.clip | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4093192-3167 | 4093192 | macros_only_14 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3806356 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 9.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 30.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 30.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 35.3 | last meaningful line 0.3 h ago (2994/2994 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 9.7 | last meaningful line 9.0 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 9.03 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
