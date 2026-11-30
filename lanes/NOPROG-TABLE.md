# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 6, 'YOUNG': 206, 'NO-DATA': 20, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 6.9 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | before-window best 1.14175e+06, window best 1.14175e+06 | NO-PROGRESS: repair_TNS best 1.14175e+06 vs 1.14175e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 6.9 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| intel1 | dpkit-hd_lep0N-3615811 | hd_lep0N | 4_2_tapbal_grt | 3.1 | last meaningful line 1.0 h ago (48/49 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -710.42 ps (< -300, gate TT >= -42); job age 3.1 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:79887 -> 10:67629 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1718031 | ot_s81sl_leaf__t52 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:87219 -> 10:39271 | GRT-LABEL: DESIGN-FAIL: overflow 39271 at round 10 > 1000 |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-1841848 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 1.9 | grt rounds 2 overflow 5:51742 -> 10:39513 | GRT-LABEL: DESIGN-FAIL: overflow 39513 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 8.0 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:18465 -> 10:2781 | GRT-LABEL: DESIGN-FAIL: overflow 2781 at round 10 > 1000 |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 5_1_grt | 6.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | blkdrc-ctx-A | blkdrc-ctx-A | B.otrun | 2.9 | last meaningful line 2.8 h ago (5/5 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-B | blkdrc-ctx-B | B.otrun | 2.9 | last meaningful line 2.8 h ago (5/5 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-C | blkdrc-ctx-C | B.otrun | 2.9 | last meaningful line 2.8 h ago (5/5 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q11-1226582 | cbf_q11 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | tt_setup_repair | 2.8 | repair_Viol best 4311 last 4311 rows 135 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-glue-1265880 | glue | postcts_gate_TT | 6.3 | last meaningful line 0.0 h ago (60026/60026 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2368265 | hd_serdes | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2370586 | hd_serdes | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2589105 | hd_serdes | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2605542 | hd_serdes | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2862471 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2866206 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-2877160 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3116500 | hd_serdes | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3127946 | hd_serdes | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3134524 | hd_serdes | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg-3128352 | kv3_hg | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (525/525 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-3131915 | kv3_hgi_v2 | 2_1_floorplan | 0.1 | repair_Viol best 1094 last 1094 rows 754 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2979286 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.1 | repair_Viol best 2898 last 2898 rows 304 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2991760 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.1 | repair_Viol best 2898 last 2898 rows 174 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3003204 | ot_s81sl_leaf__t12 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 5_1_grt | 3.2 | last meaningful line 0.3 h ago (208/215 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 6.4 | drt_violations best 2592 last 2592 rows 10 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 6.3 | drt_violations best 3609 last 3609 rows 9 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-3009314 | slice_station__t23 | 3_3_place_gp | 0.1 | overflow best 0.2087 last 0.2133 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-slice_station__t25-2369268 | slice_station__t25 | 3_3_place_gp | 0.4 | overflow best 0.5414 last 0.5414 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t25-2369662 | slice_station__t25 | 3_3_place_gp | 0.4 | overflow best 0.5154 last 0.5154 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t25-2658807 | slice_station__t25 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (541/541 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-2991082 | slice_station__t25 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t28-2639967 | slice_station__t28 | 3_3_place_gp | 0.3 | overflow best 0.3181 last 0.3238 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t37-2777822 | slice_station__t37 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2626808 | slice_station__t40 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.532 last 0.532 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t42__clcf44e680-2878744 | slice_station__t42 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t44-2703455 | slice_station__t44 | 3_3_place_gp | 0.2 | overflow best 0.2737 last 0.2737 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t49-2711191 | slice_station__t49 | 3_3_place_gp | 0.2 | overflow best 0.2791 last 0.2791 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t51-2765320 | slice_station__t51 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-3009360 | slice_station__t52 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t6__cl0755c26e-2745005 | slice_station__t6 | 3_3_place_gp | 0.2 | overflow best 0.2916 last 0.2919 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | hat_gate_before_TT | 4.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1970224 | hd_lep0N | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1261828 | hd_lep0N_w | 4_2_tapbal_grt | 0.6 | last meaningful line 0.3 h ago (56/63 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1275137 | hd_lep0N_w | 4_2_tapbal_grt | 0.6 | last meaningful line 0.3 h ago (56/63 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1560560 | hd_lep0N_w | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (56/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1790688 | hd_lep0N_w | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3482/3482 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1798242 | hd_lep0N_w | 3_3_place_gp | 0.2 | overflow best 0.4813 last 0.4813 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-2043275 | hd_lep0N_w | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3864/3864 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_ft-1580989 | kv3_io_ft | tt_setup_repair_grt | 0.4 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3016927 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-381764 | serdes__t1 | 3_4_place_resized | 1.1 | repair_Remaining best 172977 last 172977 rows 147 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (19284/19284 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | hat_gate_after_FF | 5.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1365061 | slice_station__t26 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1709013 | slice_station__t26 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3018/3018 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1740682 | slice_station__t26 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2966/2966 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1893295 | slice_station__t26 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2260/2260 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1934394 | slice_station__t26 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2727/2728 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1971459 | slice_station__t26 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2849/2849 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2046120 | slice_station__t26 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2128384 | slice_station__t26 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-812213 | slice_station__t26 | tt_setup_repair_grt | 0.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | hat_gate_before_TT | 6.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 5_1_grt | 5.5 | repair_TNS best 88209.1 last 88209.1 rows 4 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | pregrt_ff_hold | 5.5 | repair_TNS best 51013.3 last 51013.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (12329/12329 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 5_2_route | 5.5 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | postcts_gate_TT | 5.1 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1487100 | slw_su_c | 3_3_place_gp | 0.5 | overflow best 0.5351 last 0.5351 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 3.1 | last meaningful line 2.5 h ago (273/1344 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | blkdrc-ctx-D | blkdrc-ctx-D | D.otrun | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-2432268 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_Violations best 164 last 164 rows 14 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-hd_host_e-2027005 | hd_host_e | 5_2_route | 1.7 | drt_violations best 20841 last 20841 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v8e-1819322 | kv3_pv_v8e | tt_setup_repair | 1.9 | repair_TNS best 25565.5 last 25565.5 rows 130 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-phy_serdes_b-4137563 | phy_serdes_b | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1885/1885 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3707999 | serdes__t12 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | tt_setup_measure_grt | 3.2 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (1298/2107 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 6_report | 4.9 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (10516/10516 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | eco2-base-247359 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | kvst-grtonly-kv3_pv_v4e-2005753 | kvst-grtonly-kv3_pv_v4e | 5_1_grt | 1.7 | last meaningful line 1.3 h ago (201/204 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-2896755 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 1.1 | last meaningful line 0.8 h ago (200/205 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-99090 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | lecr4-hn-5f0a6e959a94 | lecr4-hn-5f0a6e959a94 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-hn-871b33821849 | lecr4-hn-871b33821849 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1-3730230 | eco_20261129_200512_2214452-i1 | 5_2_route | 3.6 | drt_violations best 9 last 9 rows 15 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_2_route | 2.1 | last meaningful line 0.1 h ago (260/260 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (260/260 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-1208861 | col_h9_r1__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 31017 last 31017 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | 5_2_route | 4.4 | drt_violations best 51367 last 51367 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (1891/1905 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-234745 | ot_s81sl_leaf__t27 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t32-265847 | ot_s81sl_leaf__t32 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | postcts_gate_TT | 6.9 | last meaningful line -0.0 h ago (15284/15284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 5_2_route | 7.7 | last meaningful line 0.1 h ago (275/276 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 5_1_grt | 5.5 | last meaningful line 0.2 h ago (305/959 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_2_route | 6.1 | drt_violations best 81538 last 81538 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_2_route | 6.1 | drt_violations best 83812 last 83812 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3898182 | sle_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.109 last 0.109 rows 43 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (91520/91520 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | tt_setup_repair | 5.5 | repair_TNS best 206729 last 206729 rows 407 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | postcts_gate_FF | 6.1 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | tt_setup_repair | 5.3 | repair_TNS best 1.36061e+06 last 1.36061e+06 rows 404 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__cl9f076a5c-3869638 | slw_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.3187 last 0.3187 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (2201/2255 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | postcts_gate_TT | 5.1 | last meaningful line -0.0 h ago (84377/84377 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | postcts_gate_TT | 4.9 | last meaningful line 0.1 h ago (1088/1088 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | eco2-base-3849312 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3876351_ff_28221 | so_3876351_ff_28221 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | so_3876351_tt_28221 | so_3876351_tt_28221 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (281/1287 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-1603573 | col_h9_r1__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 3675.23 last 3675.23 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-4049233 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.248 last 0.248 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 5_1_grt | 5.7 | repair_Remaining best 266752 last 266752 rows 156 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | tt_setup_repair_grt | 6.0 | repair_Viol best 1092 last 1092 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 5_2_route | 6.0 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | abstract_exact | 6.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | 5_1_grt | 5.5 | last meaningful line 0.2 h ago (294/1071 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | postcts_gate_FF | 5.7 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_2_route | 4.8 | drt_violations best 20440 last 20440 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | tt_setup_repair | 5.0 | repair_TNS best 903438 last 903438 rows 103 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 5_2_route | 5.9 | last meaningful line 0.2 h ago (260/261 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | postcts_gate_FF | 5.3 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | postcts_gate_FF | 5.0 | last meaningful line 0.1 h ago (908/908 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | 5_1_grt | 5.1 | last meaningful line 0.1 h ago (1132/1187 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 5_1_grt | 4.8 | last meaningful line 0.5 h ago (1283/1904 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.2 | last meaningful line 1.5 h ago (45/45 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eco2-base-1298484 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | kvhubwi_eq | kvhubwi_eq | ot_pkgp | 0.4 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | kvhubwi_pl_pkgp | kvhubwi_pl_pkgp | make | 0.0 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | lecr4-hn-bc0bf8d41139 | lecr4-hn-bc0bf8d41139 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-hn-d7634e345491 | lecr4-hn-d7634e345491 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2273634-13371 | 2273634 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (281/1287 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | postcts_gate_FF | 4.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | 5_1_grt | 4.8 | repair_TNS best 11.854 last 11.854 rows 12 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_hg-1519837 | kv3_hg | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-2873871 | kv3_hg | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8392 last 0.8392 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-738442 | kv3_pv_v4 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1508538 | kv3_pv_v6ne | tt_setup_repair | 2.5 | repair_TNS best 470215 last 470215 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1520417 | kv3_pv_v8e | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1500955 | ot_s81sl_leaf__t12 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2597162 | ot_s81sl_leaf__t12 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2601457 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2710585 | ot_s81sl_leaf__t12 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2868389 | ot_s81sl_leaf__t12 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3284282 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.1 | repair_Viol best 2898 last 2898 rows 843 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 5_1_grt | 5.7 | last meaningful line 0.3 h ago (310/1122 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | postcts_gate_TT | 5.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__cl95cd1d0c-1337240 | slw_fe_v1 | 3_4_place_resized | 0.9 | last meaningful line 0.1 h ago (386/386 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 6.1 | grt_hold_TNS best 209656 last 209656 rows 3 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 5_2_route | 5.3 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_2_route | 5.3 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (1993/1999 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | s81serdesrc_vl_gate_3298830 | s81serdesrc_vl_gate_3298830 | gbuild_scopy_only | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | toolab-kit-3430535 | toolab-kit | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | blk-s81grt-kvt3 | blk-s81grt-kvt3 | 3_5_place_dp | 1.2 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 3.4 | repair_Violations best 104 last 120 rows 59 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 5_2_route | 7.7 | drt_violations best 95753 last 95753 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (282/284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-3258978 | col_h9_r1__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 1760.28 last 1760.28 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | pregrt_ff_hold | 6.9 | repair_TNS best 13456.6 last 13456.6 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | 5_2_route | 4.4 | drt_violations best 11333 last 11333 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v5-2700641 | kv3_hgi_v5 | 2_1_floorplan | 0.2 | repair_Viol best 1096 last 1096 rows 725 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2290594 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_sys_c-1486800 | kv3_sys_c | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2528008 | serdes__t12 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 5_1_grt | 6.3 | last meaningful line 0.2 h ago (2015/2032 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 5_1_grt | 6.7 | last meaningful line 0.1 h ago (2053/2087 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (1023/1045 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | postcts_gate_TT | 5.7 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-2122240 | sle_su_c | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 7.7 | drt_violations best 9 last 9 rows 10 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-2565500 | slice_station__t27 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (6211/6211 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-2029989 | slw_fw_v3 | 3_1_place_gp_skip_io | 0.5 | last meaningful line -0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | postcts_gate_TT | 5.7 | last meaningful line 0.3 h ago (2189/2189 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | postcts_gate_TT | 5.3 | last meaningful line 0.1 h ago (971/971 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | kvctscrash-fullcts-586016 | kvctscrash-fullcts | 4_1_cts | 1.0 | repair_Violations best 49 last 335 rows 44 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | lecr4-hn-e161ac9cd3fa | lecr4-hn-e161ac9cd3fa | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | lecr4-hn-eb835fea35cd | lecr4-hn-eb835fea35cd | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 5.1 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 5.1 |  | NO-DATA: no log found |  |
| intel1 | s81serdesrc_vl_gate_2816560 | s81serdesrc_vl_gate_2816560 | gbuild_hd_scopy | 0.1 |  | NO-DATA: empty log |  |
| intel2 | blkkvsr-c-2555702 | blkkvsr-c | 4_1_cts | 3.4 | repair_Violations best 96 last 110 rows 38 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v2__cle0015330-1274797 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (489/489 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v6-771980 | kv3_hgi_v6 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v7-640241 | kv3_hgi_v7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-1270892 | kv3_hgi_v8 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1797969 | kv3_hub_C | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1426/1426 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-897518 | kv3_hub_Eo | 2_1_floorplan | 0.3 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2791977 | kv3_hub_Wi | 2_1_floorplan | 0.6 | repair_Viol best 4926 last 4926 rows 101 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 3_3_place_gp | 3.2 | overflow best 0.3935 last 0.3935 rows 27 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wo-4020708 | kv3_hub_Wo | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor_v1-2251496 | kv3_io_cor_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4589/4589 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-1758496 | kv3_pc | 3_5_place_dp | 1.9 | last meaningful line 0.3 h ago (44/44 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1579328 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3313838 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1274160 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3315225 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3085541 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-285144 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8522 last 0.8522 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2-2057288 | kv3_pv_v2 | 3_4_place_resized | 1.3 | last meaningful line 0.1 h ago (309/309 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-2372384 | kv3_pv_v2n | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v3e-2680496 | kv3_pv_v3e | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4-3542790 | kv3_pv_v4 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4-3612512 | kv3_pv_v4 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4e-2310184 | kv3_pv_v4e | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pve-731925 | kv3_pve | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7716 last 0.7716 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t13-1942412 | serdes__t13 | 4_1_cts | 0.7 | repair_Violations best 77 last 77 rows 4 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-2726275 | serdes__t15 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t16-2427481 | serdes__t16 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v2__cl69f5e854-2663678 | sle_fw_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | tt_setup_measure | 3.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t45-2129617 | slice_station__t45 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9935 last 0.9935 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 18.1 | last meaningful line 3.8 h ago (4/4 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1-622065 | eco_20261129_202441_1118725-i1 | 5_2_route | 2.7 | last meaningful line 0.1 h ago (278/279 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 7.2 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_2_route | 6.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-cbf_q00_s2-485042 | cbf_q00_s2 | 3_3_place_gp | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 7.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 18.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | 5_1_grt | 3.3 | grt_overflow best 0 last 564 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1742387 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slice_station__t26-1530215 | slice_station__t26 | pregrt_ff_hold | 0.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t12-3001711 | serdes__t12 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 18.9 | drt_violations best 2917 last 17746 rows 18 | before-window best 5494, window best 2917 | PROGRESS: drt_violations improved 46.9 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 18.8 | drt_violations best 2 last 2 rows 50 | before-window best 2, window best 2 | PROGRESS: drt_violations: active iteration at 1 < best completed total 2 (in-iteration DRT |  |
| epyc2 | kvst-cts-kv3_pv-3156561 | kvst-cts-kv3_pv | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_1_grt | 2.1 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | tt_setup_repair | 5.6 | repair_TNS best 0 last 0 rows 643 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | 5_2_route | 4.9 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | 5_1_grt | 4.8 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 21.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 22.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | pregrt_ff_hold | 2.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 18.1 | drt_violations best 487 last 2633 rows 18 | before-window best 54133, window best 487 | PROGRESS: drt_violations improved 99.1 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 18.1 | drt_violations best 1 last 1 rows 45 | before-window best 48492, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
