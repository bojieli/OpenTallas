# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-17 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'YOUNG': 144, 'NO-DATA': 32, 'KEEP': 21, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 30.1 | last meaningful line 22.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1086754 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 1.1 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kv3_hub_Wi-2726518 | kv3_hub_Wi | 5_1_grt | 2.0 | grt rounds 2 overflow 5:9888 -> 10:1415 | GRT-LABEL: DESIGN-FAIL: overflow 1415 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 20.3 | grt rounds 3 overflow 5:62363 -> 10:54938 -> 15:46278 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-975603 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.2 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2244571 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-1832130 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2448906 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2170778 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.6 | last meaningful line 0.3 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2840763 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-876577 | dsdv_slice_lepw_mu_C__t1 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | abstract_exact | 7.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 7.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2583445 | kv3_pv_v6n | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2455942 | ot_s81sl_leaf__t29 | 3_3_place_gp | 0.4 | overflow best 0.7314 last 0.7328 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9667 last 0.9667 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2634045 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2133530 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4167 last 4167 rows 321 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-1343405-21314 | 1343405 | run | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2102065-8118 | 2102065 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-2724024-16890 | 2724024 | do | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2824598-13994 | 2824598 | pad | 0.2 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3244193-31443 | 3244193 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3288720-11574 | 3288720 | do | 0.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3299203-3052 | 3299203 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3318839-21996 | 3318839 | do | 0.0 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3338920-5874 | 3338920 | drv | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-824894-8162 | 824894 | drc_after | 1.2 | last meaningful line 1.0 h ago (205/205 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-326496 | s2eco-dp_kv3_hub_Wo | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8afe1e027-2013913 | s2eco-dp_kv3_pc_v1 | route | 0.5 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | s81colmerge_armm_merge | s81colmerge_armm_merge | route | 1.0 | last meaningful line 0.3 h ago (110/111 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_1273196_pg_4786 | so_1273196_pg_4786 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1620872_pg_58515 | so_1620872_pg_58515 | pg_check | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2505471_short_a600b4b3c9 | so_2505471_short_a600b4b3c9 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_pghigh17_tiles_plan | tiles_pghigh17_tiles_plan | plan | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1947491 | dsdv_slice_c1x_C__t1 | 5_1_grt | 5.7 | last meaningful line 0.3 h ago (330/1334 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1973988 | dsdv_slice_c1x_C__t1 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.1 | last meaningful line 1.0 h ago (289/293 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (5867/5867 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (6017/6018 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t6-1927390 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1375645 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-1784850 | dsdv_slice_c3x_C__t1 | 5_1_grt | 2.9 | last meaningful line 1.5 h ago (372/1378 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-839759 | dsdv_slice_c3x_C__t1 | selrange | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-502515 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (7606/7606 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1492860 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 0.6 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495020 | ot_s81sl_leaf__t8 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (329/333 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-495365 | ot_s81sl_leaf__t8 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (331/335 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1879059 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (103/103 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-315958 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.6 | last meaningful line 2.5 h ago (95/95 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-1174028-10055 | 1174028 | macros_only.clip | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-2016273-25704 | 2016273 | drv | 0.4 | repair_Viol best 700 last 700 rows 142 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | otc-2171891-9079 | 2171891 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-689835-26853 | 689835 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-565887 | s2eco-dp_kv3_hroot | route | 1.1 | last meaningful line 0.1 h ago (480/480 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-662411 | s2eco-dp_kv3_hub_Ei | route | 0.5 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-eng__t1-1715352 | s2eco-eng__t1 | route | 0.5 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1516984_ff_27117 | so_1516984_ff_27117 | sta | 0.6 | last meaningful line 0.1 h ago (6216/6216 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1516984_tt_27117 | so_1516984_tt_27117 | sta | 0.6 | last meaningful line 0.1 h ago (6801/6801 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_558702_pg_21720 | so_558702_pg_21720 | pg_check | 0.8 | last meaningful line 0.2 h ago (477/477 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_796187_short_bec3c91afb | so_796187_short_bec3c91afb | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 5_2_route | 4.2 | last meaningful line 0.1 h ago (445/446 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3818163-2931 | 3818163 | replay | 0.2 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3819468-20530 | 3819468 | replay | 0.2 | last meaningful line 0.0 h ago (952/952 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1139390 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-705610 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1461694 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 0.4 | overflow best 0.6718 last 0.6718 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-1760061 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 0.2 | overflow best 0.7995 last 0.8006 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3996991 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 6.0 | last meaningful line 0.1 h ago (7327/7327 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.4 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 5_1_grt | 13.3 | last meaningful line 4.0 h ago (303/1318 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-715436 | kv3_pv_v1n | 2_1_floorplan | 0.7 | last meaningful line 0.3 h ago (401/401 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 5.8 | drt_violations best 99564 last 99564 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.7 | last meaningful line 4.0 h ago (98/98 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4019578 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.1 | overflow best 0.8338 last 0.8364 rows 19 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-197369 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 1.0 | repair_Violations best 1.09084e+06 last 1.09084e+06 rows 13 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dplhang2-A200dbg | dplhang2-A200dbg | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | dplhang2-D200spread | dplhang2-D200spread | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 16.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3714869-3246 | 3714869 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-4162961 | s2eco-dp_kv3_pc | route | 1.0 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1166254 | s2eco-dp_kv3_pc_v1 | route | 0.4 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-225004 | s2eco-dp_kv3_pc_v1 | route | 0.8 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1182262 | s2eco-dp_kv3_pc_v1 | route | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-4190260 | s2eco-dp_kv3_pc_v1 | route | 0.9 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-22518 | s2eco-dp_kv3_pc_v1 | route | 0.9 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-110053 | s2eco-dp_kv3_pc_v1 | route | 0.9 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-5774 | s2eco-dp_kv3_pc_v1 | route | 0.6 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-2945452 | s2eco-dp_kv3_pv_v6n | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_ff_87724 | so_2488263_ff_87724 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_tt_87724 | so_2488263_tt_87724 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (299/301 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1344201 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6911 last 0.6911 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1882440 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3915437 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1612750 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2943692 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2630104 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.8 | repair_Viol best 4032 last 4032 rows 283 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-253190 | svc_lo_dsdv_svc_rs__t5 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-212573-0-digest | ot-rb-212573-0-digest | digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2150031-21058 | 2150031 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-275114-32425 | 275114 | drv | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-281975-2397 | 281975 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2828386-24022 | 2828386 | route36 | 0.7 | last meaningful line 0.2 h ago (1414/1414 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-288171-7691 | 288171 | report | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2935324-17342 | 2935324 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3165788-28087 | 3165788 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3328202-18473 | 3328202 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3414796-31185 | 3414796 | route3d | 0.5 | last meaningful line 0.2 h ago (60/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3622782-3925 | 3622782 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3933090-19916 | 3933090 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2645710 | s2eco-dp_kv3_pc_v1 | route | 0.6 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t12-302204 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-1963368 | s2eco-dp_ot_s81sl_leaf__t36 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | so_150228_ff_36691 | so_150228_ff_36691 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_150228_tt_36691 | so_150228_tt_36691 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2283057_ff_98178 | so_2283057_ff_98178 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_3102508_ff_70253 | so_3102508_ff_70253 | sta | 0.6 | last meaningful line 0.2 h ago (1515/1515 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3102508_tt_70253 | so_3102508_tt_70253 | sta | 0.6 | last meaningful line 0.2 h ago (1515/1515 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3707327_short_667f4b4c86 | so_3707327_short_667f4b4c86 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_4168946_ff_49699 | so_4168946_ff_49699 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_4168946_tt_49699 | so_4168946_tt_49699 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_seam17_tiles_plan | tiles_seam17_tiles_plan | plan | 0.3 | last meaningful line 0.2 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-683340 | ot_s81sl_leaf__t6 | 6_report | 3.5 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1452457-27060 | 1452457 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-957041-6708 | 957041 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-1782033 | s2eco-dp_kv3_pc_v3 | route | 0.9 | last meaningful line 0.1 h ago (515/515 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-2680700 | s2eco-dp_ot_s81sl_leaf__t12 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3073482 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-2498154 | s2eco-dp_ot_s81sl_leaf__t69 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_305066_ff_75765 | so_305066_ff_75765 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (190/190 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_305066_tt_75765 | so_305066_tt_75765 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (190/190 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (3517/3517 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1026187-14614 | 1026187 | drt | 0.6 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1026851-23834 | 1026851 | drt | 0.6 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1055618-886 | 1055618 | drt | 0.6 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1055814-24985 | 1055814 | drt | 0.6 | last meaningful line 0.1 h ago (255/255 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1112330-18873 | 1112330 | drt | 0.6 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1112376-24423 | 1112376 | drt | 0.6 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1112992-2976 | 1112992 | drt | 0.6 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1113955-9006 | 1113955 | drt | 0.6 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1114306-11959 | 1114306 | drt | 0.6 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1247854-10529 | 1247854 | drt | 0.5 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1248584-15861 | 1248584 | drt | 0.5 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1249472-18352 | 1249472 | drt | 0.5 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1250121-12770 | 1250121 | drt | 0.5 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1251394-10270 | 1251394 | drt | 0.5 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1251952-14817 | 1251952 | drt | 0.5 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1326177-8825 | 1326177 | drt | 0.5 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1326629-23340 | 1326629 | drt | 0.5 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-135119-20685 | 135119 | trial | 1.0 | last meaningful line 0.0 h ago (742/742 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1392441-2817 | 1392441 | drt | 0.4 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1392950-6506 | 1392950 | drt | 0.4 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1393542-5015 | 1393542 | drt | 0.4 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-147368-30327 | 147368 | trial | 1.0 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-157565-19845 | 157565 | trial | 1.0 | last meaningful line 0.1 h ago (470/470 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1803672-11733 | 1803672 | drt | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-190055-20158 | 190055 | trial | 1.0 | last meaningful line 0.2 h ago (668/668 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-208655-17507 | 208655 | trial | 1.0 | last meaningful line 0.1 h ago (457/457 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-241742-3615 | 241742 | trial | 1.0 | last meaningful line 0.2 h ago (450/450 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-261343-23311 | 261343 | trial | 0.9 | last meaningful line 0.1 h ago (611/611 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-292614-5268 | 292614 | trial | 0.9 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-315086-21743 | 315086 | trial | 0.9 | last meaningful line 0.1 h ago (456/456 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-349042-9280 | 349042 | trial | 0.9 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-374174-8602 | 374174 | trial | 0.9 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-385971-23491 | 385971 | trial | 0.9 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-413436-24553 | 413436 | trial | 0.9 | last meaningful line 0.1 h ago (547/547 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-816588-32342 | 816588 | drt | 0.7 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-818434-13981 | 818434 | drt | 0.7 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-929597-26096 | 929597 | drt | 0.6 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-931034-30626 | 931034 | drt | 0.6 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1035783 | col_h9_r0_p1__t1 | 3_4_place_resized | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-840631 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-840508 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-869645 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-840046 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1068591-24426 | 1068591 | macros_only_18 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1075485-24733 | 1075485 | macros_only_0 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1083457-6182 | 1083457 | macros_only_19 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.2 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 25.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 25.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 16.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-3492299 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-260297 | col_h9_r0_p2__t1 | synth_odb_v | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3283031 | col_h9_r1__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 28.9 | last meaningful line 4.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 30.3 | last meaningful line 1.8 h ago (2934/2934 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 7.7 | last meaningful line 7.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.54 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 21.1 | last meaningful line 3.3 h ago (180/180 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3949000-11446 | 3949000 | drv | 0.2 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
