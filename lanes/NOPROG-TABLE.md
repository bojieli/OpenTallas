# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 2, 'YOUNG': 147, 'NO-DATA': 33, 'KEEP': 20, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 29.8 | last meaningful line 22.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1086754 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 0.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 20.1 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2170778 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-876577 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 1.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | abstract_exact | 6.8 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2455942 | ot_s81sl_leaf__t29 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1477/1477 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (358/358 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2634045 | svc_lo_dsdv_svc_rs__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (659/659 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2133530 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (698/698 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1038998-20987 | 1038998 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-1343405-21314 | 1343405 | run | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1941688-28869 | 1941688 | drv | 0.5 | repair_Violations best 112 last 160 rows 107 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | otc-2102065-8118 | 2102065 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc10 | otc-2717370-28392 | 2717370 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-824894-8162 | 824894 | qualify96 | 1.0 |  | NO-DATA: empty log |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-2013913 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 0.7 | last meaningful line 0.1 h ago (108/109 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_1273196_ff_4786 | so_1273196_ff_4786 | sta | 0.8 | last meaningful line -0.0 h ago (39987/39987 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_1273196_tt_4786 | so_1273196_tt_4786 | sta | 0.8 | last meaningful line 0.0 h ago (85596/85596 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_1620872_ff_58515 | so_1620872_ff_58515 | sta | 0.6 | last meaningful line -0.0 h ago (50989/50989 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_1620872_tt_58515 | so_1620872_tt_58515 | sta | 0.6 | last meaningful line -0.0 h ago (51674/51674 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_2505471_short_a600b4b3c9 | so_2505471_short_a600b4b3c9 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2655952_pg_37863b3cfe | so_2655952_pg_37863b3cfe | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1947491 | dsdv_slice_c1x_C__t1 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (330/331 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1973988 | dsdv_slice_c1x_C__t1 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.8 | last meaningful line 0.8 h ago (289/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (5837/5837 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (5866/5867 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-1784850 | dsdv_slice_c3x_C__t1 | 5_1_grt | 2.7 | last meaningful line 1.3 h ago (372/1378 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-839759 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-502515 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (7567/7568 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.1 h ago (359/359 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495020 | ot_s81sl_leaf__t8 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495365 | ot_s81sl_leaf__t8 | 5_1_grt | 1.0 | last meaningful line 0.3 h ago (202/202 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-326110 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-315958 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.4 | last meaningful line 2.3 h ago (95/95 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-1174028-10055 | 1174028 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-2016273-25704 | 2016273 | drv | 0.1 | repair_Viol best 702 last 702 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | otc-2152867-15273 | 2152867 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4103010-8507 | 4103010 | run | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-689835-26853 | 689835 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-565887 | s2eco-dp_kv3_hroot | route | 0.9 | last meaningful line 0.0 h ago (476/476 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 0.2 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-eng__t1-1715352 | s2eco-eng__t1 | route | 0.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1516984_ff_27117 | so_1516984_ff_27117 | sta | 0.4 | last meaningful line 0.0 h ago (6206/6206 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_1516984_tt_27117 | so_1516984_tt_27117 | sta | 0.4 | last meaningful line 0.0 h ago (6789/6789 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_558702_pg_21720 | so_558702_pg_21720 | pg_check | 0.6 | last meaningful line 0.5 h ago (18/18 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_796187_short_bec3c91afb | so_796187_short_bec3c91afb | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 3.9 | last meaningful line 0.2 h ago (441/442 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3648440-399 | 3648440 | replay | 0.2 | last meaningful line 0.0 h ago (925/925 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3650055-27684 | 3650055 | replay | 0.2 | last meaningful line 0.0 h ago (587/587 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3652633-22555 | 3652633 | replay | 0.2 | last meaningful line 0.0 h ago (924/924 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3655370-5427 | 3655370 | replay | 0.2 | last meaningful line 0.0 h ago (956/956 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3721093_ff_3399 | so_3721093_ff_3399 | sta | 0.1 | last meaningful line 0.0 h ago (47326/47326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1461694 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3996991 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.7 | last meaningful line 0.0 h ago (7270/7270 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.2 | last meaningful line 0.3 h ago (85/85 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_1_grt | 1.7 | last meaningful line 1.3 h ago (383/1400 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 5_1_grt | 13.1 | last meaningful line 3.8 h ago (303/1318 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-715436 | kv3_pv_v1n | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (401/401 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-1914195 | kv3_pv_v3 | 5_1_grt | 4.3 | last meaningful line 2.0 h ago (367/1386 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 5.6 | drt_violations best 99564 last 99564 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.4 | last meaningful line 3.8 h ago (98/98 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (657/657 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 0.7 | repair_Violations best 1.37547e+06 last 1.37547e+06 rows 11 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dplhang2-A200dbg | dplhang2-A200dbg | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | dplhang2-D200spread | dplhang2-D200spread | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 16.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 16.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3714869-3246 | 3714869 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4162961 | s2eco-dp_kv3_pc | route | 0.7 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-225004 | s2eco-dp_kv3_pc_v1 | route | 0.5 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 0.7 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 0.7 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 0.6 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_ff_87724 | so_2488263_ff_87724 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_tt_87724 | so_2488263_tt_87724 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (299/300 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1882440 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1612750 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.9 | overflow best 0.1977 last 0.1977 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2943692 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.4 | overflow best 0.6403 last 0.6403 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | port_bind | 0.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-2609153-19478 | 2609153 | drv | 0.5 | repair_Violations best 53 last 72 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | otc-2828386-24022 | 2828386 | route36 | 0.5 | last meaningful line 0.1 h ago (1410/1410 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2935324-17342 | 2935324 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3165788-28087 | 3165788 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3328202-18473 | 3328202 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3414796-31185 | 3414796 | route3d | 0.2 | last meaningful line 0.0 h ago (56/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3622782-3925 | 3622782 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3705979-13765 | 3705979 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3923027-10590 | 3923027 | check | 0.0 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3933090-19916 | 3933090 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t12-302204 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2283057_ff_98178 | so_2283057_ff_98178 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_2283057_tt_98178 | so_2283057_tt_98178 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_3077301_short_667f4b4c86 | so_3077301_short_667f4b4c86 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3102508_ff_70253 | so_3102508_ff_70253 | sta | 0.4 | last meaningful line 0.2 h ago (1515/1515 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_3102508_tt_70253 | so_3102508_tt_70253 | sta | 0.4 | last meaningful line 0.2 h ago (1515/1515 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_3707327_pg_53151 | so_3707327_pg_53151 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | tiles_seam17_tiles_plan | tiles_seam17_tiles_plan | plan | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-683340 | ot_s81sl_leaf__t6 | 5_2_route | 3.3 | drt_violations best 4781 last 4781 rows 3 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2592930-15642 | 2592930 | trial | 0.7 | last meaningful line 0.0 h ago (541/541 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3114964 | s2eco-dp_kv3_pc | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1782033 | s2eco-dp_kv3_pc_v3 | route | 0.7 | last meaningful line 0.1 h ago (360/360 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2680700 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3073482 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-2498154 | s2eco-dp_ot_s81sl_leaf__t69 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_305066_ff_75765 | so_305066_ff_75765 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_305066_tt_75765 | so_305066_tt_75765 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (3401/3401 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1026187-14614 | 1026187 | drt | 0.3 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1026851-23834 | 1026851 | drt | 0.3 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1055618-886 | 1055618 | drt | 0.3 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1055814-24985 | 1055814 | drt | 0.3 | last meaningful line 0.1 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1112330-18873 | 1112330 | drt | 0.3 | last meaningful line 0.1 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1112376-24423 | 1112376 | drt | 0.3 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1112992-2976 | 1112992 | drt | 0.3 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1113955-9006 | 1113955 | drt | 0.3 | last meaningful line 0.1 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1114306-11959 | 1114306 | drt | 0.3 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1227884-27923 | 1227884 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1247854-10529 | 1247854 | drt | 0.2 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1248584-15861 | 1248584 | drt | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1249472-18352 | 1249472 | drt | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1250121-12770 | 1250121 | drt | 0.2 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1251394-10270 | 1251394 | drt | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1251952-14817 | 1251952 | drt | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1326177-8825 | 1326177 | drt | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1326629-23340 | 1326629 | drt | 0.2 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-135119-20685 | 135119 | trial | 0.7 | last meaningful line 0.1 h ago (690/690 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1392441-2817 | 1392441 | drt | 0.2 | last meaningful line 0.1 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1392950-6506 | 1392950 | drt | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1393542-5015 | 1393542 | drt | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-147368-30327 | 147368 | trial | 0.7 | last meaningful line 0.2 h ago (360/360 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-157565-19845 | 157565 | trial | 0.7 | last meaningful line 0.2 h ago (466/466 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-190055-20158 | 190055 | trial | 0.7 | last meaningful line 0.1 h ago (666/666 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-208655-17507 | 208655 | trial | 0.7 | last meaningful line 0.2 h ago (405/405 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-241742-3615 | 241742 | trial | 0.7 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-261343-23311 | 261343 | trial | 0.7 | last meaningful line 0.2 h ago (607/607 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-292614-5268 | 292614 | trial | 0.7 | last meaningful line 0.1 h ago (693/693 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-315086-21743 | 315086 | trial | 0.7 | last meaningful line 0.1 h ago (452/452 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-349042-9280 | 349042 | trial | 0.7 | last meaningful line 0.1 h ago (733/733 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-374174-8602 | 374174 | trial | 0.7 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-385971-23491 | 385971 | trial | 0.6 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-413436-24553 | 413436 | trial | 0.6 | last meaningful line 0.1 h ago (541/541 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-816588-32342 | 816588 | drt | 0.5 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-818434-13981 | 818434 | drt | 0.5 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-818956-29488 | 818956 | drt | 0.5 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-847685-24984 | 847685 | drt | 0.4 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-929597-26096 | 929597 | drt | 0.4 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-931034-30626 | 931034 | drt | 0.4 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-966949-24556 | 966949 | drt | 0.4 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-967848-24437 | 967848 | drt | 0.4 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1035783 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-840631 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-840508 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-869645 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-840046 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1068591-24426 | 1068591 | macros_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1075485-24733 | 1075485 | macros_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1083457-6182 | 1083457 | macros_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.0 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 25.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 25.2 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-3492299 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1928694 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3283031 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 28.6 | last meaningful line 3.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 30.0 | last meaningful line 1.5 h ago (2934/2934 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 7.5 | last meaningful line 7.3 h ago (5/5 lines) | PROGRESS: computing (1.01 cores), quiet 7.29 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 20.8 | last meaningful line 3.0 h ago (180/180 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
