# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 9, 'YOUNG': 217, 'NO-DATA': 21, 'KEEP': 3, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 7.9 | repair_TNS best 88490.9 last 88490.9 rows 1 | before-window best 88490.9, window best 88490.9 | NO-PROGRESS: repair_TNS best 88490.9 vs 88490.9 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 7.9 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc9 | dpkit-kv3_pv_v6ne-1508538 | kv3_pv_v6ne | tt_setup_repair | 3.5 | repair_TNS best 223767 last 223767 rows 222 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -614.87 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:36512 -> 10:27367 | GRT-LABEL: DESIGN-FAIL: overflow 27367 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:36636 -> 10:25101 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-1841848 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 2.9 | grt rounds 2 overflow 5:51742 -> 10:39513 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | 5_1_grt | 6.0 | grt rounds 2 overflow 5:2407 -> 10:2027 | GRT-LABEL: DESIGN-FAIL: overflow 2027 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 9.0 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:18465 -> 10:2781 | GRT-LABEL: DESIGN-FAIL: overflow 2781 at round 10 > 1000 |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 5_1_grt | 7.9 | grt rounds 1 overflow 5:82074 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 5_1_grt | 7.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 5_1_grt | 6.5 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbf_q01_s2-1279322 | cbf_q01_s2 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 204 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-cbf_q11-1226582 | cbf_q11 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-1271170 | cbn_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6261 last 6261 rows 281 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q00__cld7bf7197-1132228 | cbn_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 585 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q00__cldbcda913-386798 | cbn_q00 | 3_3_place_gp | 0.4 | overflow best 0.4312 last 0.4312 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-glue-1265880 | glue | postcts_gate_FF | 7.3 | last meaningful line 0.1 h ago (60021/60021 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1077638 | hd_serdes | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5397/5398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1118661 | hd_serdes | 4_1_cts | 0.1 | repair_TNS best 512158 last 512158 rows 99 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_serdes-1209239 | hd_serdes | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4688/4688 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-1491137 | hd_serdes | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_serdes-3116500 | hd_serdes | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-iqf__t1-783332 | iqf__t1 | 3_3_place_gp | 0.3 | overflow best 0.4187 last 0.4187 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg-3128352 | kv3_hg | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2991760 | ot_s81sl_leaf__t12 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1078169 | serdes__t15 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3726812 | sle_fw_v2 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1245766 | sle_st_a_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 7.4 | drt_violations best 1425 last 1425 rows 13 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 7.3 | drt_violations best 2390 last 2390 rows 12 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-1443221 | slice_station__t23 | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-1491755 | slice_station__t23 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t23-3779224 | slice_station__t23 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1210355 | slice_station__t25 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1262516 | slice_station__t25 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-799194 | slice_station__t25 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3642/3642 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1074926 | slice_station__t50 | 3_3_place_gp | 0.2 | overflow best 0.1997 last 0.1997 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1209007 | slw_fe_v1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1261828 | hd_lep0N_w | 4_2_tapbal_grt | 1.6 | last meaningful line 1.3 h ago (56/87 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1275137 | hd_lep0N_w | 4_2_tapbal_grt | 1.6 | last meaningful line 1.3 h ago (56/90 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1560560 | hd_lep0N_w | 4_2_tapbal_grt | 1.4 | last meaningful line 1.0 h ago (56/87 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1790688 | hd_lep0N_w | 4_2_tapbal_grt | 1.3 | last meaningful line 0.8 h ago (56/71 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2043275 | hd_lep0N_w | 4_2_tapbal_grt | 1.1 | last meaningful line 0.5 h ago (56/70 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2352146 | hd_lep0N_w | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2380582 | hd_lep0N_w | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (56/65 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2484864 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (56/65 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_ft-1580989 | kv3_io_ft | 5_2_route | 1.4 | drt_violations best 11772 last 11772 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-serdes__t2-2791229 | serdes__t2 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9456 last 0.9462 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (19305/19305 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | postcts_gate_TT | 6.0 | last meaningful line -0.0 h ago (68093/68093 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1365061 | slice_station__t26 | postcts_gate_FF | 1.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1530215 | slice_station__t26 | hat_gate_after_TT | 1.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1934394 | slice_station__t26 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-1971459 | slice_station__t26 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2046120 | slice_station__t26 | tt_setup_repair_grt | 1.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-2128384 | slice_station__t26 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (639/670 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 5_1_grt | 7.1 | last meaningful line 0.2 h ago (280/1286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 5_1_grt | 6.5 | repair_TNS best 80619.6 last 80619.6 rows 6 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 5_1_grt | 6.5 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 5.3 | last meaningful line 0.2 h ago (12396/12396 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 5_2_route | 6.5 | drt_violations best 62812 last 62812 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | postcts_gate_FF | 6.1 | last meaningful line 0.0 h ago (85161/85161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3213794 | slw_su_c | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3464327 | slw_su_c | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-3362806 | tt_ctlm | 3_3_place_gp | 0.2 | last meaningful line -0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2848631-29485 | 2848631 | deck_pin | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2853169-4189 | 2853169 | macros_only_0 | 0.6 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3001530-10262 | 3001530 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3080620-6236 | 3080620 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 4.1 | last meaningful line 3.5 h ago (273/1358 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | blkdrc-ctx-D | blkdrc-ctx-D | D.otrun | 2.4 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q00__cl870de686-2003990 | cbf_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 143 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-hd_ctl_n-1906051 | hd_ctl_n | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2281/2281 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_host_e-2027005 | hd_host_e | 5_2_route | 2.7 | drt_violations best 62 last 62 rows 5 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-732280 | hd_serdes | 3_3_place_gp | 0.7 | overflow best 0.1573 last 0.1573 rows 48 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v8e-1819322 | kv3_pv_v8e | tt_setup_repair | 2.9 | repair_TNS best 299.934 last 299.934 rows 33 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-2082486 | ot_s81sl_kv_leaf__t5 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1312178 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.5 | overflow best 0.6212 last 0.6212 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-phy_serdes_b-4137563 | phy_serdes_b | hat_gate_after_TT | 1.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3001711 | serdes__t12 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (281/1287 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1376089 | serdes__t13 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1107942 | serdes__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | postcts_gate_FF | 4.2 | last meaningful line 0.0 h ago (781/781 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1936169 | sle_st_a_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | postcts_gate_FF | 4.2 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-1924544 | slice_station__t27 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1956799 | slice_station__t40 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9982 last 0.9982 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-slice_station__t44-1955034 | slice_station__t44 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t50__cl39451317-1834953 | slice_station__t50 | 3_3_place_gp | 0.2 | overflow best 0.2123 last 0.2123 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slice_station__t6__cl0755c26e-1958574 | slice_station__t6 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (10610/10610 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | generate_abstract | 19.8 | last meaningful line 0.3 h ago (30/30 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__cla2a78701-2155057 | slw_su_l1 | 2_1_floorplan | 0.0 | repair_Viol best 1522 last 1522 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | kvst-grtonly-kv3_pv-2183757 | kvst-grtonly-kv3_pv | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v4e-2005753 | kvst-grtonly-kv3_pv_v4e | 5_1_grt | 2.7 | last meaningful line 2.3 h ago (201/206 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-2896755 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 2.1 | last meaningful line 1.8 h ago (200/209 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-99090 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 1.1 | last meaningful line 0.8 h ago (203/210 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | lecr4-hn-5f0a6e959a94 | lecr4-hn-5f0a6e959a94 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-hn-871b33821849 | lecr4-hn-871b33821849 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc2 | otc-1259931-24469 | 1259931 | shorts | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | otc-1273963-15280 | 1273963 | run | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | otc-1719872-4065 | 1719872 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | otc-1773433-6670 | 1773433 | macros_only_0 | 0.2 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1965501-2768 | 1965501 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_2_route | 3.1 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_2_route | 3.1 | last meaningful line 0.0 h ago (263/264 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (269/270 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | so_1961580_ff_84801 | so_1961580_ff_84801 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_1961580_tt_84801 | so_1961580_tt_84801 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1729959 | coll_core | 2_1_floorplan | 0.2 | repair_Viol best 1485 last 1485 rows 548 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | abstract_exact | 5.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v3-1322529 | kv3_hgi_v3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.2168 last 0.2168 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1138025 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-839407 | kv3_pv_v12 | 3_3_place_gp | 0.7 | overflow best 0.5317 last 0.5358 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | tt_setup_repair_grt | 6.3 | repair_Viol best 868 last 868 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1252085 | ot_s81sl_leaf__t27 | tt_setup_repair | 0.5 | repair_Violations best 1210 last 1210 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1754836 | ot_s81sl_leaf__t27 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3721/3721 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | pregrt_ff_hold | 6.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 2.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | postcts_gate_FF | 7.9 | last meaningful line 0.1 h ago (768/768 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 5_2_route | 8.7 | drt_violations best 101146 last 101146 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_2_route | 7.1 | drt_violations best 12864 last 12864 rows 3 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_2_route | 7.1 | drt_violations best 13269 last 13269 rows 3 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1371570 | sle_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6211/6211 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv4242de79-1844383 | sle_st_a_v2 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | abstract_exact | 5.9 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t42__clcf44e680-1437443 | slice_station__t42 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t45-1998938 | slice_station__t45 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | postcts_gate_TT | 7.1 | last meaningful line -0.0 h ago (76295/76295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | tt_setup_repair | 6.3 | repair_TNS best 570340 last 570340 rows 1171 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 5_1_grt | 6.6 | last meaningful line 0.7 h ago (260/1268 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1852203 | slw_st_a_v1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__cl9f076a5c-1495596 | slw_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7663/7663 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1645480 | slw_st_b_v1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (3606/3606 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (1250/1250 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | postcts_gate_FF | 5.9 | last meaningful line 0.1 h ago (1071/1071 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | eco2-base-1297552 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3876351_ff_28221 | so_3876351_ff_28221 | signoff | 1.3 |  | NO-DATA: empty log |  |
| epyc7 | so_3876351_tt_28221 | so_3876351_tt_28221 | signoff | 1.3 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q00_s2-152494 | cbf_q00_s2 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-4049233 | kv3_pc_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-3818587 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8508 last 8508 rows 1240 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-35031 | sle_ctl | 2_1_floorplan | 0.2 | repair_Viol best 2599 last 2599 rows 14 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1854/1915 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | postcts_gate_TT | 7.0 | last meaningful line 0.1 h ago (768/768 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 5_2_route | 7.0 | drt_violations best 82071 last 82071 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | abstract_exact | 7.4 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | 5_1_grt | 6.5 | last meaningful line 0.3 h ago (1187/1241 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | postcts_gate_FF | 6.7 | last meaningful line 0.3 h ago (89784/89784 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_2_route | 5.8 | drt_violations best 20440 last 20440 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t26-4096001 | slice_station__t26 | 3_3_place_gp | 0.3 | last meaningful line -0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t8-4093940 | slice_station__t8 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | tt_setup_repair | 6.0 | repair_TNS best 250357 last 250357 rows 844 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 5_2_route | 6.9 | drt_violations best 63827 last 63827 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-172695 | slw_st_a_v1 | 2_1_floorplan | 0.1 | repair_Viol best 2328 last 2328 rows 880 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (268/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | postcts_gate_TT | 6.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 5_1_grt | 5.8 | last meaningful line 0.3 h ago (1999/2031 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__clcc9d0155-3979359 | slw_su_l1 | 3_3_place_gp | 0.3 | overflow best 0.0982 last 0.0982 rows 51 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.2 | last meaningful line 2.5 h ago (45/45 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | eco2-base-1298484 | eco2-base | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-hn-bc0bf8d41139 | lecr4-hn-bc0bf8d41139 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-hn-d7634e345491 | lecr4-hn-d7634e345491 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-487415-3210 | 487415 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q01-1952168 | cbf_q01 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q01_s2-946836 | cbf_q01_s2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 5_2_route | 5.8 | last meaningful line 0.1 h ago (283/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-944639 | cbn_q11 | 3_3_place_gp | 0.5 | overflow best 0.2639 last 0.2639 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-cbx_q10__cl89936551_h-950477 | cbx_q10 | 3_3_place_gp | 0.5 | overflow best 0.2465 last 0.2465 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1192603 | kv3_pc_v1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1e-1437108 | kv3_pv_v1e | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8039 last 0.8039 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-1192047 | kv3_pv_v4 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (6866/6866 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1194994 | kv3_pv_v4 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6548/6549 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1296295 | kv3_pv_v4 | 4_1_cts | 0.3 | repair_Viol best 755 last 755 rows 3 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-1707189 | kv3_pv_v4 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-857190 | kv3_pv_v4 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6700/6700 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1295548 | kv3_pv_v8e | 3_1_place_gp_skip_io | 0.3 | overflow best 0.3921 last 0.3921 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1323656 | kv3_pv_v8e | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6026/6026 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1192983 | ot_s81sl_leaf__t12 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1439085 | ot_s81sl_leaf__t12 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2597162 | ot_s81sl_leaf__t12 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (11257/11257 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2710585 | ot_s81sl_leaf__t12 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (11226/11226 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2868389 | ot_s81sl_leaf__t12 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (11268/11268 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_fe_v2-1588131 | sle_fe_v2 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | postcts_gate_TT | 6.7 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | postcts_gate_TT | 6.7 | last meaningful line 0.1 h ago (94831/94831 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 7.1 | grt_hold_TNS best 198190 last 198190 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (2171/2188 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 5_2_route | 6.3 | drt_violations best 83899 last 83899 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_2_route | 6.3 | drt_violations best 90051 last 90051 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 5_1_grt | 6.0 | repair_TNS best 1.515 last 1.515 rows 14 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | lecr4-hn-160e7f2877d1 | lecr4-hn-160e7f2877d1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-hn-963f0492a10e | lecr4-hn-963f0492a10e | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 6.2 |  | NO-DATA: no log found |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 4.4 | repair_Violations best 88 last 106 rows 60 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | generate_abstract | 5.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v5-2700641 | kv3_hgi_v5 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2290594 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 1.3 h ago (43/43 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3508918 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.711 last 0.711 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_sys_c-1486800 | kv3_sys_c | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5937/5937 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-native59-3503591 | native59 | 5_1_grt | 6.5 | last meaningful line 0.1 h ago (1844/1858 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2528008 | serdes__t12 | 3_3_place_gp | 1.2 | overflow best 0.2742 last 0.2742 rows 108 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | postcts_gate_TT | 7.3 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | postcts_gate_TT | 7.7 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | postcts_gate_TT | 6.9 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | postcts_gate_TT | 6.7 | last meaningful line -0.0 h ago (84865/84865 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-2122240 | sle_su_c | 3_3_place_gp | 1.4 | overflow best 0.1999 last 0.1999 rows 41 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | pregrt_ff_hold | 4.2 | repair_TNS best 45071.6 last 45071.6 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slw_fw_v3-2029989 | slw_fw_v3 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | postcts_gate_FF | 6.7 | last meaningful line 0.1 h ago (2180/2180 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | postcts_gate_FF | 6.3 | last meaningful line 0.1 h ago (514/514 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_2_route | 6.0 | drt_violations best 90029 last 90029 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | lecr4-hn-e161ac9cd3fa | lecr4-hn-e161ac9cd3fa | - | 1.1 |  | NO-DATA: no log found |  |
| intel1 | lecr4-hn-eb835fea35cd | lecr4-hn-eb835fea35cd | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 6.1 |  | NO-DATA: no log found |  |
| intel1 | otc-831742-21866 | 831742 | signoff | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-eng__t1-2003527 | eng__t1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-3879905 | kv3_hgi_v1 | tt_setup_repair | 0.9 | repair_Viol best 320 last 320 rows 158 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v2__cle0015330-171832 | kv3_hgi_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3883/3883 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v6-771980 | kv3_hgi_v6 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v7-640241 | kv3_hgi_v7 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1797969 | kv3_hub_C | 2_1_floorplan | 1.8 | last meaningful line 1.0 h ago (1426/1426 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-897518 | kv3_hub_Eo | 3_3_place_gp | 1.3 | overflow best 0.1185 last 0.2195 rows 117 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-2791977 | kv3_hub_Wi | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 3_3_place_gp | 4.2 | overflow best 0.0985 last 0.0985 rows 47 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor_v1-2251496 | kv3_io_cor_v1 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (262/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1579328 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 1.5 h ago (42/42 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1274160 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 1.5 h ago (42/42 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-285144 | kv3_pc_v1 | 3_4_place_resized | 2.0 | last meaningful line 0.1 h ago (377/377 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-2372384 | kv3_pv_v2n | 4_1_cts | 1.7 | repair_Viol best 6778 last 6778 rows 396 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5ne-179553 | kv3_pv_v5ne | 3_3_place_gp | 0.8 | overflow best 0.4871 last 0.4871 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2587713 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.5 | overflow best 0.3266 last 0.3266 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t14-2237800 | serdes__t14 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t16-2427481 | serdes__t16 | 3_3_place_gp | 1.1 | overflow best 0.8289 last 0.829 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-sle_fw_v2__cl69f5e854-2663678 | sle_fw_v2 | 4_1_cts | 1.6 | repair_TNS best 665406 last 665406 rows 1065 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v1__cl67389ecd-154857 | sle_st_a_v1 | 3_3_place_gp | 0.2 | overflow best 0.4373 last 0.4628 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t28-3988911 | slice_station__t28 | 3_3_place_gp | 0.3 | overflow best 0.3126 last 0.3126 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t43-1819415 | slice_station__t43 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-132690 | slw_fw_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 19.1 | last meaningful line 4.8 h ago (4/4 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | so_625156_ff_67642 | so_625156_ff_67642 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_625156_tt_67642 | so_625156_tt_67642 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 8.2 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_2_route | 7.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 8.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | tt_setup_repair_grt | 6.9 | repair_Violations best 0 last 0 rows 41 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | 5_1_grt | 4.3 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slice_station__t26-1740682 | slice_station__t26 | 5_1_grt | 1.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slice_station__t26-1893295 | slice_station__t26 | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-serdes__t12-3707999 | serdes__t12 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 19.9 | drt_violations best 2917 last 17746 rows 18 | before-window best 4796, window best 2917 | PROGRESS: drt_violations improved 39.2 % in window |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | tt_setup_repair | 6.5 | repair_TNS best 0 last 0 rows 2704 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | tt_setup_repair_grt | 5.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 22.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 23.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | pregrt_ff_hold | 3.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | kvctscrash-fullcts-586016 | kvctscrash-fullcts | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t13-1942412 | serdes__t13 | pregrt_ff_hold | 1.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t15__cla3d02796-2726275 | serdes__t15 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 19.1 | drt_violations best 487 last 1158 rows 19 | before-window best 38376, window best 487 | PROGRESS: drt_violations improved 98.7 % in window |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | pregrt_ff_hold | 4.0 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 19.1 | drt_violations best 1 last 1 rows 47 | before-window best 527, window best 1 | PROGRESS: drt_violations improved 99.8 % in window |  |
