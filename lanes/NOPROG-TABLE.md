# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 04:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 9, 'YOUNG': 220, 'NO-DATA': 21, 'KEEP': 3, 'EXCLUDED': 1, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 8.7 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:36512 -> 10:27367 | GRT-LABEL: DESIGN-FAIL: overflow 27367 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:36636 -> 10:25101 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-1841848 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 3.6 | grt rounds 2 overflow 5:51742 -> 10:39513 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-2896755 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 2.8 | grt rounds 2 overflow 5:86023 -> 10:62596 | GRT-LABEL: DESIGN-FAIL: overflow 62596 at round 10 > 1000 |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-99090 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 1.9 | grt rounds 2 overflow 5:68237 -> 10:56838 | GRT-LABEL: DESIGN-FAIL: overflow 56838 at round 10 > 1000 |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:48375 -> 10:40787 | GRT-LABEL: DESIGN-FAIL: overflow 40787 at round 10 > 1000 |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 5_1_grt | 8.6 | grt rounds 1 overflow 5:82074 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 5_1_grt | 8.6 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 5_1_grt | 7.3 | grt rounds 1 overflow 5:57093 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbf_q01_s2-1279322 | cbf_q01_s2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q11-1226582 | cbf_q11 | tt_setup_repair_grt | 2.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-1271170 | cbn_q00 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 5_2_route | 8.1 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1209239 | hd_serdes | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (58/107 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1491137 | hd_serdes | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (58/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1565129 | hd_serdes | 4_2_tapbal_grt | 0.7 | last meaningful line 0.2 h ago (58/107 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1650305 | hd_serdes | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (58/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1687823 | hd_serdes | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (58/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1747696 | hd_serdes | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (58/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1771649 | hd_serdes | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1782793 | hd_serdes | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (58/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-1701388 | kv3_hgi_v2 | tt_setup_repair | 0.6 | repair_Violations best 435 last 435 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi_v5-2820565 | kv3_hgi_v5 | 2_1_floorplan | 0.1 | repair_Viol best 1096 last 1096 rows 200 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2935155 | kv3_hub_Wi | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | 5_1_grt | 5.0 | repair_Viol best 59 last 59 rows 12 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1595858 | ot_s81sl_leaf__t12 | 4_1_cts | 0.7 | last meaningful line -0.0 h ago (10746/10746 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1784216 | ot_s81sl_leaf__t12 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (8326/8326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2204972 | ot_s81sl_leaf__t12 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1078169 | serdes__t15 | 3_3_place_gp | 0.9 | overflow best 0.8319 last 0.8468 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-2908480 | sle_fw_v2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2720979 | sle_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (7378/7378 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 8.1 | drt_violations best 726 last 726 rows 15 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 8.1 | drt_violations best 1539 last 1539 rows 14 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-1491755 | slice_station__t23 | hat_gate_before_FF | 0.8 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-1889208 | slice_station__t23 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (1474/1504 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1210355 | slice_station__t25 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4050/4050 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1262516 | slice_station__t25 | tt_setup_repair | 0.8 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-799194 | slice_station__t25 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t49-1678827 | slice_station__t49 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1209007 | slw_fe_v1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2963488-21094 | 2963488 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-273274 | dsdv_slice_iq_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (402/402 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-389133 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-389023 | hd_lep0N | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-390535 | hd_lep0N | postplace_setup | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-100776 | hd_lep0N_w | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4343/4343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1261828 | hd_lep0N_w | pregrt_ff_hold | 2.3 | repair_TNS best 16082.2 last 16082.2 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-1275137 | hd_lep0N_w | pregrt_ff_hold | 2.3 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2352146 | hd_lep0N_w | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2380582 | hd_lep0N_w | 4_2_tapbal_grt | 1.6 | last meaningful line 1.0 h ago (56/87 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2484864 | hd_lep0N_w | pregrt_ff_hold | 1.6 | repair_TNS best 4533.56 last 4533.56 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-286548 | hd_lep0N_w | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4045/4045 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-390251 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_tile-132133 | hd_tile | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_ft-1580989 | kv3_io_ft | generate_abstract | 2.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-306655 | kv3_pc_v1 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-serdes__t2-2791229 | serdes__t2 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (19767/19767 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | postcts_gate_FF | 6.7 | last meaningful line 0.1 h ago (1724/1724 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2046120 | slice_station__t26 | postcts_gate_FF | 1.8 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2128384 | slice_station__t26 | postcts_gate_TT | 1.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (2590/2605 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 5_1_grt | 7.2 | repair_TNS best 75251.4 last 75251.4 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (2168/2174 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (12648/12648 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 6_report | 7.3 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3213794 | slw_su_c | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (480/480 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3464327 | slw_su_c | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (9687/9687 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3001530-10262 | 3001530 | shorts | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3080620-6236 | 3080620 | shorts | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3894367-24109 | 3894367 | shorts | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-3925598-927 | 3925598 | deck_pin | 0.5 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3967747-21178 | 3967747 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3967812-1660 | 3967812 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3968092-32216 | 3968092 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-402849-206 | 402849 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | toolab-slice_station__t26-389601 | toolab-slice_station__t26 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 4.8 | last meaningful line 4.3 h ago (273/1366 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q00__cl870de686-2003990 | cbf_q00 | 3_3_place_gp | 0.9 | overflow best 0.197 last 0.197 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-cbn_q01__cldd6ea846-3120374 | cbn_q01 | 2_1_floorplan | 0.2 | repair_Viol best 6148 last 6148 rows 436 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-hd_ctl-2843134 | hd_ctl | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl_n-1906051 | hd_ctl_n | postcts_gate_TT | 0.9 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_host_e-2027005 | hd_host_e | 5_3_fillcell | 3.5 | last meaningful line -0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_mesh-3034100 | hd_mesh | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (8223/8223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3037744 | hd_serdes | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4873/4873 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1376089 | serdes__t13 | 3_3_place_gp | 1.2 | overflow best 0.4284 last 0.4284 rows 90 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1107942 | serdes__t1 | 3_3_place_gp | 1.3 | overflow best 0.1893 last 0.2078 rows 117 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | 5_2_route | 4.9 | last meaningful line 0.1 h ago (260/261 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3054816 | sle_st_a_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (7719/7719 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2251294 | sle_st_a_v2 | hold_gate | 0.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv4242de79-3103719 | sle_st_a_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6175/6175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | postcts_gate_TT | 5.0 | last meaningful line -0.0 h ago (80646/80646 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t25-2274030 | slice_station__t25 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (3897/3897 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-1924544 | slice_station__t27 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4472/4472 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1956799 | slice_station__t40 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (3363/3363 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1955034 | slice_station__t44 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (3155/3155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl0755c26e-1958574 | slice_station__t6 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (3003/3003 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | tt_setup_repair | 4.1 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | abstract_exact | 20.6 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv-2183757 | kvst-grtonly-kv3_pv | 5_1_grt | 0.8 | last meaningful line 0.5 h ago (194/200 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v4e-2005753 | kvst-grtonly-kv3_pv_v4e | 5_1_grt | 3.5 | last meaningful line 3.0 h ago (201/207 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | lecr4-hn-5f0a6e959a94 | lecr4-hn-5f0a6e959a94 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-hn-871b33821849 | lecr4-hn-871b33821849 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-1719872-4065 | 1719872 | merged_11 | 1.0 | last meaningful line -0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2320478-20102 | 2320478 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-2733179-12322 | 2733179 | deck_pin | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3171610-27046 | 3171610 | deck_pin | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3199097-491 | 3199097 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | otc-3404007-31959 | 3404007 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-3405262-28540 | 3405262 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_2_route | 3.9 | last meaningful line 0.3 h ago (273/274 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_2_route | 3.9 | last meaningful line 0.3 h ago (271/272 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_2_route | 3.9 | last meaningful line 0.3 h ago (277/278 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | so_1961580_ff_84801 | so_1961580_ff_84801 | generate_abstract | 0.9 | last meaningful line 0.8 h ago (33/33 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | so_1961580_tt_84801 | so_1961580_tt_84801 | generate_abstract | 0.9 | last meaningful line 0.8 h ago (33/33 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1729959 | coll_core | 3_3_place_gp | 1.0 | overflow best 0.0995 last 0.0995 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1138025 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.2198 last 0.2198 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12-839407 | kv3_pv_v12 | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | postcts_gate_TT | 7.0 | last meaningful line 0.2 h ago (2343/2343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1252085 | ot_s81sl_leaf__t27 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (1311/1591 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t32-2419248 | ot_s81sl_leaf__t32 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | pregrt_ff_hold | 7.3 | repair_Violations best 669638 last 669638 rows 41 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 5_2_route | 8.7 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 5_2_route | 9.4 | drt_violations best 12202 last 12202 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | postcts_gate_FF | 7.2 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_2_route | 7.9 | drt_violations best 1611 last 1611 rows 8 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_2_route | 7.8 | drt_violations best 964 last 964 rows 9 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1371570 | sle_st_a_v2 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | abstract_exact | 6.7 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t37-2191460 | slice_station__t37 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t42__clcf44e680-1437443 | slice_station__t42 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (3814/3814 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t45-1998938 | slice_station__t45 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (527/558 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | pregrt_ff_hold | 7.2 | repair_TNS best 378697 last 378697 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | postcts_gate_FF | 7.8 | last meaningful line 0.0 h ago (1490/1490 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | tt_setup_repair | 7.0 | repair_TNS best 146718 last 146718 rows 2107 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__cl9f076a5c-1495596 | slw_st_a_v2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7866/7866 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-3130401 | slw_st_a_v2 | 2_1_floorplan | 0.1 | repair_Viol best 2348 last 2348 rows 1215 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1645480 | slw_st_b_v1 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | postcts_gate_FF | 6.8 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (263/264 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | 5_2_route | 6.7 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | eco2-base-1297552 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-2981502-15138 | 2981502 | signoff | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3876351_tt_28221 | so_3876351_tt_28221 | signoff | 2.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q00_s2-152494 | cbf_q00_s2 | 3_3_place_gp | 0.9 | overflow best 0.1343 last 0.1343 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | hat_gate_before_TT | 6.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-1663676 | kv3_hgi_v7 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6031/6031 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-4049233 | kv3_pc_v1 | 3_5_place_dp | 2.7 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-3818587 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.6597 last 0.6597 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | postcts_gate_TT | 9.8 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-native59-1316494 | native59 | 2_1_floorplan | 0.4 | repair_Viol best 18443 last 18443 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-35031 | sle_ctl | 3_1_place_gp_skip_io | 1.0 | overflow best 0.0998 last 0.0998 rows 50 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | postcts_gate_TT | 7.5 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | postcts_gate_TT | 7.7 | last meaningful line 0.0 h ago (98974/98974 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 5_2_route | 7.8 | drt_violations best 82071 last 82071 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | postcts_gate_TT | 7.3 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | 5_2_route | 7.5 | last meaningful line 0.0 h ago (267/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | generate_abstract | 6.6 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v3-2070946 | slw_fw_v3 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | tt_setup_repair | 6.8 | repair_TNS best 12053.8 last 12053.8 rows 2610 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 6_report | 7.7 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | 5_2_route | 6.8 | drt_violations best 36256 last 36256 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | postcts_gate_TT | 6.8 | last meaningful line -0.0 h ago (50733/50733 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | postcts_gate_TT | 6.6 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | postcts_gate_TT | 6.6 | last meaningful line 0.0 h ago (1515/1515 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__clcc9d0155-1980493 | slw_su_l1 | 2_1_floorplan | 0.1 | repair_Viol best 1522 last 1522 rows 634 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_su_l1__clcc9d0155-2048204 | slw_su_l1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.0 | last meaningful line 3.3 h ago (45/45 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | lecr4-hn-bc0bf8d41139 | lecr4-hn-bc0bf8d41139 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-1952168 | cbf_q01 | 3_3_place_gp | 0.8 | overflow best 0.5247 last 0.5247 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 5_2_route | 6.5 | last meaningful line 0.1 h ago (293/294 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2633057 | col_h10_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1192603 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.7294 last 0.7294 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1e-1437108 | kv3_pv_v1e | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2n-2381177 | kv3_pv_v2n | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1192047 | kv3_pv_v4 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7377/7377 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1194994 | kv3_pv_v4 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6788/6788 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1296295 | kv3_pv_v4 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8164/8164 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1707189 | kv3_pv_v4 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (8127/8127 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-857190 | kv3_pv_v4 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6936/6936 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1323656 | kv3_pv_v8e | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6299/6299 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1192983 | ot_s81sl_leaf__t12 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (11077/11077 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1439085 | ot_s81sl_leaf__t12 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8566/8566 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2597162 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2868389 | ot_s81sl_leaf__t12 | tt_setup_repair | 2.0 | repair_Viol best 328 last 328 rows 139 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_fe_v2-1588131 | sle_fe_v2 | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (373/373 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_fe_v2-2487261 | sle_fe_v2 | 3_3_place_gp | 0.5 | overflow best 0.3418 last 0.3418 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2794977 | sle_st_a_v2 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2872538 | sle_st_a_v2 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2891990 | sle_st_a_v2 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3002440 | sle_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.2114 last 0.2114 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | postcts_gate_TT | 7.5 | last meaningful line 0.3 h ago (579/579 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | postcts_gate_FF | 7.5 | last meaningful line 0.1 h ago (94811/94811 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 7.9 | last meaningful line 0.3 h ago (2177/2194 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 5_2_route | 7.1 | drt_violations best 19708 last 19708 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_2_route | 7.0 | drt_violations best 19086 last 19086 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | lecr4-hn-160e7f2877d1 | lecr4-hn-160e7f2877d1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-hn-963f0492a10e | lecr4-hn-963f0492a10e | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2146040-2821 | 2146040 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2147655-27465 | 2147655 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-cbf_q11-1031509 | cbf_q11 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 40 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-cbn_q11__cl5cc92dfe-600914 | cbn_q11 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4200/4200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | abstract_exact | 6.2 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3508918 | kv3_pc_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12-1732690 | kv3_pv_v12 | 3_3_place_gp | 0.6 | overflow best 0.5394 last 0.5394 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v6ne-1079693 | kv3_pv_v6ne | postplace_setup | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_sys_c-1486800 | kv3_sys_c | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (1979/1985 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | postcts_gate_TT | 8.1 | last meaningful line -0.0 h ago (89098/89098 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | postcts_gate_TT | 8.4 | last meaningful line 0.0 h ago (851/851 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | postcts_gate_FF | 7.7 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | postcts_gate_FF | 7.5 | last meaningful line 0.1 h ago (766/766 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t38-2279289 | slice_station__t38 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3895/3895 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t43-972617 | slice_station__t43 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t50__cld84c9e24-1044969 | slice_station__t50 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t51-2355792 | slice_station__t51 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (5347/5347 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-2201324 | slice_station__t52 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl54a9ceeb-2220279 | slice_station__t6 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3298/3298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 5_1_grt | 4.9 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 5_2_route | 7.5 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | postcts_gate_FF | 7.0 | last meaningful line 0.3 h ago (39939/39939 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_2_route | 6.7 | drt_violations best 12440 last 12440 rows 3 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-3810611 | slw_su_l1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5929/5929 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | lecr4-hn-e161ac9cd3fa | lecr4-hn-e161ac9cd3fa | - | 1.9 |  | NO-DATA: no log found |  |
| intel1 | lecr4-hn-eb835fea35cd | lecr4-hn-eb835fea35cd | - | 1.9 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 6.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-3879905 | kv3_hgi_v1 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (303/305 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v2__cle0015330-171832 | kv3_hgi_v2 | pregrt_ff_hold | 1.0 | repair_Violations best 63 last 292 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_C-1797969 | kv3_hub_C | 2_1_floorplan | 2.5 | last meaningful line 1.8 h ago (1426/1426 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-897518 | kv3_hub_Eo | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2791977 | kv3_hub_Wi | 3_3_place_gp | 2.4 | last meaningful line 0.1 h ago (526/526 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2332146 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (522/522 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-946324 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8561 last 0.8919 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2370025 | kv3_pc_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-285144 | kv3_pc_v1 | 3_5_place_dp | 2.7 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5ne-179553 | kv3_pv_v5ne | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-1942412 | serdes__t13 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-2237800 | serdes__t14 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v2__cl69f5e854-2663678 | sle_fw_v2 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (10660/10660 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (1296/1356 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-3988911 | slice_station__t28 | pregrt_ff_hold | 1.0 | repair_TNS best 1200.74 last 1200.74 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-132690 | slw_fw_v1 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 19.9 | last meaningful line 5.5 h ago (4/4 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | otc-2279105-12285 | 2279105 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | abstract_exact | 9.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_2_route | 8.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-cbf_q00_s2-1828997 | cbf_q00_s2 | 4_1_cts | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 8.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-hd_serdes-1077638 | hd_serdes | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-hd_serdes-1118661 | hd_serdes | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t23-1997973 | slice_station__t23 | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-hd_lep0N_w-1560560 | hd_lep0N_w | tt_setup_repair | 2.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-hd_lep0N_w-1790688 | hd_lep0N_w | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-hd_lep0N_w-2043275 | hd_lep0N_w | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 20.6 | drt_violations best 2917 last 7307 rows 19 | before-window best 3905, window best 2917 | PROGRESS: drt_violations improved 25.3 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1754836 | ot_s81sl_leaf__t27 | 5_1_grt | 1.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 22.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 24.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2710585 | ot_s81sl_leaf__t12 | tt_setup_repair | 2.1 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 5_1_grt | 6.7 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 19.9 | drt_violations best 487 last 694 rows 20 | before-window best 2347, window best 487 | PROGRESS: drt_violations improved 79.3 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 19.9 | drt_violations best 1 last 1 rows 47 | before-window best 2, window best 1 | PROGRESS: drt_violations improved 50.0 % in window |  |
