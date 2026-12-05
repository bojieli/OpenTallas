# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 7, 'YOUNG': 146, 'NO-DATA': 47, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 13}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 7.6 | last meaningful line 6.5 h ago (56/440 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 30.5 | repair_Violations best 3618 last 3640 rows 151 | before-window best 3618, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 41.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 91.2 | last meaningful line 75.0 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 75.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 7.6 | grt rounds 1 overflow 5:79583 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 3.6 | grt rounds 2 overflow 5:37961 -> 10:3534 | GRT-LABEL: DESIGN-FAIL: overflow 3534 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 4.8 | grt rounds 2 overflow 5:8109 -> 10:5685 | GRT-LABEL: DESIGN-FAIL: overflow 5685 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 3.2 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 2.6 | last meaningful line 0.8 h ago (70/86 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (6797/6797 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (1312/1758 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (9390/9390 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-route6-112381 | route6 | hat_gate_before_TT | 1.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-row3-1233202 | row3 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7436/7436 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | abstract_exact | 20.2 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 5.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | happy_volhard | happy_volhard | run | 0.4 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 2.8 | repair_Viol best 772 last 772 rows 144 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-1052607-4024 | 1052607 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1229742-3961 | 1229742 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | postcts_gate_FF | 1.1 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1230114-17417 | 1230114 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1965367-4841 | 1965367 | chk | 0.5 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2250845-14366 | 2250845 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 2.9 | last meaningful line 0.1 h ago (431/431 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2515314-14375 | 2515314 | witness_parent | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 2.7 | last meaningful line 2.2 h ago (1317/2356 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 1.4 | last meaningful line 0.7 h ago (1282/2295 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 2.7 | repair_TNS best 2027.14 last 2027.14 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | so_2125720_ff_79073 | so_2125720_ff_79073 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_2125720_tt_79073 | so_2125720_tt_79073 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | hat_gate_before_FF | 7.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_1_place_gp_skip_io | 2.8 | overflow best 0.182 last 0.1972 rows 47 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_1_place_gp_skip_io | 2.8 | overflow best 0.1735 last 0.1735 rows 48 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 7.2 | last meaningful line 0.1 h ago (3054/3086 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_3_fillcell | 7.3 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | pregrt_ff_hold | 3.0 | repair_TNS best 970.839 last 970.839 rows 202 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 3_3_place_gp | 1.6 | overflow best 0.3667 last 0.3667 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_1_grt | 7.0 | last meaningful line 0.1 h ago (1951/1987 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | hat_gate_before_FF | 7.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (1574/1580 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (8927/8927 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 2.8 | repair_TNS best 23130.5 last 23130.5 rows 74 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-115442-9952 | 115442 | merged_3 | 3.0 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 2.9 | grt_hold_TNS best 15671.5 last 15671.5 rows 4 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-2203810-24290 | 2203810 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2716904-24608 | 2716904 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955143-31412 | 2955143 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955277-31830 | 2955277 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955683-7270 | 2955683 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955986-29690 | 2955986 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3061067-30678 | 3061067 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 0.8 | last meaningful line 0.2 h ago (196/196 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-3213070-18352 | 3213070 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3214062-30856 | 3214062 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3318541-14059 | 3318541 | retfix-pre-grt | 0.6 | last meaningful line 0.3 h ago (155/210 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3512119-901 | 3512119 | shorts | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3528928-13122 | 3528928 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3611967-11983 | 3611967 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3612362-24159 | 3612362 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3613626-4568 | 3613626 | clock | 0.3 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3186464_pg_80524 | so_3186464_pg_80524 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3759849_ff_12727 | so_3759849_ff_12727 | sta | 0.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3759849_tt_12727 | so_3759849_tt_12727 | sta | 0.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3858420_ff_48686 | so_3858420_ff_48686 | sta | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3858420_tt_48686 | so_3858420_tt_48686 | sta | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_5_place_dp | 3.0 | last meaningful line 0.8 h ago (33/33 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (7086/7086 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 8.6 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_5_place_dp | 3.1 | last meaningful line 1.0 h ago (32/32 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (32/32 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.7941 last 0.7941 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 3_1_place_gp_skip_io | 2.9 | overflow best 0.8394 last 0.8703 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-native4p-4159229 | native4p | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | tt_setup_repair_grt | 1.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1454500 | ot_s81_bftile__t1 | 3_3_place_gp | 0.1 | overflow best 0.6077 last 0.6232 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | postcts_gate_FF | 8.5 | last meaningful line -0.0 h ago (1982/1982 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | postcts_gate_TT | 8.5 | last meaningful line 0.0 h ago (45834/45834 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | postcts_gate_FF | 6.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 5_1_grt | 8.0 | last meaningful line 0.2 h ago (300/1304 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 8.0 | repair_TNS best 788492 last 788492 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.7 | overflow best 0.3255 last 0.3255 rows 46 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.8567 last 0.8567 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 2.2 | repair_TNS best 7260.88 last 7260.88 rows 9 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | headpdn-sta-1813851-FF | headpdn-sta-1813851-FF | FF | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-lk_rt_ea2_-1778975 | kvcore-lk_rt_ea2_ | 5_1_grt | 1.5 | repair_Viol best 1523 last 1523 rows 30 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | kvpch-ss-425064 | kvpch-ss | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | kvpch-sysc-fin-151114 | kvpch-sysc-fin | generate_abstract | 0.6 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 2.5 | repair_TNS best 591.526 last 591.526 rows 17 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-1189955-3654 | 1189955 | route | 0.2 | last meaningful line 0.0 h ago (1263/1263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 5_1_grt | 2.9 | last meaningful line 1.3 h ago (180/202 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 2.9 | last meaningful line 2.8 h ago (58/87 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 2.5 | last meaningful line 1.8 h ago (291/1310 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3789249-54 | 3789249 | whole50-grt | 0.8 | last meaningful line 0.4 h ago (155/211 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3790194-20803 | 3790194 | whole50-grt | 0.8 | last meaningful line 0.4 h ago (155/211 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | 5_2_route | 0.6 | drt_violations best 22853 last 22853 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | otc-544613-10690 | 544613 | detail-launch | 0.5 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-accepted-3944260 | accepted | tt_setup_repair_grt | 0.2 | repair_Violations best 92 last 92 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 49.9 | last meaningful line 5.5 h ago (1296/2342 lines) | YOUNG: evidence 5.8 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.1 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 9.1 | last meaningful line 4.3 h ago (1287/2324 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 72316.3 last 72316.3 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 9.1 | last meaningful line 1.3 h ago (1285/2307 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 8.6 | last meaningful line 0.2 h ago (1276/1277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (70/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-676367 | slw_su_c | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9717 last 0.9758 rows 19 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9775 last 0.9828 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.0 | overflow best 0.8207 last 0.8207 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 2.8 | last meaningful line 0.4 h ago (1266/1266 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 15.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1582960-1527 | 1582960 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1598134-30346 | 1598134 | 3_3_place_gp | 1.6 | overflow best 0.637 last 0.637 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 2.3 | last meaningful line 0.2 h ago (289/289 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_5_place_dp | 2.7 | last meaningful line 0.3 h ago (98/98 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3559726-25886 | 3559726 | hydrate-launch | 0.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 1.9 | last meaningful line 0.5 h ago (87/88 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6694/6694 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (1165/1165 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 9.2 | last meaningful line 3.3 h ago (1286/2333 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 9.2 | last meaningful line 1.7 h ago (1287/2320 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | port_bind | 2.7 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | selrange | 2.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 1.3 h ago (134/134 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (9281/9281 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-fast_route-3155014 | fast_route | 4_1_cts | 0.3 | repair_Viol best 161 last 161 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (541/541 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (7798/7798 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (8218/8218 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (8611/8611 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 4.7 | last meaningful line 0.7 h ago (273/1283 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 4.3 | last meaningful line 0.5 h ago (11248/11248 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (9253/9253 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (9413/9413 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8 last 0.8 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 3_3_place_gp | 1.8 | overflow best 0.1957 last 0.1957 rows 43 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.3 | overflow best 0.3101 last 0.3101 rows 47 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 3.1 | last meaningful line 1.8 h ago (179/199 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 1.8 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-611970-19633 | 611970 | 5_2_route | 1.8 | drt_violations best 6190 last 6190 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (292/1305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 2.1 | last meaningful line 2.0 h ago (12/12 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 2.2 | repair_TNS best 44280.7 last 44280.7 rows 41 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (1687/1687 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | postcts_gate_TT | 8.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | abstract_exact | 29.0 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 1.6 | last meaningful line 0.7 h ago (11089/11089 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 2.3 | last meaningful line 0.7 h ago (11096/11096 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 2.3 | last meaningful line 1.0 h ago (10466/10466 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (10939/10939 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | exciting_yalow | exciting_yalow | 6_report | 1.2 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | hungry_lamport | hungry_lamport | 5_2_route | 2.1 | drt_violations best 8991 last 8991 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | neighbor_start | 1.8 |  | NO-DATA: empty log |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 1.8 | last meaningful line 0.5 h ago (1290/1291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-2169940-15136 | 2169940 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 1.1 | last meaningful line 0.3 h ago (192/192 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-2898249-17683 | 2898249 | fresh | 0.2 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2910747-8770 | 2910747 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2911411-4000 | 2911411 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 2.9 | repair_Violations best 1.88929e+06 last 1.88929e+06 rows 28 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 2.9 | repair_Violations best 1.81774e+06 last 1.81774e+06 rows 26 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 2.9 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 2.9 | repair_Violations best 886203 last 886203 rows 31 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 2.9 | repair_Violations best 942850 last 942850 rows 33 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 2.3 | last meaningful line 1.7 h ago (290/1307 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | route | 2.2 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_2_route | 4.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | tt_setup_measure_grt | 2.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_2_route | 4.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | postcts_gate_FF | 4.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 3.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 16.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 3.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 8.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 5_1_grt | 8.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_2_route | 8.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 5.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 5.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 5.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_2_route | 4.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 6.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 6.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 6.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 6.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 6.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 6.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 5.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 4.7 | repair_TNS best 0 last 0 rows 554 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 8.8 | drt_violations best 345 last 519 rows 21 | before-window best 69159, window best 345 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 8.2 | drt_violations best 258 last 391 rows 21 | before-window best 71054, window best 258 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | pregrt_ff_hold | 7.6 | last meaningful line 0.0 h ago (5292/5292 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 7.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 6.9 | drt_violations best 414112 last 414112 rows 3 | before-window best 698685, window best 414112 | PROGRESS: drt_violations improved 40.7 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 9.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 2.5 | repair_TNS best 6506.69 last 6506.69 rows 1217 | before-window best 54788.5, window best 6506.69 | PROGRESS: repair_TNS improved 88.1 % in window |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 8.9 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 4_1_cts | 3.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-2481737-31338 | 2481737 | alignhold-grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 8.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
