# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 4, 'YOUNG': 97, 'NO-DATA': 25, 'KEEP': 16, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 35.3 | last meaningful line 23.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 23.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 13.0 | last meaningful line 12.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:89002 -> 10:36952 | GRT-LABEL: DESIGN-FAIL: overflow 36952 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:40000 -> 10:12188 | GRT-LABEL: DESIGN-FAIL: overflow 12188 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:53946 -> 10:10700 | GRT-LABEL: DESIGN-FAIL: overflow 10700 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 25.8 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | acl-2371390 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 4_1_cts | 6.7 | last meaningful line 0.1 h ago (6670/6670 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 6.3 | last meaningful line 2.5 h ago (51/51 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-3891409 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.2401 last 0.2401 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3799048 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-3859742 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_pv_v2ne-1967745 | kv3_pv_v2ne | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-2210518 | kv3_pv_v3 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3426977 | kv3_pv_v4ne | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 5_2_route | 5.8 | drt_violations best 100409 last 100409 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-132114 | ot_s81sl_leaf__t29 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-2005004 | ot_s81sl_leaf__t72 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7127 last 0.7127 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3633719 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 5.4 | last meaningful line 3.5 h ago (83/83 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.4 | last meaningful line 3.8 h ago (86/86 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1203421 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 0.8 | repair_Viol best 4030 last 4030 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.9 | last meaningful line 0.7 h ago (144/144 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2035049-23133 | 2035049 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-240469-4136 | 240469 | run | 1.3 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-2760754-17771 | 2760754 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2781193-30831 | 2781193 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3358638-32549 | 3358638 | do | 3.6 | last meaningful line 2.0 h ago (2302/2302 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-3051985 | s2eco-dp_kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3968659 | s2eco-dp_kv3_pc_v1 | route | 3.1 | last meaningful line 0.2 h ago (453/453 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3666692 | s2eco-dp_kv3_pc_v1 | route | 2.5 | last meaningful line 0.4 h ago (449/449 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 5_1_grt | 10.6 | last meaningful line 3.8 h ago (336/1355 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.9 | last meaningful line 0.1 h ago (243/257 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (6550/6550 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 8.8 | last meaningful line 0.1 h ago (7850/7850 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-4170203 | kv3_pc_v1 | 3_4_place_resized | 2.2 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 5_2_route | 8.1 | drt_violations best 242669 last 242669 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.1 | last meaningful line 0.0 h ago (1255/1255 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 5.9 | last meaningful line 4.2 h ago (359/1378 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-367601 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (1338/1342 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | ot-canary-2514188 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1972684-11216 | 1972684 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2473337-10831 | 2473337 | drv | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 6.0 | last meaningful line 0.2 h ago (708/708 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-3238000 | s2eco-dp_kv3_pc_v1 | route | 2.5 | last meaningful line 0.2 h ago (453/453 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_sys_c-3345770 | s2eco-dp_kv3_sys_c | route | 4.8 | last meaningful line 0.0 h ago (2534/2534 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | so_2125330_ff_46397 | so_2125330_ff_46397 | sta | 0.3 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_2125330_tt_46397 | so_2125330_tt_46397 | sta | 0.3 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1901079-28065 | 1901079 | restart | 1.5 | last meaningful line 0.0 h ago (1411/1411 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-2092064-28554 | 2092064 | route | 1.3 | last meaningful line 0.1 h ago (533/533 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2707926-24634 | 2707926 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-284934-26813 | 284934 | resume | 4.2 | last meaningful line 0.1 h ago (1183/1183 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-647530-3734 | 647530 | join | 3.6 | last meaningful line 0.0 h ago (1317/1317 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-eng__t1-1890088 | s2eco-eng__t1 | route | 1.5 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | 4_1_cts | 6.0 | last meaningful line 0.7 h ago (6758/6758 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-322753 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 0.9 | overflow best 0.8061 last 0.8073 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1317833 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 0.4 | overflow best 0.6739 last 0.6739 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2327667 | dsdv_slice_kv512_C__t1 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (6097/6097 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3388238 | dsdv_slice_kv512_C__t1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3426458 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3713307 | dsdv_slice_kv512_C__t1 | 4_1_cts | 4.6 | last meaningful line 0.8 h ago (6113/6113 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1535346 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.5 | last meaningful line 2.3 h ago (332/1340 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3858926 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3872228 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.3 | repair_Remaining best 330687 last 330687 rows 121 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_2_route | 7.5 | last meaningful line 0.5 h ago (416/417 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 6_report | 11.3 | last meaningful line 0.2 h ago (150/150 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.9 | last meaningful line 5.3 h ago (99/99 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.6 | repair_Violations best 468614 last 468614 rows 46 | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 22.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 22.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3341736-12182 | 3341736 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4010200 | s2eco-dp_kv3_pc | route | 0.3 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 5.9 | last meaningful line 0.2 h ago (478/478 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3426540 | s2eco-dp_kv3_pc_v1 | route | 1.3 | last meaningful line 0.1 h ago (443/443 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 5.8 | last meaningful line 0.2 h ago (494/494 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 5.8 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1919420 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 4.7 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2612202 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.4 | last meaningful line 1.8 h ago (341/1351 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 5.8 | overflow best 0.3003 last 0.3027 rows 147 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 6.3 | overflow best 0.298 last 0.2984 rows 170 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3458652 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 4.0 | overflow best 0.351 last 0.5632 rows 39 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 5.5 | overflow best 0.2942 last 0.3294 rows 140 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-2208343-9906 | 2208343 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2285518-13107 | 2285518 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2286894-16276 | 2286894 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-281975-2397 | 281975 | do | 5.5 | last meaningful line 0.1 h ago (6205/6205 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | otc-980399-29201 | 980399 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-2522496 | s2eco-dp_kv3_pc | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r877307f5d-3889463 | s2eco-dp_kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3948649 | s2eco-dp_kv3_pc_v1 | route | 5.5 | last meaningful line 0.2 h ago (434/434 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-273337 | s2eco-dp_kv3_pc_v1 | route | 5.1 | last meaningful line 0.2 h ago (457/457 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 6.1 | last meaningful line 0.2 h ago (478/478 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3910072 | s2eco-dp_kv3_pc_v1 | route | 0.9 | last meaningful line 0.2 h ago (178/178 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-3062593 | s2eco-dp_kv3_pv_v6ne | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t75-1654091 | s2eco-dp_ot_s81sl_leaf__t75 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | so_1037970_ff_15772 | so_1037970_ff_15772 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2326/2326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1037970_tt_15772 | so_1037970_tt_15772 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2326/2326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4181327-5958 | 4181327 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-2223994 | s2eco-dp_kv3_pc_v3 | route | 0.4 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2161919 | s2eco-dp_ot_s81sl_leaf__t6 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1275440_short_192cf637e4 | so_1275440_short_192cf637e4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 9.1 | last meaningful line 4.3 h ago (290/311 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-925684 | dsdv_slice_c3x_C__t1 | selrange | 1.8 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1043721 | dsdv_slice_iq_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-75475 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-781747 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-518535 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-539408 | sle_su_c | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9967 last 0.9967 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-103592 | slw_su_c | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2484740 | slw_su_c | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1460/1464 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-2637393 | slw_su_c | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (489/489 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1151976-28703 | 1151976 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-218694-22223 | 218694 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3503275-11279 | 3503275 | 3_5_place_dp | 0.8 | last meaningful line 0.3 h ago (48/48 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-366378-5373 | 366378 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8181 last 0.8471 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | otc-3880811-21344 | 3880811 | grt | 4.1 | last meaningful line 0.2 h ago (114/115 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | otc-661448-25602 | 661448 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3692931 | col_h9_r0_p1__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1124704-6260 | 1124704 | macros_only.clip | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-237816-5703 | 237816 | macros_only_22 | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-239441-12034 | 239441 | deck_pin | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4093192-3167 | 4093192 | merged_0 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3806356 | col_h10_r0_p1__t1 | 3_5_place_dp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 9.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 31.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 30.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1150659 | col_h9_r1__t1 | 5_2_route | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 35.8 | last meaningful line 0.8 h ago (2994/2994 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 6.5 | last meaningful line 0.1 h ago (481/481 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 9.4 | drt_violations best 5767 last 5767 rows 3 | before-window best 128735, window best 5767 | PROGRESS: drt_violations improved 95.5 % in window |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 8.9 | last meaningful line 0.1 h ago (7791/7791 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 10.2 | last meaningful line 9.5 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 9.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 6.5 | repair_Violations best 578545 last 578545 rows 52 | before-window best 5.08869e+06, window best 578545 | PROGRESS: repair_Violations improved 88.6 % in window |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 6.4 | last meaningful line 0.4 h ago (484/484 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 6.4 | last meaningful line 0.2 h ago (482/482 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 6.4 | last meaningful line 0.4 h ago (484/484 lines) | PROGRESS: log still growing |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 6.1 | last meaningful line 0.1 h ago (496/496 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
