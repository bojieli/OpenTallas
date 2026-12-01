# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 9, 'YOUNG': 167, 'NO-DATA': 12, 'EXCLUDED': 1, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-kv3_pv_v7-729021 | kv3_pv_v7 | tt_setup_repair | 3.4 | repair_TNS best 783.326 last 783.326 rows 518 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -464.59 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:24862 -> 10:1900 | GRT-LABEL: DESIGN-FAIL: overflow 1900 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 5.2 | grt rounds 1 overflow 5:50487 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:11918 -> 10:4046 | GRT-LABEL: DESIGN-FAIL: overflow 4046 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 5_1_grt | 5.5 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 4.3 | grt rounds 2 overflow 5:93348 -> 10:62945 | GRT-LABEL: DESIGN-FAIL: overflow 62945 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | pregrt_ff_hold | 1.4 | repair_TNS best 339697 last 339697 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (281/1288 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-eng__t1-4146879 | eng__t1 | postcts_gate_FF | 3.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v3-1899405 | kv3_pc_v3 | 3_5_place_dp | 2.2 | last meaningful line 0.3 h ago (41/41 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7365/7365 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-3839674 | ot_s81sl_leaf__t16 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t31-3960919 | ot_s81sl_leaf__t31 | 3_3_place_gp | 0.8 | last meaningful line 0.5 h ago (96/96 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-790333 | ot_s81sl_leaf__t39 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3829287 | ot_s81sl_leaf__t44 | 3_5_place_dp | 0.9 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-4068196 | ot_s81sl_leaf__t52 | 3_3_place_gp | 0.8 | overflow best 0.3818 last 0.411 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (280/1285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (5681/5681 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (7831/7831 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-467473 | sle_st_b_v1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (3610/3610 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | 5_2_route | 3.4 | drt_violations best 13129 last 13129 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_2_route | 3.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (1716/1732 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | tt_setup_repair | 3.4 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-803837 | slw_su_c | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 2.2 | last meaningful line 1.8 h ago (1436/1436 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 3.4 | last meaningful line 3.0 h ago (1514/1514 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-891443-29797 | 891443 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-891693-29978 | 891693 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-892002-28078 | 892002 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-892040-17964 | 892040 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | die-integ-s81clk-A2 | die-integ-s81clk-A2 | kit | 0.9 | last meaningful line 0.0 h ago (11550/11550 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | die-integ-s81clk-C2 | die-integ-s81clk-C2 | kit | 0.9 | last meaningful line 0.0 h ago (14899/14899 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | die-integ-s81clk-F | die-integ-s81clk-F | kit | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 4.3 | grt_hold_TNS best 123773 last 123773 rows 4 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.3 | last meaningful line 2.6 h ago (70/123 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | 5_1_grt | 3.8 | last meaningful line 0.2 h ago (3424/3492 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (1280/2284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 16016.7 last 16016.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | pregrt_ff_hold | 3.8 | repair_TNS best 4347.98 last 4347.98 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_Wo-2502324 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (11383/11383 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (8008/8008 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 5_2_route | 4.4 | last meaningful line 0.1 h ago (283/284 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_2_route | 4.4 | drt_violations best 21362 last 21362 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (7027/7027 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1691221 | slw_su_c | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (469/469 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | tt_setup_measure_grt | 1.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (7520/7520 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (11738/11738 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | pregrt_ff_hold | 3.8 | repair_TNS best 5922.47 last 5922.47 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v6n-2002730 | kv3_pv_v6n | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (9240/9240 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 5.5 | last meaningful line 5.0 h ago (263/1295 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (1295/1982 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | postcts_gate_TT | 5.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 5_2_route | 4.1 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 5_2_route | 4.1 | drt_violations best 18221 last 18221 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | abstract_exact | 3.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 5_2_route | 4.0 | drt_violations best 17362 last 17362 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | hat_gate_before_TT | 5.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | drd_veh8_B_v89_drt | drd_veh8_B_v89_drt | drt | 0.4 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | drd_veh8_Bshift_old_drt | drd_veh8_Bshift_old_drt | drt | 0.4 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | drdfull_DIE-INTEG-1201_drt_head_abut_ndr_drt | drdfull_DIE-INTEG-1201_drt_head_abut_ndr_drt | drt | 0.5 | last meaningful line 0.3 h ago (239/239 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | eco2-base-206423 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | otc-928976-5853 | 928976 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-928992-15804 | 928992 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-928993-23449 | 928993 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-929042-21533 | 929042 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | so_891739_ff_75635 | so_891739_ff_75635 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_891739_tt_75635 | so_891739_tt_75635 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (6464/6464 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 6.5 | drt_violations best 2512 last 2512 rows 14 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 5_2_route | 5.5 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 5_2_route | 4.0 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_2_route | 6.1 | drt_violations best 58840 last 58840 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 3_4_place_resized | 4.5 | last meaningful line 0.5 h ago (651/651 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (13460/13460 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (7256/7256 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | pregrt_ff_hold | 1.4 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | pregrt_ff_hold | 1.4 | repair_TNS best 14839.2 last 14839.2 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 4_1_cts | 0.6 | repair_Viol best 1964 last 1964 rows 90 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2624812 | sle_hc0 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | postcts_gate_TT | 3.8 | last meaningful line 0.0 h ago (42423/42423 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (282/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | postcts_gate_TT | 4.2 | last meaningful line -0.0 h ago (58741/58741 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-1921165 | slw_hc2 | 3_5_place_dp | 1.5 | last meaningful line -0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | postcts_gate_FF | 4.2 | last meaningful line 0.1 h ago (1037/1037 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 5.2 | repair_TNS best 180.075 last 180.075 rows 4 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | kvtls-cts-kv3_hg.place-2682732 | kvtls-cts-kv3_hg.place | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7239/7239 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (5575/5575 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-509372 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.6 | overflow best 0.3629 last 0.3629 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (285/627 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-341044 | iqf__t1 | tt_setup_repair_grt | 2.7 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 3_5_place_dp | 4.3 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | tt_setup_repair | 2.6 | repair_Viol best 39 last 39 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t16-611851 | serdes__t16 | tt_setup_repair | 2.6 | repair_Viol best 25 last 25 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-281172 | serdes__t1 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | postcts_gate_FF | 5.9 | last meaningful line 0.2 h ago (573/573 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (1324/2084 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.9 | last meaningful line 3.8 h ago (48/48 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 6.4 | last meaningful line 5.8 h ago (45/45 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.6 | last meaningful line 3.5 h ago (46/46 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.3 | overflow best 0.6357 last 0.6357 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.4 | overflow best 0.7563 last 0.7563 rows 25 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.7 | overflow best 0.3046 last 0.3498 rows 46 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 3.3 | overflow best 0.4452 last 0.4452 rows 35 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.7 | overflow best 0.3088 last 0.4197 rows 44 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.3 | overflow best 0.3815 last 0.3815 rows 37 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | eco-abs-1452751 | eco-abs | generate_abstract | 0.1 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | hat_gate_before_TT | 6.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 4.5 | last meaningful line 0.8 h ago (318/1324 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | hold_after_tt | 5.9 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_3_place_gp | 5.2 | overflow best 0.0966 last 0.0999 rows 90 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | tt_setup_repair | 2.4 | last meaningful line -0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | tt_setup_repair | 2.7 | repair_TNS best 276099 last 276099 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | pregrt_ff_hold | 3.2 | repair_TNS best 63.45 last 63.45 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (9721/9722 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | pregrt_ff_hold | 4.5 | repair_TNS best 6729.83 last 6729.83 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (267/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 3.5 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 6_report | 5.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 4.8 | last meaningful line 0.2 h ago (12664/12664 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 4_1_cts | 3.6 | last meaningful line 0.2 h ago (9873/9873 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | postcts_gate_FF | 5.2 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (287/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | postcts_gate_TT | 3.4 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (2268/2274 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 5.9 | drt_violations best 3717 last 3717 rows 4 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-279853-5879 | 279853 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | pregrt_ff_hold | 1.4 | repair_TNS best 283587 last 283587 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | pregrt_ff_hold | 5.0 | repair_TNS best 45371.6 last 45371.6 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | tt_setup_repair | 2.9 | repair_Violations best 171 last 183 rows 79 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (282/1286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (171/171 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (5427/5427 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | pregrt_ff_hold | 5.9 | repair_TNS best 30256.6 last 30256.6 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_1_grt | 5.9 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-3202339 | sle_su_c | 3_3_place_gp | 1.2 | overflow best 0.5011 last 0.5011 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_2_route | 4.5 | last meaningful line 0.3 h ago (269/270 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_2_route | 3.6 | last meaningful line 0.2 h ago (261/262 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_2_route | 4.5 | last meaningful line 0.3 h ago (261/262 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 4.8 | drt_violations best 15051 last 15051 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (109/109 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (2145/2192 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_c__cl92142dac-3181929 | slw_su_c | 3_3_place_gp | 1.2 | overflow best 0.2547 last 0.258 rows 34 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 3.5 | last meaningful line 2.6 h ago (1421/1421 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | eco2-base-3328384 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | kvtls-cts-kv3_pve.place-3834703 | kvtls-cts-kv3_pve.place | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6138/6138 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | kvtls-pc-ctl-2524992 | kvtls-pc-ctl | 3_5_place_dp | 1.7 | last meaningful line 1.5 h ago (42/42 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | kvtls-pc-new-2525418 | kvtls-pc-new | 3_5_place_dp | 1.7 | last meaningful line 1.3 h ago (67/67 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | clkbay_proof_kv3_hroot_ctl | clkbay_proof_kv3_hroot_ctl | kv3_hroot_odb | 1.3 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | clkbay_proof_kv3_hroot_run2 | clkbay_proof_kv3_hroot_run2 | kv3_hroot_odb | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-cbn_q00__cldbcda913-611162 | cbn_q00 | 3_3_place_gp | 0.8 | overflow best 0.4504 last 0.4504 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | tt_setup_repair | 2.7 | repair_TNS best 247173 last 247173 rows 566 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2e-315034 | kv3_pv_v2e | 3_3_place_gp | 1.0 | overflow best 0.1961 last 0.1961 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (7063/7063 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (7972/7972 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (9476/9476 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1035513 | serdes__t15 | tt_setup_repair | 2.4 | repair_TNS best 16644.6 last 16644.6 rows 54 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (9252/9252 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | 5_2_route | 3.5 | drt_violations best 13282 last 13282 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (2131/2180 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.2 | overflow best 0.3077 last 0.5163 rows 1295 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 4.9 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.5 | last meaningful line 4.3 h ago (46/46 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.9 | last meaningful line 2.3 h ago (49/49 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-191424 | kv3_pc_v1 | 3_5_place_dp | 2.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | pregrt_ff_hold | 1.4 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_1_grt | 3.4 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 3_5_place_dp | 3.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 4_1_cts | 3.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-2716175 | serdes__t15 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | pregrt_ff_hold | 4.2 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_1_grt | 4.4 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_1_grt | 4.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_1_grt | 3.6 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | kvtls-ctl-eco2-kv3_pve.eco-2512178 | kvtls-ctl-eco2-kv3_pve.eco | repair | 1.7 | repair_TNS best 0 last 0 rows 401 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
