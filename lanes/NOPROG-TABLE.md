# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 10:23 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'NO-PROGRESS': 4, 'GRT-LABEL': 12, 'YOUNG': 165, 'NO-DATA': 46, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 9}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | tt_setup_repair | 3.3 | repair_Viol best 37 last 37 rows 49 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -465.28 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | tt_setup_repair_grt | 29.0 | repair_Violations best 3618 last 3640 rows 151 | before-window best 11383, window best 3618 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 39.9 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 27.4 | drt_violations best 19 last 19 rows 49 | before-window best 19, window best - | NO-PROGRESS: no new drt_violations row in 6 h | CANCELLED |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 89.7 | last meaningful line 73.8 h ago (281/1382 lines) | NO-PROGRESS: no new non-iteration log line for 73.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 89.7 | repair_Viol best 917 last 917 rows 23 | before-window best 917, window best 917 | NO-PROGRESS: repair_Viol best 917 vs 917 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 6.1 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-ot_s81_bfwing__t1-208968 | ot_s81_bfwing__t1 | 5_1_grt | 0.1 | grt rounds 2 overflow 5:1977 -> 10:2232 | GRT-LABEL: DESIGN-FAIL: overflow 2232 at round 10 > 1000 |  |
| epyc10 | dpkit-route6-112381 | route6 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:25148 -> 10:18264 | GRT-LABEL: DESIGN-FAIL: overflow 18264 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-897227 | ot_s81sl_leaf__t75 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:152631 -> 10:20360 | GRT-LABEL: DESIGN-FAIL: overflow 20360 at round 10 > 1000 |  |
| epyc7 | kvcore-sk_rt_ec_-799696 | kvcore-sk_rt_ec_ | 5_1_grt | 0.4 | grt rounds 3 overflow 5:154605 -> 10:125666 -> 15:111832 | GRT-LABEL: DESIGN-FAIL: overflow 125666 at round 10 > 1000 |  |
| epyc7 | otc-3438229-22475 | 3438229 | 5_1_grt | 0.9 | grt rounds 1 overflow 5:16215 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 12.6 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 12.6 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | otc-4161619-157 | 4161619 | 5_1_grt | 0.8 | grt rounds 5 overflow 5:15088 -> 10:13231 -> 15:11504 -> 20:13342 -> 25:16786 | GRT-LABEL: DESIGN-FAIL: overflow 13231 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 1.7 | grt rounds 2 overflow 5:12478 -> 10:7736 | GRT-LABEL: DESIGN-FAIL: overflow 7736 at round 10 > 1000 |  |
| epyc9 | kvcore-cross1_-2706154 | kvcore-cross1_ | 5_1_grt | 1.6 | grt rounds 3 overflow 5:14031 -> 10:11436 -> 15:1543 | GRT-LABEL: DESIGN-FAIL: overflow 11436 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_1_cts | 1.1 | repair_Viol best 106 last 106 rows 106 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | tt_setup_repair | 1.3 | repair_TNS best 21277.2 last 21277.2 rows 98 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 6.1 | last meaningful line 5.0 h ago (56/437 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (288/289 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9189/9189 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 6_report | 18.7 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco2-3692077 | eco2-eco2 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-kit_ec_-2549652 | kvcore-kit_ec_ | 5_1_grt | 1.3 | repair_Viol best 772 last 772 rows 24 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | otc-1812015-12392 | 1812015 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2396050-831 | 2396050 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2432842-18915 | 2432842 | run | 1.4 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-256733-23827 | 256733 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 1.2 | last meaningful line 0.7 h ago (1317/2334 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-2958243-4147 | 2958243 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-300259-21783 | 300259 | repair | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3104772-11524 | 3104772 | run | 1.1 | last meaningful line 1.0 h ago (55/55 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-343042-5408 | 343042 | fresh | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-348023-14596 | 348023 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-384777-27367 | 384777 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-405698-19978 | 405698 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-45693-4462 | 45693 | lec | 0.3 | LEC last write 0.1 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc10 | otc-87477-27111 | 87477 | repair | 0.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | p3ovf-v1 | p3ovf-v1 | 5_1_grt | 1.2 | last meaningful line 0.7 h ago (1287/2302 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | p3ovf-v2 | p3ovf-v2 | 5_1_grt | 1.2 | last meaningful line 0.7 h ago (1287/2303 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | so_1299967_pg_31199 | so_1299967_pg_31199 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-dpkit-kv3_pv_v3e-2491716-1206437 | ap-render-dpkit-kv3_pv_v3e-2491716 | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-353010 | col_h9_r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 2_1_floorplan | 1.3 | last meaningful line 0.4 h ago (1413/1413 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 2_1_floorplan | 1.3 | last meaningful line 0.3 h ago (1420/1420 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 5.7 | grt_hold_TNS best 849.4 last 849.4 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 5.8 | drt_violations best 15192 last 15192 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 1.5 | repair_TNS best 99888 last 99888 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 3.2 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-1592964 | ot_s81sl_leaf__t26 | 2_1_floorplan | 0.1 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_1_grt | 5.5 | last meaningful line 0.7 h ago (292/1823 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 6.3 | last meaningful line 0.3 h ago (1950/1986 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 7.3 | drt_violations best 345 last 627 rows 19 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 6.7 | drt_violations best 258 last 1639 rows 18 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-497058 | sle_su_l1 | 5_2_route | 5.4 | drt_violations best 13003 last 13003 rows 8 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3887976 | slw_hc2 | pregrt_ff_hold | 6.1 | repair_TNS best 1.03538e+06 last 1.03538e+06 rows 688 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-48688 | slw_su_c | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8685/8685 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3871139 | slw_su_l1 | generate_abstract | 6.1 | last meaningful line 0.6 h ago (77/77 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvcore-kit_o_-308941 | kvcore-kit_o_ | 5_1_grt | 1.3 | repair_TNS best 51747.5 last 51747.5 rows 29 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1153666-12536 | 1153666 | route | 0.2 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-115442-9952 | 115442 | deck_pin | 1.5 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1636878-23512 | 1636878 | fullalign | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1967555-20961 | 1967555 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2091379-18682 | 2091379 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 1.4 | repair_TNS best 48333.5 last 48333.5 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2127382-31021 | 2127382 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-316838-30646 | 316838 | extract | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3666666-9363 | 3666666 | shorts | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-685011-20381 | 685011 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-693221-20472 | 693221 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | ppr-dpkit-kv3_pv_v3e-2491716-1182086 | ppr-dpkit-kv3_pv_v3e-2491716 | tcl | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-arm-1822108 | arm | 3_3_place_gp | 1.5 | overflow best 0.6125 last 0.6125 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3153009 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.9 | overflow best 0.5146 last 0.5146 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 7.1 | last meaningful line 0.5 h ago (2343/3452 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ctl-1472354 | ctl | 3_3_place_gp | 1.6 | overflow best 0.2027 last 0.2027 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-cut2-1547772 | cut2 | 3_3_place_gp | 1.6 | overflow best 0.6629 last 0.6629 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2095570 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kit-2185315 | kit | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-native3b-2741579 | native3b | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native4-4055830 | native4 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (3156/3156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-native5-812398 | native5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (2936/2936 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_1_grt | 6.1 | last meaningful line 0.3 h ago (1308/1866 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 5.4 | drt_violations best 451611 last 451611 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 5.1 | last meaningful line 0.7 h ago (284/1297 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2838897 | ot_s81sl_leaf__t60 | hat_gate_before_FF | 5.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1174245 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 6.5 | repair_TNS best 862253 last 862253 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-1181874 | ot_s81sl_leaf__t75 | tt_setup_repair | 6.5 | repair_TNS best 30067.2 last 30067.2 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2018975 | ot_s81sl_leaf__t75 | 5_1_grt | 7.6 | last meaningful line 0.3 h ago (287/1293 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3005155 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 5.3 | repair_TNS best 900005 last 900005 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3239179 | ot_s81sl_leaf__t75 | 5_1_grt | 7.2 | last meaningful line 0.3 h ago (175/175 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-2537145 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | port_bind | 0.7 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | eloquent_bartik | eloquent_bartik | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (177/224 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | headpdn-die-pdn | headpdn-die-pdn | pdn | 1.4 | last meaningful line 0.0 h ago (616/616 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | kvcore-kit_-2281596 | kvcore-kit_ | 5_1_grt | 1.3 | repair_Remaining best 29158 last 29158 rows 17 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | kvcore-west_fourc_-2114399 | kvcore-west_fourc_ | 3_3_place_gp | 1.4 | overflow best 0.1446 last 0.2084 rows 444 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | nervous_shockley | nervous_shockley | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (370/398 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1682601-26474 | 1682601 | census2 | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-170924-1812 | 170924 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2126624-24016 | 2126624 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2213916-31278 | 2213916 | route | 1.4 | last meaningful line 1.3 h ago (58/97 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 1.4 | last meaningful line 1.3 h ago (58/77 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2765654-20399 | 2765654 | admission | 1.1 | last meaningful line 0.0 h ago (2281/2281 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 1.0 | last meaningful line 0.3 h ago (291/1298 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3160047-29229 | 3160047 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3529083-27942 | 3529083 | wholelaunch | 0.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3785715-9073 | 3785715 | physical | 0.8 | last meaningful line 0.0 h ago (532/532 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-806363-7297 | 806363 | macros_only_28 | 0.4 | last meaningful line 0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_1567701_pg_26948 | so_1567701_pg_26948 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | codex-w-accepted | codex-w-accepted | 5_1_grt | 0.9 | last meaningful line 0.5 h ago (1279/2294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | codex-w-guide-repair | codex-w-guide-repair | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 48.4 | last meaningful line 4.0 h ago (1296/2338 lines) | YOUNG: evidence 4.3 h < 6 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 7.6 | last meaningful line 2.8 h ago (1287/2318 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2677849 | col_h9_r0_p5__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7085/7085 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 7.6 | last meaningful line 0.2 h ago (1176/1176 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 7.6 | last meaningful line 0.3 h ago (1176/1176 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_1_grt | 7.1 | last meaningful line 0.0 h ago (3422/3442 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1625321 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4081833 | slw_su_c | hat_gate_before_FF | 0.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-676367 | slw_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2653469 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.4 | overflow best 0.7102 last 0.7102 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.5 | repair_Viol best 4036 last 4036 rows 640 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 1.3 | last meaningful line 0.2 h ago (1258/1258 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | np-1262178 | np | - | 14.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1582960-1527 | 1582960 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1586986-14574 | 1586986 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1598134-30346 | 1598134 | 2_1_floorplan | 0.1 | repair_Viol best 4035 last 4035 rows 403 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-1626309-31989 | 1626309 | probe | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1628072-3348 | 1628072 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1634288-25591 | 1634288 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1799471-1649 | 1799471 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1823238-7012 | 1823238 | job | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1840838-1701 | 1840838 | TT | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 0.8 | last meaningful line 0.2 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2662577-27473 | 2662577 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-3034808-26883 | 3034808 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3115676-29507 | 3115676 | macros_only_29 | 1.3 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3354921-7712 | 3354921 | 3_3_place_gp | 1.2 | overflow best 0.1992 last 0.1992 rows 43 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3467341-17045 | 3467341 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3701751-18804 | 3701751 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 1.0 | repair_TNS best 13042.5 last 13042.5 rows 418 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-800020-23221 | 800020 | probe | 0.5 | last meaningful line 0.3 h ago (55/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-800509-7783 | 800509 | probe | 0.5 | last meaningful line 0.3 h ago (54/60 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 0.4 | last meaningful line 0.2 h ago (77/78 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-917071-22662 | 917071 | probe | 0.4 | last meaningful line 0.1 h ago (56/60 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1797265_ff_50878 | so_1797265_ff_50878 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3709276 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | postcts_gate_TT | 0.5 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 7.7 | last meaningful line 1.8 h ago (1286/2320 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 7.7 | last meaningful line 0.2 h ago (1287/2293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2761314 | kv3_hg_v1p2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7515/7515 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (8043/8043 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2779776 | kv3_hg_v1p2 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (8108/8108 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 4_1_cts | 2.8 | last meaningful line 0.5 h ago (10362/10362 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | 3_3_place_gp | 1.3 | last meaningful line 1.0 h ago (141/141 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2138 last 0.2138 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7203 last 0.7203 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 7.4 | last meaningful line 0.2 h ago (2057/2071 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 3_3_place_gp | 1.6 | overflow best 0.1983 last 0.2201 rows 80 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 7.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-561987 | sle_su_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-399901 | sle_su_l1 | 3_3_place_gp | 0.4 | overflow best 0.4692 last 0.4728 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4175014 | slw_su_c | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | eco2-base-965039 | eco2-base | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1166280-11870 | 1166280 | c72 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2304771-15424 | 2304771 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2849251-29898 | 2849251 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-4020616-8103 | 4020616 | clone45-grt | 0.8 | last meaningful line 0.1 h ago (46/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-457430-11131 | 457430 | proved_run | 0.4 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-493208-19380 | 493208 | proved_run | 0.4 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-566600-31698 | 566600 | clone45-grt | 0.3 | last meaningful line 0.1 h ago (46/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-591524-15873 | 591524 | 6_report | 0.3 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-611970-19633 | 611970 | launch | 0.3 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-624219-12910 | 624219 | clone45-grt | 0.3 | last meaningful line 0.1 h ago (46/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-630806-334 | 630806 | fresh_repair | 0.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-641157-14707 | 641157 | clone45-grt | 0.3 | last meaningful line 0.1 h ago (46/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-93508-12921 | 93508 | spread | 0.6 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | compassionate_black | compassionate_black | 5_1_grt | 0.8 | repair_TNS best 71457.3 last 71457.3 rows 6 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-1672343 | coll_ft | 3_3_place_gp | 0.3 | overflow best 0.0999 last 0.0999 rows 49 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | tt_setup_repair_grt | 7.3 | repair_Remaining best 146342 last 146342 rows 312 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039562 | serdes__t1 | 5_1_grt | 7.3 | last meaningful line 0.3 h ago (1315/2054 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 6_report | 27.6 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1744441 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-608740 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-689683 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (10380/10380 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-952819 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | hungry_lamport | hungry_lamport | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (177/207 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1062607-24453 | 1062607 | flow | 0.6 | last meaningful line -0.0 h ago (2532/2532 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1117866-12156 | 1117866 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1293853-15031 | 1293853 | 5_1_grt | 0.5 | repair_Remaining best 29347 last 29347 rows 19 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | otc-1341764-26084 | 1341764 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (178/196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1621251-17858 | 1621251 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1621890-24017 | 1621890 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1650597-30154 | 1650597 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1793997-17064 | 1793997 | FF | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3177590-16954 | 3177590 | 3_5_place_dp | 1.5 | repair_Violations best 2.25305e+06 last 2.25305e+06 rows 20 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-3179911-21702 | 3179911 | 3_5_place_dp | 1.5 | repair_Violations best 2.1417e+06 last 2.1417e+06 rows 19 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-3195884-19740 | 3195884 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-3202816-22609 | 3202816 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-3284367-9634 | 3284367 | 3_5_place_dp | 1.5 | repair_Violations best 1.20158e+06 last 1.20158e+06 rows 19 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3285495-25506 | 3285495 | 3_5_place_dp | 1.5 | repair_Violations best 1.29567e+06 last 1.29567e+06 rows 20 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 0.9 | last meaningful line 0.3 h ago (290/296 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-KIT-934588 | KIT | 5_1_grt | 2.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc13 | eco2-eco-97085 | eco2-eco | - | 1.5 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc7 | dpkit-KIT-2378735 | KIT | 5_1_grt | 1.3 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-2677990 | KIT | 5_1_grt | 2.7 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3175353 | KIT | 5_1_grt | 2.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-KIT-3976213 | KIT | 5_1_grt | 2.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 15.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-KIT-1317147 | KIT | 5_1_grt | 2.0 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1448944 | KIT | 5_1_grt | 6.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1449483 | KIT | pregrt_ff_hold | 6.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-1450200 | KIT | hat_gate_after_FF | 6.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2332696 | KIT | pregrt_ff_hold | 3.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2426716 | KIT | 5_1_grt | 3.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-2886630 | KIT | 5_1_grt | 3.5 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc8 | dpkit-KIT-3389755 | KIT | 5_1_grt | 3.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1100229 | KIT | 5_1_grt | 3.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-1505704 | KIT | 5_2_route | 7.2 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3655303 | KIT | 5_2_route | 4.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3664342 | KIT | 5_1_grt | 4.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3835350 | KIT | 5_2_route | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3854242 | KIT | 5_2_route | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3875410 | KIT | 5_1_grt | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-3916912 | KIT | 5_2_route | 4.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc9 | dpkit-KIT-492159 | KIT | 5_1_grt | 3.8 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 13.6 | drt_violations best 2 last 2 rows 52 | before-window best 49092, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 5_1_grt | 6.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | eco2-eco1-194255 | eco2-eco1 | eco2 | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_1_grt | 7.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-3172374 | ot_s81sl_leaf__t75 | 5_1_grt | 7.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | otc-3165645-15252 | 3165645 | flow | 0.9 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-1623412-2316 | 1623412 | nativefix-grt | 0.1 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-KIT-3316450 | KIT | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 24 | PROGRESS: repair_Violations reached 0 |  |
