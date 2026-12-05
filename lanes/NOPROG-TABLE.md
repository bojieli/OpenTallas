# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 5, 'YOUNG': 148, 'NO-DATA': 53, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 13}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 28.0 | repair_Violations best 3618 last 3640 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 38.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 88.7 | last meaningful line 73.0 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 73.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:47057 -> 10:46786 | GRT-LABEL: DESIGN-FAIL: overflow 46786 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-492008 | ot_s81sl_leaf__t75 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:118285 -> 10:51682 | GRT-LABEL: DESIGN-FAIL: overflow 51682 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 2_1_floorplan | 0.1 | repair_Viol best 3559 last 3559 rows 488 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4558/4558 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 5.1 | last meaningful line 4.0 h ago (56/434 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7887/7887 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1485554 | kit | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7887/7887 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_bfwing__t1-2049261 | ot_s81_bfwing__t1 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-ot_s81_bfwing__t1-2049516 | ot_s81_bfwing__t1 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-reclock833-2220764 | reclock833 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7367/7367 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-reclock833-2221483 | reclock833 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3804/3804 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-route6-2566439 | route6 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-route6-2583275 | route6 | tt_setup_repair | 0.3 | repair_TNS best 180998 last 180998 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1-2531450 | eco2-eco1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 3_3_place_gp | 0.3 | overflow best 0.2023 last 0.2023 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | np-2571190 | np | - | 13.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1650281-13841 | 1650281 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1812015-12392 | 1812015 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2389903-30813 | 2389903 | admission | 0.4 | last meaningful line 0.2 h ago (249/249 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 0.4 | last meaningful line 0.1 h ago (367/367 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2432842-18915 | 2432842 | run | 0.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1197/1197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2857456-1695 | 2857456 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2858376-8287 | 2858376 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-2958243-4147 | 2958243 | admission | 0.1 | last meaningful line 0.1 h ago (367/367 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2985004-19602 | 2985004 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2987807-1074 | 2987807 | openroad | 0.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2987900-15935 | 2987900 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3052861-6026 | 3052861 | run | 0.1 | last meaningful line 0.0 h ago (67/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3104772-11524 | 3104772 | run | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | p3ovf-v2 | p3ovf-v2 | 5_1_grt | 0.2 | last meaningful line 0.1 h ago (1167/1167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1299967_pg_31199 | so_1299967_pg_31199 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 1_1_yosys_canonicalize | 0.1 | last meaningful line -0.0 h ago (326/326 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 4.4 | repair_TNS best 4064.94 last 4064.94 rows 9 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 4.6 | drt_violations best 87799 last 87799 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 4_1_cts | 2.0 | last meaningful line 0.3 h ago (11619/11619 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3432761 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.0 | overflow best 0.3064 last 0.354 rows 256 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 6.0 | drt_violations best 465 last 465 rows 16 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 5.4 | drt_violations best 452 last 452 rows 14 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_2_route | 4.1 | drt_violations best 31595 last 31595 rows 2 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | hat_gate_before_FF | 5.5 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | tt_setup_repair | 4.9 | repair_TNS best 18515.3 last 18515.3 rows 3797 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (10186/10186 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | 6_report | 4.9 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-eco1-194255 | eco2-eco1 | eco2 | 0.1 | last meaningful line 0.1 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 3_3_place_gp | 0.1 | overflow best 0.4013 last 0.4099 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | otc-115442-9952 | 115442 | parent | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-136689-29524 | 136689 | fresh | 0.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-18063-19850 | 18063 | macros_only_0 | 0.3 | last meaningful line 0.0 h ago (1326/1326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-199223-5280 | 199223 | job | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (1161/1161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-306220-9559 | 306220 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-321648-1363 | 321648 | w0 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-352087-12907 | 352087 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3666666-9363 | 3666666 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-3759915-8697 | 3759915 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3882779-32609 | 3882779 | openroad | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-396189-25101 | 396189 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3996061-21881 | 3996061 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-4030423-12050 | 4030423 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-45240-20268 | 45240 | run | 0.3 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ppr-otc-3632458-16302-77277 | ppr-otc-3632458-16302 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-arm-1822108 | arm | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 6.1 | last meaningful line 0.8 h ago (1284/2305 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9632 last 0.9632 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_1_place_gp_skip_io | 0.6 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-native3b-2741579 | native3b | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | tt_setup_repair_grt | 6.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 4.4 | drt_violations best 451611 last 451611 rows 2 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1877/1878 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.5 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 4_1_cts | 5.5 | last meaningful line 0.1 h ago (10649/10649 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.6 | repair_TNS best 1.07969e+06 last 1.07969e+06 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (11238/11238 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.2 | repair_Violations best 4 last 4 rows 17 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.2 | repair_TNS best 1.03444e+06 last 1.03444e+06 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 5_1_grt | 7.1 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | drcinteg-r17 | drcinteg-r17 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | drcinteg-r23 | drcinteg-r23 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | headpdn-die-pdn | headpdn-die-pdn | pdn | 0.4 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvcore-kit_-2281596 | kvcore-kit_ | 4_1_cts | 0.3 | repair_Viol best 1330 last 1330 rows 269 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-west_d1b_-1568747 | kvcore-west_d1b_ | 5_2_route | 0.6 | last meaningful line 0.0 h ago (218/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-west_fourc_-2114399 | kvcore-west_fourc_ | 3_3_place_gp | 0.4 | overflow best 0.1446 last 0.4808 rows 179 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1857099-6888 | 1857099 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1857100-30906 | 1857100 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1857101-13985 | 1857101 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 3_3_place_gp | 0.4 | overflow best 0.3063 last 0.4587 rows 59 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | otc-2213916-31278 | 2213916 | route | 0.4 | last meaningful line 0.3 h ago (58/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 0.4 | last meaningful line 0.3 h ago (58/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2221914-21901 | 2221914 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2357938-21114 | 2357938 | 3_3_place_gp | 0.3 | overflow best 0.1536 last 0.1536 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | otc-2369533-27833 | 2369533 | 3_3_place_gp | 0.3 | overflow best 0.2998 last 0.622 rows 107 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | otc-2551396-14439 | 2551396 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2565605-20534 | 2565605 | 3_3_place_gp | 0.2 | overflow best 0.1232 last 0.1232 rows 58 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-2652985-1171 | 2652985 | offsetlaunch | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2765654-20399 | 2765654 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2888998-2676 | 2888998 | offsetlaunch | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2926371-12378 | 2926371 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2983285-9245 | 2983285 | offsetlaunch | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc7 | pvcong-ndrA2 | pvcong-ndrA2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | codex-w-tapreplay | codex-w-tapreplay | 4_2_tapbal_grt | 0.4 | last meaningful line 0.3 h ago (72/88 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | codex-w-targeted | codex-w-targeted | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 47.4 | last meaningful line 3.0 h ago (1296/2334 lines) | YOUNG: evidence 3.3 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 78063.8 last 78063.8 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 6.6 | last meaningful line 1.8 h ago (1287/2312 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (782/782 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (3475/3507 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3184476 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4469 last 0.4469 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-2769870 | ot_s81_bfwing__t1 | 5_2_route | 0.4 | drt_violations best 18 last 18 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81_bfwing__t1-2939627 | ot_s81_bfwing__t1 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (1229/1230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8994 last 0.8994 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | drcabort-control-3156761 | drcabort-control | route | 0.3 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 0.3 | last meaningful line 0.1 h ago (1123/1123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | drcabort-router-3155844 | drcabort-router | route | 0.3 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | drcinteg-r27 | drcinteg-r27 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 13.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-2655772-11793 | 2655772 | check | 0.4 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2662577-27473 | 2662577 | macros_only_3 | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2724918-32069 | 2724918 | probe | 0.4 | last meaningful line 0.3 h ago (45/54 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2759175-9619 | 2759175 | probe | 0.4 | last meaningful line 0.3 h ago (52/57 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2781949-10778 | 2781949 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3104734-681 | 3104734 | probe | 0.3 | last meaningful line 0.1 h ago (52/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3105140-21386 | 3105140 | probe | 0.3 | last meaningful line 0.0 h ago (54/57 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3115676-29507 | 3115676 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-3352122-8972 | 3352122 | 3_3_place_gp | 0.2 | overflow best 0.3272 last 0.339 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3467341-17045 | 3467341 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3676675-27087 | 3676675 | repair | 0.0 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3702267-14907 | 3702267 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3703022-13223 | 3703022 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3707613-13087 | 3707613 | grt | 0.0 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 0.0 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | otc-3780136-10002 | 3780136 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3780254-3633 | 3780254 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3790582-12755 | 3790582 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2654956_pg_0522ab7c7f | so_2654956_pg_0522ab7c7f | pg_check | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_3787518_ff_35141 | so_3787518_ff_35141 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3787518_tt_35141 | so_3787518_tt_35141 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 6.7 | last meaningful line 0.8 h ago (1286/2305 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 6.7 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | tt_setup_repair | 0.7 | repair_Violations best 346 last 346 rows 114 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3361789 | hd_lep0N | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6844 last 0.7229 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-3466746 | hd_lep0N_h | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 0.5 | repair_Viol best 536 last 536 rows 396 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 0.5 | repair_Viol best 534 last 534 rows 228 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 0.5 | repair_Viol best 534 last 534 rows 401 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (10247/10247 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bfwing__t1-2642717 | ot_s81_bfwing__t1 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1256263 | ot_s81sl_leaf__t75 | 5_1_grt | 6.4 | last meaningful line 0.8 h ago (286/1296 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 6.4 | repair_Remaining best 382167 last 382167 rows 74 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8932 last 0.8932 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | postcts_gate_FF | 6.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 3_3_place_gp | 0.6 | overflow best 0.3082 last 0.3491 rows 88 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2936493-9763 | 2936493 | job | 0.4 | last meaningful line 0.3 h ago (79/88 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3253703-19209 | 3253703 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-104555-4677 | 104555 | 3_5_place_dp | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-12941-13117 | 12941 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-180152-32583 | 180152 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2730715-29061 | 2730715 | - | 5.9 |  | NO-DATA: no log found |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 0.4 | repair_Violations best 2.76593e+06 last 2.76593e+06 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 0.4 | repair_Violations best 2.60081e+06 last 2.60081e+06 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | otc-3195884-19740 | 3195884 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 0.4 | repair_Violations best 3.59867e+06 last 3.59867e+06 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 0.4 | repair_Violations best 1.95509e+06 last 1.95509e+06 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | otc-3373718-6003 | 3373718 | 3_5_place_dp | 0.4 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3373722-32266 | 3373722 | 3_5_place_dp | 0.4 | last meaningful line 0.2 h ago (135/135 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3556201-18054 | 3556201 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-4053866-5714 | 4053866 | 4_2_tapbal_replayC | 0.1 | last meaningful line 0.1 h ago (73/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-4188686-16193 | 4188686 | route | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-4190485-5987 | 4190485 | route | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc13 | eco2-eco-97085 | eco2-eco | - | 0.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc7 | dpkit-KIT-2378735 | KIT | pregrt_ff_hold | 0.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 1.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 1.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 1.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 14.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 1.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_1_grt | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 2.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 2.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 6.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 3.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 3.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 3.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 12.6 | drt_violations best 2 last 2 rows 51 | before-window best 189729, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | pregrt_ff_hold | 5.1 | repair_TNS best 0 last 0 rows 103 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 17.7 | drt_violations best 1 last 1 rows 51 | before-window best 210974, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 5.0 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 6.0 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | nervous_shockley | nervous_shockley | 4_1_cts | 0.0 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.6 | repair_Violations best 390 last 390 rows 27 | before-window best 217824, window best 390 | PROGRESS: repair_Violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.6 | repair_Violations best 449 last 449 rows 17 | before-window best 122079, window best 449 | PROGRESS: repair_Violations improved 99.6 % in window |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | pregrt_ff_hold | 2.2 | repair_TNS best 0 last 0 rows 42 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 26.3 | drt_violations best 19 last 19 rows 49 | before-window best 23, window best 19 | PROGRESS: drt_violations improved 17.4 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 6.3 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 88.6 | last meaningful line 1.2 h ago (1398/2123 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 26.5 | drt_violations best 5 last 5 rows 42 | before-window best 24264, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
