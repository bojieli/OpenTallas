# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 201, 'NO-DATA': 21, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 7.4 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | before-window best 1.14175e+06, window best 1.14175e+06 | NO-PROGRESS: repair_TNS best 1.14175e+06 vs 1.14175e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 7.4 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| intel1 | dpkit-hd_lep0N-3615811 | hd_lep0N | 4_2_tapbal_grt | 3.6 | last meaningful line 1.5 h ago (48/50 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -710.42 ps (< -300, gate TT >= -42); job age 3.6 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1718031 | ot_s81sl_leaf__t52 | 5_1_grt | 3.7 | grt rounds 3 overflow 5:87219 -> 10:39271 -> 15:31060 | GRT-LABEL: DESIGN-FAIL: overflow 39271 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:36636 -> 10:25101 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-1841848 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 2.4 | grt rounds 2 overflow 5:51742 -> 10:39513 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | 5_1_grt | 5.5 | grt rounds 2 overflow 5:2407 -> 10:2027 | GRT-LABEL: DESIGN-FAIL: overflow 2027 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 8.5 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:18465 -> 10:2781 | GRT-LABEL: DESIGN-FAIL: overflow 2781 at round 10 > 1000 |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 5_1_grt | 7.4 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 5_1_grt | 6.0 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | tt_setup_repair_grt | 6.4 | repair_Violations best 965 last 1023 rows 10 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-cbf_q11-1226582 | cbf_q11 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (4640/4640 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (282/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | postcts_gate_FF | 6.8 | last meaningful line 0.0 h ago (3108/3108 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2368265 | hd_serdes | 3_3_place_gp | 0.9 | overflow best 0.1335 last 0.1335 rows 50 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-hd_serdes-2370586 | hd_serdes | 3_3_place_gp | 0.9 | overflow best 0.1559 last 0.1559 rows 49 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-hd_serdes-2589105 | hd_serdes | 3_3_place_gp | 0.8 | overflow best 0.2839 last 0.2839 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_serdes-2605542 | hd_serdes | 3_3_place_gp | 0.8 | overflow best 0.2984 last 0.2984 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_serdes-2862471 | hd_serdes | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2866206 | hd_serdes | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2877160 | hd_serdes | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3116500 | hd_serdes | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3127946 | hd_serdes | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3134524 | hd_serdes | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg-3128352 | kv3_hg | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-3131915 | kv3_hgi_v2 | 3_3_place_gp | 0.6 | overflow best 0.1739 last 0.1836 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | 5_1_grt | 3.8 | repair_Remaining best 82188 last 82188 rows 243 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2979286 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2991760 | ot_s81sl_leaf__t12 | 3_2_place_iop | 0.6 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3003204 | ot_s81sl_leaf__t12 | 3_2_place_iop | 0.6 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3726812 | sle_fw_v2 | 2_2_floorplan_macro | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 6.9 | drt_violations best 2148 last 2148 rows 11 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3879599 | sle_st_a_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 6.8 | drt_violations best 2689 last 2689 rows 11 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-2369268 | slice_station__t25 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-2369662 | slice_station__t25 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-2658807 | slice_station__t25 | 3_4_place_resized | 0.8 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-2991082 | slice_station__t25 | 3_3_place_gp | 0.6 | overflow best 0.1974 last 0.1974 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slice_station__t37-2777822 | slice_station__t37 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-2765320 | slice_station__t51 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-3009360 | slice_station__t52 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1970224 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.096 last 0.096 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-1261828 | hd_lep0N_w | 4_2_tapbal_grt | 1.1 | last meaningful line 0.8 h ago (56/71 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1275137 | hd_lep0N_w | 4_2_tapbal_grt | 1.1 | last meaningful line 0.8 h ago (56/70 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1560560 | hd_lep0N_w | 4_2_tapbal_grt | 0.9 | last meaningful line 0.5 h ago (56/67 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1790688 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (56/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2043275 | hd_lep0N_w | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (56/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2352146 | hd_lep0N_w | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2366473 | hd_lep0N_w | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2380582 | hd_lep0N_w | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4431/4431 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2484864 | hd_lep0N_w | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3442/3442 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_ft-1580989 | kv3_io_ft | 5_2_route | 0.9 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3016927 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t2-2791229 | serdes__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 3.6 | last meaningful line 0.5 h ago (19285/19285 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | postcts_gate_TT | 5.5 | last meaningful line 0.1 h ago (785/785 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1365061 | slice_station__t26 | hat_gate_before_FF | 1.0 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1530215 | slice_station__t26 | tt_setup_repair_grt | 0.9 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1709013 | slice_station__t26 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1640/1646 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1740682 | slice_station__t26 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1293/1570 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1934394 | slice_station__t26 | 5_1_grt | 0.7 | last meaningful line -0.0 h ago (169/169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2128384 | slice_station__t26 | pregrt_ff_hold | 0.5 | last meaningful line -0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-slice_station__t26-812213 | slice_station__t26 | hat_gate_after_TT | 1.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 5_1_grt | 6.0 | repair_TNS best 84478.3 last 84478.3 rows 5 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | pregrt_ff_hold | 6.0 | repair_TNS best 8131.61 last 8131.61 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (12392/12392 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 5_2_route | 6.0 | drt_violations best 62812 last 62812 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1487100 | slw_su_c | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (478/478 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2848631-29485 | 2848631 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2853169-4189 | 2853169 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2948167-26105 | 2948167 | gen_lint_check | 0.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | pcrst-pre-base-2278387 | pcrst-pre-base | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | pcrst-pre-eco00-2279244 | pcrst-pre-eco00 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | pcrst-pre-eco50-2277502 | pcrst-pre-eco50 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 3.6 | last meaningful line 3.0 h ago (273/1352 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | blkdrc-ctx-D | blkdrc-ctx-D | D.otrun | 1.9 | last meaningful line 1.8 h ago (5/5 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-2432268 | col_h9_r1__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 5170.7 last 5170.7 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-hd_ctl_n-909558 | hd_ctl_n | 3_3_place_gp | 0.2 | overflow best 0.2027 last 0.3185 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-hd_host_e-2027005 | hd_host_e | 5_2_route | 2.2 | drt_violations best 83 last 83 rows 4 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-772538 | hd_lep0N_w | 3_3_place_gp | 0.2 | overflow best 0.5554 last 0.5554 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-hd_mesh-707041 | hd_mesh | 3_3_place_gp | 0.2 | overflow best 0.878 last 0.878 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-hd_serdes-732280 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_turn_b-540846 | hd_turn_b | postcts_gate_TT | 0.3 | last meaningful line 0.0 h ago (3446/3446 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8e-1819322 | kv3_pv_v8e | tt_setup_repair | 2.4 | repair_TNS best 9578.35 last 9578.35 rows 373 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-phy_serdes_b-4137563 | phy_serdes_b | hat_gate_before_TT | 0.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3001711 | serdes__t12 | pregrt_ff_hold | 1.5 | repair_TNS best 12000.3 last 12000.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1107942 | serdes__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | postcts_gate_TT | 3.7 | last meaningful line 0.0 h ago (785/785 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (2226/2280 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | abstract_exact | 5.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-1094100 | slice_station__t6 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (10601/10601 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 6_report | 19.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v4e-2005753 | kvst-grtonly-kv3_pv_v4e | 5_1_grt | 2.2 | last meaningful line 1.8 h ago (201/205 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-2896755 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 1.6 | last meaningful line 1.3 h ago (200/207 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-99090 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (203/207 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | lecr4-hn-5f0a6e959a94 | lecr4-hn-5f0a6e959a94 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-hn-871b33821849 | lecr4-hn-871b33821849 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc2 | otc-742824-5699 | 742824 | run | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | otc-743032-26694 | 743032 | shorts | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | otc-743573-24161 | 743573 | macros_only_3 | 0.2 | last meaningful line 0.0 h ago (488/488 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | prd-fin-3730230 | fin | 6_report | 0.2 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_2_route | 2.6 | last meaningful line 0.2 h ago (263/264 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_2_route | 2.6 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (265/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-slice-station--t45-dump-1240652 | slice-station--t45-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | 5_2_route | 4.9 | drt_violations best 588 last 588 rows 4 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1138025 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-839407 | kv3_pv_v12 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | 5_1_grt | 5.8 | last meaningful line 0.2 h ago (1983/1989 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-921443 | ot_s81sl_leaf__t27 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t32-265847 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.6 | overflow best 0.4327 last 0.4373 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | pregrt_ff_hold | 6.1 | repair_TNS best 62010.2 last 62010.2 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | postcts_gate_FF | 7.4 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 5_2_route | 8.2 | drt_violations best 101146 last 101146 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | hat_gate_after_TT | 6.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_2_route | 6.6 | drt_violations best 81538 last 81538 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_2_route | 6.6 | drt_violations best 83812 last 83812 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | generate_abstract | 5.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | tt_setup_repair | 6.0 | repair_TNS best 3248.37 last 3248.37 rows 1543 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | postcts_gate_TT | 6.6 | last meaningful line 0.0 h ago (1628/1628 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | tt_setup_repair | 5.8 | repair_TNS best 947315 last 947315 rows 747 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 5_1_grt | 6.1 | last meaningful line 0.2 h ago (260/1265 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | postcts_gate_FF | 5.6 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (1066/1066 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | postcts_gate_FF | 5.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | so_3876351_ff_28221 | so_3876351_ff_28221 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | so_3876351_tt_28221 | so_3876351_tt_28221 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-4049233 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.2042 last 0.2042 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 5_2_route | 6.5 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | abstract_exact | 6.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (1187/1193 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | postcts_gate_FF | 6.2 | last meaningful line 0.0 h ago (1947/1947 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_2_route | 5.3 | drt_violations best 20440 last 20440 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | tt_setup_repair | 5.5 | repair_TNS best 528494 last 528494 rows 435 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 5_2_route | 6.4 | drt_violations best 63827 last 63827 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | postcts_gate_FF | 5.8 | last meaningful line 0.3 h ago (42152/42152 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | postcts_gate_FF | 5.5 | last meaningful line 0.3 h ago (38028/38028 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | tt_setup_repair_grt | 5.6 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (1939/1950 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (2032/2049 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.7 | last meaningful line 2.0 h ago (45/45 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | eco2-base-1298484 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-hn-bc0bf8d41139 | lecr4-hn-bc0bf8d41139 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-hn-d7634e345491 | lecr4-hn-d7634e345491 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-2873871 | kv3_hg | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1508538 | kv3_pv_v6ne | tt_setup_repair | 3.0 | repair_TNS best 344807 last 344807 rows 88 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2597162 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (10901/10901 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2601457 | ot_s81sl_leaf__t12 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2710585 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (10881/10881 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2868389 | ot_s81sl_leaf__t12 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (10818/10819 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3284282 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.6 | overflow best 0.4904 last 0.4904 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (1211/1265 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | postcts_gate_TT | 6.2 | last meaningful line 0.0 h ago (994/994 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 6.6 | last meaningful line 0.1 h ago (2062/2068 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 5_1_grt | 4.9 | last meaningful line 0.2 h ago (277/1281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 5_2_route | 5.8 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_2_route | 5.8 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 5_1_grt | 5.5 | repair_TNS best 103.606 last 103.606 rows 19 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | lecr4-hn-963f0492a10e | lecr4-hn-963f0492a10e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-765025-14850 | 765025 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | toolab-kv3_hg-872200 | toolab-kv3_hg | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 3.9 | repair_Violations best 104 last 120 rows 59 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | postcts_gate_FF | 5.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-3258978 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 1760.28 last 1760.28 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | 5_2_route | 4.9 | drt_violations best 11333 last 11333 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v5-2700641 | kv3_hgi_v5 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.1947 last 0.1947 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2290594 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 0.8 h ago (43/43 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3508918 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8508 last 8508 rows 837 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 3_5_place_dp | 3.7 | last meaningful line 1.5 h ago (42/42 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_sys_c-1486800 | kv3_sys_c | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5782/5782 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | 5_1_grt | 6.0 | repair_Remaining best 104152 last 104152 rows 201 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-serdes__t12-2528008 | serdes__t12 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | tt_setup_measure_grt | 6.8 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | tt_setup_repair_grt | 7.2 | repair_Viol best 1295 last 1295 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | postcts_gate_TT | 6.4 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | postcts_gate_TT | 6.2 | last meaningful line 0.1 h ago (1693/1693 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-2122240 | sle_su_c | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | generate_abstract | 8.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-2565500 | slice_station__t27 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (6363/6363 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-2029989 | slw_fw_v3 | 3_3_place_gp | 1.0 | overflow best 0.1952 last 0.1952 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | postcts_gate_TT | 6.2 | last meaningful line 0.3 h ago (72550/72550 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | postcts_gate_TT | 5.8 | last meaningful line 0.2 h ago (39939/39939 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_2_route | 5.5 | drt_violations best 90029 last 90029 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | kvctscrash-fullcts-586016 | kvctscrash-fullcts | 4_1_cts | 1.5 | repair_Violations best 149 last 219 rows 33 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | lecr4-hn-e161ac9cd3fa | lecr4-hn-e161ac9cd3fa | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | lecr4-hn-eb835fea35cd | lecr4-hn-eb835fea35cd | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 5.6 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 5.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-eng__t1-2003527 | eng__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-3879905 | kv3_hgi_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3897/3897 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v2__cle0015330-1274797 | kv3_hgi_v2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v6-771980 | kv3_hgi_v6 | 3_3_place_gp | 0.8 | overflow best 0.2054 last 0.2307 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v7-640241 | kv3_hgi_v7 | 3_3_place_gp | 0.9 | overflow best 0.4643 last 0.4678 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hub_C-1797969 | kv3_hub_C | 2_1_floorplan | 1.3 | last meaningful line 0.5 h ago (1426/1426 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-897518 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.8 | overflow best 0.73 last 0.73 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-2791977 | kv3_hub_Wi | 2_1_floorplan | 1.1 | last meaningful line 0.2 h ago (305/305 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 3_3_place_gp | 3.7 | overflow best 0.0985 last 0.0985 rows 47 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor_v1-2251496 | kv3_io_cor_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (4935/4935 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1579328 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3313838 | kv3_pc_v1 | 3_5_place_dp | 3.7 | last meaningful line 1.8 h ago (42/42 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1274160 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3315225 | kv3_pc_v1 | 3_5_place_dp | 3.7 | last meaningful line 1.8 h ago (42/42 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3085541 | kv3_pc_v1 | 3_5_place_dp | 3.8 | last meaningful line 1.8 h ago (42/42 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-285144 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.6593 last 0.6593 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-2372384 | kv3_pv_v2n | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4-3542790 | kv3_pv_v4 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4-3612512 | kv3_pv_v4 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5ne-179553 | kv3_pv_v5ne | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pve-731925 | kv3_pve | 3_3_place_gp | 0.9 | overflow best 0.0996 last 0.0996 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-serdes__t13-1942412 | serdes__t13 | hold_gate | 1.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-2237800 | serdes__t14 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-2726275 | serdes__t15 | 4_1_cts | 0.6 | repair_Viol best 1746 last 1746 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-serdes__t16-2427481 | serdes__t16 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v2__cl69f5e854-2663678 | sle_fw_v2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | pregrt_ff_hold | 3.5 | repair_TNS best 24387.2 last 24387.2 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-slice_station__t38-1840918 | slice_station__t38 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t43-1819415 | slice_station__t43 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 18.6 | last meaningful line 4.3 h ago (4/4 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | prd-fin-622065 | fin | 6_report | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 7.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_2_route | 7.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-cbf_q00_s2-485042 | cbf_q00_s2 | 3_4_place_resized | 1.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 7.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 18.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | 5_1_grt | 5.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-slice_station__t23-3779224 | slice_station__t23 | tt_setup_repair | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slice_station__t26-1893295 | slice_station__t26 | 5_1_grt | 0.7 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slice_station__t26-1971459 | slice_station__t26 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slice_station__t26-2046120 | slice_station__t26 | pregrt_ff_hold | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t12-3707999 | serdes__t12 | 3_5_place_dp | 1.0 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 19.4 | drt_violations best 2917 last 17746 rows 18 | before-window best 4796, window best 2917 | PROGRESS: drt_violations improved 39.2 % in window |  |
| epyc2 | kvst-cts-kv3_pv-3156561 | kvst-cts-kv3_pv | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 5_1_grt | 6.2 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 21.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 22.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | pregrt_ff_hold | 2.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 18.6 | drt_violations best 487 last 2633 rows 18 | before-window best 54133, window best 487 | PROGRESS: drt_violations improved 99.1 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 18.6 | drt_violations best 1 last 1 rows 47 | before-window best 34477, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
