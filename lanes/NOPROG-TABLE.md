# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 11:32 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 5, 'YOUNG': 159, 'NO-DATA': 50, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 10}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 7.3 | last meaningful line 6.3 h ago (56/439 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 30.3 | repair_Violations best 3618 last 3640 rows 151 | before-window best 3618, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 41.1 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 91.0 | last meaningful line 74.8 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 74.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 7.4 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 3.4 | grt rounds 2 overflow 5:37961 -> 10:3534 | GRT-LABEL: DESIGN-FAIL: overflow 3534 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.8 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.8 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (70/82 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6570/6570 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (278/1287 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (9354/9354 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-route6-112381 | route6 | tt_setup_repair_grt | 1.5 | repair_Remaining best 39387 last 39387 rows 103 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-row3-1233202 | row3 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7378/7378 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | abstract_exact | 19.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | happy_volhard | happy_volhard | run | 0.2 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | keen_chaum | keen_chaum | run | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 2.6 | repair_Viol best 772 last 772 rows 125 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-1052607-4024 | 1052607 | repair-admission | 0.9 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1178236-5525 | 1178236 | retwarm-launch | 0.8 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1229742-3961 | 1229742 | 3_3_place_gp | 0.8 | overflow best 0.195 last 0.195 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | postcts_gate_FF | 0.8 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1230114-17417 | 1230114 | 3_3_place_gp | 0.8 | overflow best 0.195 last 0.195 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1965367-4841 | 1965367 | chk | 0.2 | last meaningful line 0.2 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 2.6 | last meaningful line 0.1 h ago (429/429 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 2.5 | last meaningful line 2.0 h ago (1317/2352 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-384777-27367 | 384777 | shorts | 1.3 |  | NO-DATA: empty log |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (1282/2293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 2.4 | last meaningful line 1.0 h ago (2330/3620 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | so_2125720_ff_79073 | so_2125720_ff_79073 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_2125720_tt_79073 | so_2125720_tt_79073 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | hat_gate_before_TT | 7.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_1_place_gp_skip_io | 2.6 | overflow best 0.7631 last 0.7631 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_1_place_gp_skip_io | 2.6 | overflow best 0.7523 last 0.7523 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 6.9 | last meaningful line 0.2 h ago (3054/3079 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 7.1 | drt_violations best 4 last 4 rows 51 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | pregrt_ff_hold | 2.8 | repair_TNS best 10240.2 last 10240.2 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 4.5 | repair_TNS best 69.699 last 69.699 rows 475 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 3_3_place_gp | 1.4 | overflow best 0.653 last 0.653 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-1592964 | ot_s81sl_leaf__t26 | 3_3_place_gp | 1.4 | overflow best 0.4776 last 0.4776 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3261823 | ot_s81sl_leaf__t26 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7301 last 0.7326 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_1_grt | 6.7 | last meaningful line 0.3 h ago (1951/1979 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | hat_gate_before_TT | 7.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 7.9 | drt_violations best 258 last 391 rows 21 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (1518/1519 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | pregrt_ff_hold | 7.4 | repair_TNS best 32881.1 last 32881.1 rows 4839 | YOUNG: evidence 2.0 h < 2 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (8826/8826 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | elastic_poitras | elastic_poitras | run | 0.2 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 2.6 | repair_TNS best 26554.9 last 26554.9 rows 68 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-115442-9952 | 115442 | deck_pin | 2.7 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 2.6 | repair_TNS best 20004.4 last 20004.4 rows 6 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-2203810-24290 | 2203810 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2687691-24083 | 2687691 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2716904-24608 | 2716904 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955143-31412 | 2955143 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955277-31830 | 2955277 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955683-7270 | 2955683 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955986-29690 | 2955986 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3061067-30678 | 3061067 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 0.5 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 2.6 | last meaningful line 2.6 h ago (1/1 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-3213070-18352 | 3213070 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3214062-30856 | 3214062 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3318541-14059 | 3318541 | retfix-pre-grt | 0.3 | last meaningful line 0.1 h ago (155/181 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3384369-9430 | 3384369 | place-native-area | 0.3 | repair_Violations best 26998 last 26998 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | otc-3418370-1722 | 3418370 | merged_0 | 0.2 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3512119-901 | 3512119 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3528928-13122 | 3528928 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3611967-11983 | 3611967 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3612362-24159 | 3612362 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3613626-4568 | 3613626 | early_drc | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3614789-24768 | 3614789 | early_drc | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3615206-9963 | 3615206 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_3545843_ff_3976 | so_3545843_ff_3976 | sta | 0.1 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3545843_tt_3976 | so_3545843_tt_3976 | sta | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (33/33 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (1069/1069 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | hat_gate_before_TT | 8.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_5_place_dp | 2.9 | last meaningful line 0.8 h ago (32/32 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (32/32 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8554 last 0.8554 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kit-2185315 | kit | selrange | 2.6 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-native4p-4159229 | native4p | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | postcts_gate_TT | 8.2 | last meaningful line -0.0 h ago (38948/38948 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | postcts_gate_TT | 8.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 6.7 | drt_violations best 414112 last 414112 rows 3 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | hat_gate_after_TT | 6.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 5_1_grt | 7.7 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 7.7 | repair_TNS best 788492 last 788492 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 5_1_grt | 8.4 | last meaningful line 1.0 h ago (288/1299 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.5 | overflow best 0.3549 last 0.3549 rows 37 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.9605 last 0.9605 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 2.0 | repair_TNS best 8251.91 last 8251.91 rows 7 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | kvcore-lk_rt_ea2_-1778975 | kvcore-lk_rt_ea2_ | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (471/1570 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | kvcore-sk_rt_ec_-799696 | kvcore-sk_rt_ec_ | 5_1_grt | 1.6 | repair_Viol best 480 last 480 rows 199 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | kvpch-ss-425064 | kvpch-ss | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | kvpch-sysc-fin-151114 | kvpch-sysc-fin | 6_report | 0.3 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | musing_tu | musing_tu | run | 0.2 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 2.3 | repair_TNS best 1274.85 last 1274.85 rows 12 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1001860-792 | 1001860 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-170924-1812 | 170924 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 5_1_grt | 2.7 | last meaningful line 1.0 h ago (180/202 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 2.6 | last meaningful line 2.5 h ago (58/86 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 2.3 | last meaningful line 1.5 h ago (291/1308 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3789249-54 | 3789249 | whole50-grt | 0.6 | last meaningful line 0.2 h ago (155/211 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3790194-20803 | 3790194 | whole50-grt | 0.6 | last meaningful line 0.2 h ago (155/211 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | detail-launch | 0.4 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (232/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | codex-w-accepted | codex-w-accepted | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (3448/3522 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 49.6 | last meaningful line 5.2 h ago (1296/2342 lines) | YOUNG: evidence 5.6 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.8 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 8.9 | last meaningful line 4.0 h ago (1287/2323 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 8.9 | last meaningful line 1.0 h ago (1285/2304 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 8.9 | last meaningful line 1.2 h ago (1287/2322 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-3382821 | dsdv_slice_lepw_mus_LP__t2 | postcts_gate_TT | 0.7 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-676367 | slw_su_c | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9964 last 0.9964 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 2_3_floorplan_tapcell | 0.7 | last meaningful line -0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (584/584 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | last meaningful line -0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 2.5 | last meaningful line 0.1 h ago (1266/1266 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 15.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1582960-1527 | 1582960 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1598134-30346 | 1598134 | 3_3_place_gp | 1.4 | overflow best 0.8754 last 0.8784 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 2.1 | last meaningful line 0.2 h ago (287/287 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_5_place_dp | 2.4 | last meaningful line 0.2 h ago (98/98 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3559726-25886 | 3559726 | r4-delta-launch | 0.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-751526-29243 | 751526 | flat | 0.1 | last meaningful line -0.0 h ago (363/363 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-786058-11131 | 786058 | flat | 0.0 | last meaningful line -0.0 h ago (363/363 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 1.7 | last meaningful line 0.5 h ago (85/86 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (6579/6579 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (1162/1162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 8.9 | last meaningful line 3.0 h ago (1286/2332 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 8.9 | last meaningful line 1.5 h ago (1287/2317 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 2.9 | last meaningful line 1.0 h ago (280/1299 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | selrange | 2.5 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | selrange | 2.5 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 0.7 | last meaningful line 0.3 h ago (8868/8868 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-fast_route-3155014 | fast_route | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (499/499 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-2073593 | hd_lep0N_h | 3_4_place_resized | 0.8 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (7636/7636 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (8183/8183 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (8386/8386 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 4.5 | last meaningful line 0.5 h ago (273/1281 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (11248/11248 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.5 | overflow best 0.3248 last 0.3248 rows 36 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (9211/9211 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (9368/9368 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (284/284 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 3_3_place_gp | 1.6 | overflow best 0.4451 last 0.4451 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4175014 | slw_su_c | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.5 | repair_Viol best 4035 last 4035 rows 948 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.1 | overflow best 0.5975 last 0.5975 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 2.8 | last meaningful line 1.5 h ago (179/199 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2060320-18726 | 2060320 | job | 0.8 | last meaningful line 0.8 h ago (136/136 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3048837-9263 | 3048837 | fresh_sta | 0.2 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 1.6 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-611970-19633 | 611970 | launch | 1.6 | last meaningful line 0.1 h ago (311/311 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (292/1303 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 1.9 | last meaningful line 1.8 h ago (12/12 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 2.0 | repair_TNS best 48496.5 last 48496.5 rows 35 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (1493/1494 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 8.6 | last meaningful line 0.1 h ago (172/172 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | postcts_gate_TT | 8.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | abstract_exact | 28.8 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 1.4 | last meaningful line 0.4 h ago (11089/11089 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 2.1 | last meaningful line 0.4 h ago (11096/11096 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 2.0 | last meaningful line 0.8 h ago (10466/10466 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (10652/10652 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | exciting_yalow | exciting_yalow | 6_report | 1.0 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | hungry_lamport | hungry_lamport | 5_2_route | 1.9 | last meaningful line 0.1 h ago (251/252 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_2_route | 1.7 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | neighbor_start | 1.6 |  | NO-DATA: empty log |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 1.6 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-2169940-15136 | 2169940 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | standalone_driver | 0.9 |  | NO-DATA: empty log |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 2.7 | repair_Violations best 1.92464e+06 last 1.92464e+06 rows 27 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 2.7 | repair_Violations best 1.85286e+06 last 1.85286e+06 rows 25 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 2.7 | repair_Violations best 922197 last 922197 rows 29 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 2.7 | repair_Violations best 982989 last 982989 rows 31 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 2.1 | last meaningful line 1.5 h ago (290/1305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_2_route | 4.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 2.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_2_route | 3.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | postcts_gate_FF | 3.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 3.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 16.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 8.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 5_1_grt | 8.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_2_route | 8.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 4.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_2_route | 4.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 4.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 6.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 6.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 5.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 5.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 8.5 | drt_violations best 345 last 519 rows 21 | before-window best 69159, window best 345 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | pregrt_ff_hold | 4.6 | repair_Violations best 0 last 0 rows 26 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-native5-812398 | native5 | 5_1_grt | 1.6 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 2.3 | repair_TNS best 6506.69 last 6506.69 rows 1082 | before-window best 90548.8, window best 6506.69 | PROGRESS: repair_TNS improved 92.8 % in window |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 8.7 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 4_1_cts | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-2481737-31338 | 2481737 | alignhold-grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
