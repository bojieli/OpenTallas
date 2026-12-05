# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 11:06 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 7, 'YOUNG': 155, 'NO-DATA': 51, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 9}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 29.8 | repair_Violations best 3618 last 3640 rows 151 | before-window best 4038, window best 3618 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 40.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 90.5 | last meaningful line 74.5 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 74.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 6.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 2.9 | grt rounds 2 overflow 5:37961 -> 10:3534 | GRT-LABEL: DESIGN-FAIL: overflow 3534 at round 10 > 1000 |  |
| epyc10 | dpkit-route6-112381 | route6 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:25148 -> 10:18264 | GRT-LABEL: DESIGN-FAIL: overflow 18264 at round 10 > 1000 |  |
| epyc7 | dpkit-native3b-2741579 | native3b | 5_1_grt | 1.9 | grt rounds 2 overflow 5:5774 -> 10:1590 | GRT-LABEL: DESIGN-FAIL: overflow 1590 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:160076 -> 10:18839 | GRT-LABEL: DESIGN-FAIL: overflow 18839 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.3 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.3 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc10 | confident_cohen | confident_cohen | run | 0.3 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 1.9 | last meaningful line 0.0 h ago (70/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (6125/6125 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | generate_abstract | 14.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | pregrt_ff_hold | 2.1 | last meaningful line 0.0 h ago (1146/1146 lines) | YOUNG: evidence 0.5 h < 2.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 6.8 | last meaningful line 5.8 h ago (56/438 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t74-1324663 | ot_s81sl_leaf__t74 | tt_setup_repair_grt | 0.2 | repair_Violations best 1282 last 1282 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (9310/9310 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-row3-1233202 | row3 | 4_1_cts | 0.3 | repair_Viol best 250 last 250 rows 542 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | abstract_exact | 19.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 2.1 | repair_Viol best 772 last 772 rows 81 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1052607-4024 | 1052607 | repair-admission | 0.4 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1178236-5525 | 1178236 | nativefix2-pre-grt | 0.3 | last meaningful line 0.2 h ago (46/84 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1229742-3961 | 1229742 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.1857 last 0.1857 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | tt_setup_repair_grt | 0.3 | repair_Violations best 1054 last 1054 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-1230114-17417 | 1230114 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.1857 last 0.1857 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | otc-1238336-5752 | 1238336 | short | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1277397-4515 | 1277397 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 2.1 | last meaningful line 0.2 h ago (383/383 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 2.0 | last meaningful line 1.5 h ago (1317/2346 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-2958243-4147 | 2958243 | admission | 1.9 | last meaningful line 0.2 h ago (383/383 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-384777-27367 | 384777 | merged_0 | 0.8 | last meaningful line -0.0 h ago (1208/1208 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 1.9 | repair_Remaining best 198862 last 198862 rows 98 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | quirky_montalcini | quirky_montalcini | run | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 6.4 | repair_TNS best 0.225 last 0.225 rows 11 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 6.6 | drt_violations best 4 last 4 rows 51 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 4.0 | repair_TNS best 1188.01 last 1188.01 rows 307 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.61 last 0.61 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-1592964 | ot_s81sl_leaf__t26 | 3_2_place_iop | 0.9 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (1891/1908 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | tt_setup_repair_grt | 7.0 | last meaningful line 0.1 h ago (1592/1592 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 8.0 | drt_violations best 345 last 519 rows 20 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 7.4 | drt_violations best 258 last 392 rows 20 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | pregrt_ff_hold | 6.9 | repair_TNS best 182909 last 182909 rows 1965 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | pregrt_ff_hold | 4.1 | repair_TNS best 8308.98 last 8308.98 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (8784/8784 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | abstract_exact | 6.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 2.1 | repair_TNS best 35061.1 last 35061.1 rows 54 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1153666-12536 | 1153666 | route | 1.0 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-115442-9952 | 115442 | macros_only.clip | 2.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 2.1 | repair_TNS best 27480.3 last 27480.3 rows 3 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2203810-24290 | 2203810 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2361685-5326 | 2361685 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2687691-24083 | 2687691 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2716904-24608 | 2716904 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2778727-19751 | 2778727 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2905575-31309 | 2905575 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-2955143-31412 | 2955143 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955277-31830 | 2955277 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955683-7270 | 2955683 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955986-29690 | 2955986 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3056033-14535 | 3056033 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3061067-30678 | 3061067 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (33/33 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (3560/3560 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_5_place_dp | 2.4 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | selrange | 2.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kit-2185315 | kit | selrange | 2.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-native4-4055830 | native4 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (263/1267 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | 5_1_grt | 1.1 | last meaningful line -0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | tt_setup_repair_grt | 6.8 | last meaningful line 0.0 h ago (428/428 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | hat_gate_after_TT | 7.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 7.7 | last meaningful line 0.0 h ago (1848/1848 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 6.2 | drt_violations best 451611 last 451611 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 5.9 | last meaningful line 1.5 h ago (284/1303 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (1320/1882 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.4 | last meaningful line 1.0 h ago (141/141 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 7.2 | repair_TNS best 788492 last 788492 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.1 | repair_TNS best 900005 last 900005 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 5_1_grt | 8.0 | last meaningful line 0.7 h ago (287/1297 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 5_1_grt | 7.9 | last meaningful line 0.5 h ago (288/1296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.0 | overflow best 0.6365 last 0.6365 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.4 | repair_Viol best 4035 last 4035 rows 1386 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 1.5 | repair_TNS best 12933.3 last 12933.3 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | kvcore-kit_-2281596 | kvcore-kit_ | 5_1_grt | 2.1 | repair_Viol best 786 last 786 rows 133 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvcore-lk_rt_ea2_-1778975 | kvcore-lk_rt_ea2_ | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (177/223 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | kvcore-sk_rt_ec_-799696 | kvcore-sk_rt_ec_ | 5_1_grt | 1.1 | repair_Remaining best 36 last 36 rows 53 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 1.8 | repair_TNS best 3577.9 last 3577.9 rows 4 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 5.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 5_1_grt | 2.2 | last meaningful line 0.5 h ago (180/202 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2213916-31278 | 2213916 | route | 2.1 | last meaningful line 2.0 h ago (58/107 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 2.1 | last meaningful line 2.0 h ago (58/83 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-2769766-435 | 2769766 | 6_report | 0.4 | last meaningful line -0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 1.8 | last meaningful line 1.0 h ago (291/1306 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3785715-9073 | 3785715 | physical | 1.5 | last meaningful line 0.0 h ago (1231/1231 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3789249-54 | 3789249 | combined-grt | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3790194-20803 | 3790194 | combined-grt | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3791209-10954 | 3791209 | eq | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3792958-6693 | 3792958 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3833719_pg_74128 | so_3833719_pg_74128 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | codex-w-accepted | codex-w-accepted | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (2326/3401 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 49.1 | last meaningful line 4.7 h ago (1296/2340 lines) | YOUNG: evidence 5.1 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 8.4 | last meaningful line 3.5 h ago (1287/2321 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 8.4 | last meaningful line 0.5 h ago (1285/2295 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 8.4 | last meaningful line 0.7 h ago (1287/2306 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | last meaningful line -0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.0 h ago (1146/1146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (867/867 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-3382821 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair_grt | 0.2 | last meaningful line 0.0 h ago (1553/1553 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4081833 | slw_su_c | postcts_gate_FF | 1.6 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-676367 | slw_su_c | 3_3_place_gp | 1.2 | overflow best 0.2653 last 0.2675 rows 33 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.4 | repair_Viol best 4084 last 4084 rows 59 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.2 | overflow best 0.1972 last 0.1972 rows 42 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.9112 last 0.93 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 2.0 | last meaningful line 0.1 h ago (1264/1264 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 15.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1582960-1527 | 1582960 | 3_3_place_gp | 0.9 | overflow best 0.401 last 0.401 rows 35 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | otc-1598134-30346 | 1598134 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.7709 last 0.7709 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-1626309-31989 | 1626309 | probe | 0.8 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 1.6 | last meaningful line 0.2 h ago (285/285 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3407356-2910 | 3407356 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3559726-25886 | 3559726 | hydrate-launch | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 1.8 | repair_TNS best 6506.69 last 6506.69 rows 806 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 1.2 | last meaningful line 0.3 h ago (83/84 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | ap-ageom-kw-sle-su-l1--cl5ea486db-dump-2613091 | sle-su-l1--cl5ea486db-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 4_2_tapbal_grt | 1.9 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (1091/1091 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | postcts_gate_FF | 1.2 | last meaningful line 0.0 h ago (1293/1293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 8.4 | last meaningful line 2.5 h ago (1286/2327 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 8.4 | last meaningful line 1.0 h ago (1287/2308 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 2.4 | last meaningful line 0.5 h ago (280/1293 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | selrange | 2.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | selrange | 2.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-2073593 | hd_lep0N_h | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (7598/7598 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (8139/8139 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (8182/8182 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (200/213 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (11194/11194 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.0 | last meaningful line 0.5 h ago (141/141 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.0 | overflow best 0.2932 last 0.2932 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (9080/9080 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (9235/9236 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 2_1_floorplan | 0.2 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 8.3 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 3_3_place_gp | 1.1 | last meaningful line -0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4175014 | slw_su_c | 3_3_place_gp | 1.4 | overflow best 0.1937 last 0.1937 rows 43 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.6 | overflow best 0.8394 last 0.8473 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 2.3 | last meaningful line 1.0 h ago (179/199 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2060320-18726 | 2060320 | job | 0.3 | last meaningful line 0.3 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2069791-13829 | 2069791 | bind_stage | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2611034-30113 | 2611034 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2618285-19905 | 2618285 | fresh_sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 1.1 | last meaningful line 0.7 h ago (142/142 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-611970-19633 | 611970 | launch | 1.1 | last meaningful line 0.1 h ago (299/299 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (292/296 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 1.4 | last meaningful line 1.3 h ago (12/12 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 1.6 | repair_TNS best 55883.5 last 55883.5 rows 25 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | generate_abstract | 28.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 1.0 | last meaningful line 0.2 h ago (11089/11089 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (11096/11096 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.6 | last meaningful line 0.4 h ago (10466/10466 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.5 | repair_Viol best 48275 last 48275 rows 86 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | exciting_yalow | exciting_yalow | 5_2_route | 0.5 | drt_violations best 2568 last 2568 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | hungry_lamport | hungry_lamport | 5_2_route | 1.4 | last meaningful line 0.0 h ago (235/236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_1_grt | 1.3 | repair_TNS best 591.861 last 591.861 rows 4 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | neighbor_start | 1.1 |  | NO-DATA: empty log |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 1.1 | last meaningful line 0.3 h ago (1286/1287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-2169940-15136 | 2169940 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 0.4 | last meaningful line 0.2 h ago (188/188 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2524117-13845 | 2524117 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 2.3 | repair_Violations best 2.05472e+06 last 2.05472e+06 rows 24 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 2.3 | repair_Violations best 1.93233e+06 last 1.93233e+06 rows 23 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-3195884-19740 | 3195884 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 2.2 | repair_Violations best 1.00736e+06 last 1.00736e+06 rows 25 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 2.2 | repair_Violations best 1.07444e+06 last 1.07444e+06 rows 27 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 1.7 | last meaningful line 1.1 h ago (290/1303 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | postcts_gate_TT | 3.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 2.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 3.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 15.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 7.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 7.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_2_route | 7.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 4.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | postcts_gate_FF | 4.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | tt_setup_repair_grt | 3.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 5.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 5.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 5.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 4.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | tt_setup_repair_grt | 6.9 | repair_Violations best 0 last 0 rows 55 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 2.3 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 7.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | eco2-eco1-194255 | eco2-eco1 | eco2 | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 8.2 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | otc-2481737-31338 | 2481737 | alignhold-grt | 0.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | hat_gate_after_TT | 8.1 | last meaningful line 0.3 h ago (36/36 lines) | PROGRESS: log still growing |  |
