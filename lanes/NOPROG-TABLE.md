# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 136, 'NO-DATA': 49, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 11}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 8.1 | last meaningful line 7.0 h ago (56/441 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 31.0 | repair_Violations best 3618 last 3640 rows 151 | before-window best 3618, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 41.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | tt_setup_repair | 3.5 | last meaningful line 0.0 h ago (80/80 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -1598.23 ps (< -300, gate TT >= -42); job a | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 91.7 | last meaningful line 75.4 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 75.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 8.1 | grt rounds 1 overflow 5:79583 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 4.1 | grt rounds 2 overflow 5:37961 -> 10:3534 | GRT-LABEL: DESIGN-FAIL: overflow 3534 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 5.3 | grt rounds 2 overflow 5:8109 -> 10:5685 | GRT-LABEL: DESIGN-FAIL: overflow 5685 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:61919 -> 10:46101 | GRT-LABEL: DESIGN-FAIL: overflow 46101 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.6 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.6 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 3.7 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 5.2 | grt rounds 2 overflow 5:45684 -> 10:43946 | GRT-LABEL: DESIGN-FAIL: overflow 43946 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 3.1 | last meaningful line 1.3 h ago (70/107 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 4_2_tapbal_grt | 3.1 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (1846/1885 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 3.1 | last meaningful line 0.3 h ago (9443/9443 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-route6-112381 | route6 | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (264/1273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-row3-1233202 | row3 | tt_setup_repair | 1.6 | repair_TNS best 336784 last 336784 rows 121 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 5.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 3.3 | repair_Viol best 772 last 772 rows 191 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-1052607-4024 | 1052607 | repair-admission | 1.7 | last meaningful line 0.2 h ago (298/298 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-1229742-3961 | 1229742 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | postcts_gate_FF | 1.6 | last meaningful line 0.8 h ago (40/40 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-1965367-4841 | 1965367 | chk | 1.0 | last meaningful line 0.8 h ago (133/133 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2250845-14366 | 2250845 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | admission | 3.4 | last meaningful line 0.4 h ago (433/433 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 3.2 | last meaningful line 2.7 h ago (1317/2362 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 1.9 | last meaningful line 1.2 h ago (1282/2299 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | so_2125720_pg_79073 | so_2125720_pg_79073 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2557053_ff_41380 | so_2557053_ff_41380 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | so_2557053_tt_41380 | so_2557053_tt_41380 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-banked_route-4193641 | banked_route | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (525/525 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_3_place_gp | 3.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_3_place_gp | 3.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair_grt | 7.7 | repair_Remaining best 245750 last 245750 rows 158 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_3_fillcell | 7.8 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 3_5_place_dp | 2.1 | last meaningful line -0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | tt_setup_repair_grt | 7.5 | last meaningful line 0.1 h ago (1592/1592 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 8.8 | last meaningful line 0.5 h ago (1574/1603 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | tt_setup_repair | 3.5 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 3.3 | repair_TNS best 16117.4 last 16117.4 rows 88 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-138005-25829 | 138005 | retry-route | 0.1 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-148767-15235 | 148767 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-166703-23812 | 166703 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 3.4 | repair_TNS best 10480.9 last 10480.9 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-2203810-24290 | 2203810 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-251686-11357 | 251686 | merged.clip | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-270023-21625 | 270023 | tt | 0.0 | last meaningful line -0.0 h ago (262/262 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-272592-21980 | 272592 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-272605-6621 | 272605 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955143-31412 | 2955143 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955277-31830 | 2955277 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955683-7270 | 2955683 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2955986-29690 | 2955986 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3061067-30678 | 3061067 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 1.3 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 3.3 | last meaningful line 3.3 h ago (1/1 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-3213070-18352 | 3213070 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3214062-30856 | 3214062 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3318541-14059 | 3318541 | retfix-pre-grt | 1.1 | last meaningful line 0.8 h ago (155/212 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3528928-13122 | 3528928 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-4132474-31290 | 4132474 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-5546-15913 | 5546 | signoff | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_230213_ff_9730 | so_230213_ff_9730 | sta | 0.1 | last meaningful line 0.0 h ago (34923/34923 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_230213_tt_9730 | so_230213_tt_9730 | sta | 0.1 | last meaningful line 0.0 h ago (34914/34914 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_251920_ff_25255 | so_251920_ff_25255 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_251920_tt_25255 | so_251920_tt_25255 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_5_place_dp | 3.5 | last meaningful line 1.3 h ago (33/33 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7499/7499 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 9.1 | last meaningful line 0.3 h ago (1178/1178 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_5_place_dp | 3.6 | last meaningful line 1.5 h ago (32/32 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_5_place_dp | 3.6 | last meaningful line 1.3 h ago (32/32 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.4 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 3_3_place_gp | 3.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1705/1749 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 8.1 | last meaningful line 0.1 h ago (1788/1840 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_2_route | 9.0 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_2_route | 9.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | postcts_gate_FF | 7.4 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | 5_1_grt | 8.5 | last meaningful line 0.7 h ago (300/1310 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | 5_1_grt | 8.5 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | 5_1_grt | 7.3 | last meaningful line 0.3 h ago (286/1291 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.2 | overflow best 0.2991 last 0.2991 rows 75 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.7 | last meaningful line 0.1 h ago (657/657 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 2.7 | repair_TNS best 4335.19 last 4335.19 rows 16 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | kvcore-lk_rt_ea2_-1778975 | kvcore-lk_rt_ea2_ | 5_1_grt | 2.0 | repair_Viol best 1523 last 1523 rows 271 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 3.0 | repair_TNS best 32.011 last 32.011 rows 27 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 5_1_grt | 3.4 | last meaningful line 1.8 h ago (180/202 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 3.4 | last meaningful line 3.3 h ago (58/89 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-2239395-27710 | 2239395 | cor_g | 0.4 | last meaningful line 0.3 h ago (155/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2602978-26451 | 2602978 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2603192-27560 | 2603192 | 3_3_place_gp | 0.3 | overflow best 0.7462 last 0.7462 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-2832238-16760 | 2832238 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | 5_2_route | 1.1 | drt_violations best 22853 last 22853 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | 5_2_route | 1.0 | drt_violations best 20921 last 20921 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | so_2314834_ff_14987 | so_2314834_ff_14987 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | so_2314834_tt_14987 | so_2314834_tt_14987 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-accepted-3944260 | accepted | postcts_gate_FF | 0.7 | last meaningful line 0.0 h ago (41892/41892 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.6 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 9.6 | last meaningful line 4.8 h ago (1287/2326 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | tt_setup_repair | 3.4 | repair_TNS best 9762.72 last 9762.72 rows 235 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 9.6 | last meaningful line 1.8 h ago (1285/2313 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 9.6 | last meaningful line 0.5 h ago (2351/3586 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 9.1 | last meaningful line 0.7 h ago (1276/1277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.5 h ago (72/104 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1638016 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.4 | overflow best 0.4516 last 0.4592 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.2942 last 0.2942 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.4 | last meaningful line 0.2 h ago (98/98 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.5 | overflow best 0.6455 last 0.6455 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 3.3 | last meaningful line 0.2 h ago (1270/1270 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 16.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1598134-30346 | 1598134 | 3_4_place_resized | 2.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 2.8 | last meaningful line 0.6 h ago (289/289 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (98/98 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 2.4 | last meaningful line 0.5 h ago (89/90 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | tt_setup_repair | 3.2 | repair_TNS best 2575.14 last 2575.14 rows 190 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7114/7114 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (1297/1297 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 9.7 | last meaningful line 3.8 h ago (1286/2337 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 9.7 | last meaningful line 2.2 h ago (1287/2326 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 3.2 | last meaningful line -0.0 h ago (1239/1239 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.7429 last 0.7429 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 1_2_yosys | 3.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (9358/9358 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-fast_route-3155014 | fast_route | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (9277/9278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7137/7137 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (11254/11254 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (7338/7339 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 9.4 | last meaningful line 0.1 h ago (2178/2210 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (9297/9297 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9457/9457 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 9.6 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.4333 last 0.4333 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.8 | overflow best 0.3085 last 0.4192 rows 76 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 3.6 | repair_Remaining best 35639 last 35639 rows 17 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3841694-8990 | 3841694 | post_2003 | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | otc-3856380-26943 | 3856380 | merged-launch | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3879128-29760 | 3879128 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (237/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 2.3 | last meaningful line 0.8 h ago (153/153 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (292/1309 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 2.6 | last meaningful line 2.5 h ago (12/12 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 2.7 | repair_TNS best 36873.6 last 36873.6 rows 52 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_1_grt | 9.3 | last meaningful line 0.2 h ago (1316/2060 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | postcts_gate_TT | 9.3 | last meaningful line 0.0 h ago (2903/2903 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | abstract_exact | 29.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 2.1 | last meaningful line 1.2 h ago (11089/11089 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 2.8 | last meaningful line 1.2 h ago (11096/11096 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 2.8 | last meaningful line 1.5 h ago (10466/10466 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (11097/11097 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | hungry_lamport | hungry_lamport | 6_report | 2.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 2.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (246/247 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | neighbor_start | 2.3 |  | NO-DATA: empty log |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (1294/1295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | otc-2169940-15136 | 2169940 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 1.6 | last meaningful line 0.4 h ago (194/194 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 3.4 | repair_Violations best 1.79132e+06 last 1.79132e+06 rows 31 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 3.4 | repair_Violations best 1.72942e+06 last 1.72942e+06 rows 29 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 3.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 3.4 | repair_Violations best 823846 last 823846 rows 35 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 3.4 | repair_Violations best 874370 last 874370 rows 37 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-3597280-15086 | 3597280 | 6_report | 0.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 2.8 | last meaningful line 2.2 h ago (290/1309 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | so_3311156_pg_65930 | so_3311156_pg_65930 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_2_route | 4.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 3.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_2_route | 4.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_2_route | 4.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | postcts_gate_FF | 4.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 17.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | hold_after_tt | 4.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 8.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | 5_1_grt | 8.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | 5_2_route | 8.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 5.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 5.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 5.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_2_route | 5.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 5.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 6.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 6.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 6.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 5.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 3.2 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 5.2 | repair_TNS best 0 last 0 rows 715 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 9.3 | drt_violations best 345 last 423 rows 22 | before-window best 69159, window best 345 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 8.7 | drt_violations best 258 last 356 rows 22 | before-window best 71054, window best 258 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1454500 | ot_s81_bftile__t1 | 5_1_grt | 0.6 | repair_TNS best 0 last 0 rows 28 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 7.4 | drt_violations best 414112 last 414112 rows 3 | before-window best 698685, window best 414112 | PROGRESS: drt_violations improved 40.7 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 50.4 | last meaningful line 6.0 h ago (1296/2344 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 3.0 | repair_TNS best 6506.69 last 6506.69 rows 1520 | before-window best 13042.5, window best 6506.69 | PROGRESS: repair_TNS improved 50.1 % in window |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 4_1_cts | 3.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 5_1_grt | 0.9 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
