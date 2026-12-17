# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 2, 'YOUNG': 123, 'NO-DATA': 36, 'KEEP': 19, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 29.6 | last meaningful line 21.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1086754 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 0.6 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 19.8 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2170778 | dsdv_slice_lepw_mu_C__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line -0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-876577 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.5 h ago (147/147 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | abstract_exact | 6.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-3721741 | kv3_pv_v6n | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.4 | repair_Viol best 4035 last 4035 rows 835 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2133530 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1038998-20987 | 1038998 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1343405-21314 | 1343405 | run | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1941688-28869 | 1941688 | drv | 0.2 | repair_Viol best 274 last 274 rows 358 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-2102065-8118 | 2102065 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2226618-21638 | 2226618 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-694400-4251 | 694400 | abstract_exact | 0.8 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-824894-8162 | 824894 | qualify96 | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-2013913 | s2eco-dp_kv3_pc_v1 | route | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 0.5 | last meaningful line 0.2 h ago (102/103 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_1273196_ff_4786 | so_1273196_ff_4786 | sta | 0.5 | last meaningful line 0.1 h ago (5692/5692 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_1273196_tt_4786 | so_1273196_tt_4786 | sta | 0.5 | last meaningful line 0.1 h ago (6101/6101 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_1620872_ff_58515 | so_1620872_ff_58515 | sta | 0.4 | last meaningful line 0.1 h ago (5679/5679 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_1620872_tt_58515 | so_1620872_tt_58515 | sta | 0.4 | last meaningful line 0.1 h ago (6091/6091 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_1783265_short_a600b4b3c9 | so_1783265_short_a600b4b3c9 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1947491 | dsdv_slice_c1x_C__t1 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (215/215 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1973988 | dsdv_slice_c1x_C__t1 | 4_1_cts | 5.2 | last meaningful line 2.5 h ago (6819/6819 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.6 | last meaningful line 0.5 h ago (289/292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (5810/5810 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (5809/5809 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1688890 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-1784850 | dsdv_slice_c3x_C__t1 | 5_1_grt | 2.4 | last meaningful line 1.0 h ago (372/1378 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-839759 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-502515 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (7492/7492 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495020 | ot_s81sl_leaf__t8 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495365 | ot_s81sl_leaf__t8 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-326110 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.1 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-315958 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.1 | last meaningful line 2.0 h ago (95/95 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1174028-10055 | 1174028 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1705676-4678 | 1705676 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1715395-7491 | 1715395 | drv | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1719071-8406 | 1719071 | sta | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4103010-8507 | 4103010 | run | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-662464-30787 | 662464 | drv | 0.6 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-689835-26853 | 689835 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-565887 | s2eco-dp_kv3_hroot | route | 0.6 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1516984_ff_27117 | so_1516984_ff_27117 | sta | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1516984_tt_27117 | so_1516984_tt_27117 | sta | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_558702_pg_21720 | so_558702_pg_21720 | pg_check | 0.3 | last meaningful line 0.3 h ago (18/18 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_796187_pg_83135 | so_796187_pg_83135 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (439/440 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3359347-17207 | 3359347 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3996991 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 0.7 | repair_Remaining best 282052 last 282052 rows 106 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (7243/7243 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_1_grt | 1.5 | last meaningful line 1.0 h ago (383/1398 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 5_1_grt | 12.8 | last meaningful line 3.5 h ago (303/1318 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-715436 | kv3_pv_v1n | reg_fanout | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pv_v3-1914195 | kv3_pv_v3 | 5_1_grt | 4.0 | last meaningful line 1.8 h ago (367/1386 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 5.3 | drt_violations best 99564 last 99564 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.2 | last meaningful line 3.5 h ago (98/98 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (657/657 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 0.5 | last meaningful line 0.1 h ago (84/84 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dplhang2-A200dbg | dplhang2-A200dbg | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | dplhang2-D200spread | dplhang2-D200spread | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1094582-26429 | 1094582 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1166450-25324 | 1166450 | drv | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1182304-11705 | 1182304 | drv | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 16.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 16.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3714869-3246 | 3714869 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4162961 | s2eco-dp_kv3_pc | route | 0.5 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-225004 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 0.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 0.4 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 0.4 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_ff_87724 | so_2488263_ff_87724 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_tt_87724 | so_2488263_tt_87724 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1882440 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1612750 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2943692 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.4122 last 0.4122 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-2609153-19478 | 2609153 | drv | 0.3 | repair_Viol best 4683 last 4683 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | otc-2828386-24022 | 2828386 | route36 | 0.2 | last meaningful line 0.0 h ago (1260/1260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2935324-17342 | 2935324 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3165788-28087 | 3165788 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3193070-3207 | 3193070 | drv | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3328202-18473 | 3328202 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3345285-11266 | 3345285 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3345666-3908 | 3345666 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3346433-25891 | 3346433 | verify | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t12-302204 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2283057_ff_98178 | so_2283057_ff_98178 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2283057_tt_98178 | so_2283057_tt_98178 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_3077301_pg_60968 | so_3077301_pg_60968 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3102508_ff_70253 | so_3102508_ff_70253 | sta | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3102508_tt_70253 | so_3102508_tt_70253 | sta | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-683340 | ot_s81sl_leaf__t6 | 5_2_route | 3.0 | drt_violations best 9032 last 9032 rows 2 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-2592930-15642 | 2592930 | trial | 0.4 | last meaningful line 0.0 h ago (527/527 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3114964 | s2eco-dp_kv3_pc | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1782033 | s2eco-dp_kv3_pc_v3 | route | 0.4 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2680700 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3073482 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-2498154 | s2eco-dp_ot_s81sl_leaf__t69 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_2234741_short_2ca6e6dd23 | so_2234741_short_2ca6e6dd23 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (3395/3395 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1026187-14614 | 1026187 | drt | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1026851-23834 | 1026851 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1055618-886 | 1055618 | drt | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1055814-24985 | 1055814 | drt | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1112330-18873 | 1112330 | drt | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1112376-24423 | 1112376 | drt | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1112992-2976 | 1112992 | drt | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1113955-9006 | 1113955 | drt | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1114306-11959 | 1114306 | drt | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1227884-27923 | 1227884 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1228118-6784 | 1228118 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1228707-17918 | 1228707 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1228813-5588 | 1228813 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1229575-31696 | 1229575 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1230041-20092 | 1230041 | drt | 0.0 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-135119-20685 | 135119 | trial | 0.5 | last meaningful line 0.1 h ago (686/686 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-147368-30327 | 147368 | trial | 0.5 | last meaningful line 0.1 h ago (358/358 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-157565-19845 | 157565 | trial | 0.5 | last meaningful line 0.2 h ago (464/464 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-190055-20158 | 190055 | trial | 0.5 | last meaningful line 0.1 h ago (662/662 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-208655-17507 | 208655 | trial | 0.5 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-241742-3615 | 241742 | trial | 0.5 | last meaningful line 0.1 h ago (444/444 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-261343-23311 | 261343 | trial | 0.4 | last meaningful line 0.1 h ago (605/605 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-292614-5268 | 292614 | trial | 0.4 | last meaningful line 0.1 h ago (689/689 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-315086-21743 | 315086 | trial | 0.4 | last meaningful line 0.1 h ago (400/400 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-349042-9280 | 349042 | trial | 0.4 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-374174-8602 | 374174 | trial | 0.4 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-385971-23491 | 385971 | trial | 0.4 | last meaningful line 0.1 h ago (477/477 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-413436-24553 | 413436 | trial | 0.4 | last meaningful line 0.1 h ago (487/487 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-816588-32342 | 816588 | drt | 0.2 | last meaningful line 0.1 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-818434-13981 | 818434 | drt | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-818956-29488 | 818956 | drt | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-847685-24984 | 847685 | drt | 0.2 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-929597-26096 | 929597 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-931034-30626 | 931034 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-966949-24556 | 966949 | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-967848-24437 | 967848 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1035783 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-840631 | col_h9_r0_p1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-840508 | col_h9_r0_p1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-869645 | col_h9_r0_p1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-840046 | col_h9_r0_p1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1068591-24426 | 1068591 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1075485-24733 | 1075485 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1083457-6182 | 1083457 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 25.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 24.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1928694 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3283031 | col_h9_r1__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 28.4 | last meaningful line 3.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 29.8 | last meaningful line 1.3 h ago (2934/2934 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 7.2 | last meaningful line 7.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.04 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 20.6 | last meaningful line 2.8 h ago (180/180 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
