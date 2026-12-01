# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 7, 'NO-DATA': 13, 'YOUNG': 206, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-eng__t1-4146879 | eng__t1 | 5_1_grt | 1.2 | grt rounds 2 overflow 5:10717 -> 10:6902 | GRT-LABEL: DESIGN-FAIL: overflow 6902 at round 10 > 1000 |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:6157 -> 10:1743 | GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 3.0 | grt rounds 4 overflow 5:10641 -> 10:5707 -> 15:3363 -> 20:2637 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 5_1_grt | 2.3 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:6460 -> 10:3393 | GRT-LABEL: DESIGN-FAIL: overflow 3393 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-1517543 | cbf_q01 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-cbf_q01_s2-322049 | cbf_q01_s2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7675/7675 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1482299 | cbn_q11 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p2-138994 | kv3_hg_v1p2 | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-69313 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-407566 | kv3_pv_v2ne | 3_4_place_resized | 0.9 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t5-327528 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4524/4524 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7091/7091 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (9715/9715 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (3655/3655 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (4184/4184 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5187/5187 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-400222 | slw_hc2 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 0.9 | last meaningful line 0.5 h ago (1514/1514 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1165957-31079 | 1165957 | parent_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-bk_sel__t2-3301088 | bk_sel__t2 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-3329298 | bk_sel__t2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 6278.4 last 6278.4 rows 243 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/84 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 5181.73 last 5181.73 rows 287 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9987/9987 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1971842 | kv3_pc_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1963846 | kv3_pc_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.1 last 0.1 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.0992 last 0.0992 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1957689 | kv3_pc_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2881464 | kv3_pv_v3e | 3_3_place_gp | 0.8 | overflow best 0.0999 last 0.0999 rows 47 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-3107420 | kv3_pv_v4ne | 3_3_place_gp | 0.7 | overflow best 0.1985 last 0.1985 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v6ne-2691150 | kv3_pv_v6ne | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | hat_gate_before_FF | 1.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (1612/1616 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (6520/6520 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-3983477 | slw_su_l1 | 2_1_floorplan | 0.1 | repair_Viol best 1522 last 1522 rows 490 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | headlep0nr3-grtdump0-4021436 | headlep0nr3-grtdump0 | grtdump0 | 0.0 | last meaningful line 0.0 h ago (40/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | headlep0nr3-grtdump0-4045251 | headlep0nr3-grtdump0 | grtdump0 | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3995403-26021 | 3995403 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | tt_setup_repair | 1.5 | repair_TNS best 27239.9 last 27239.9 rows 203 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_2_route | 3.4 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-eng__t1-1149253 | eng__t1 | 5_1_grt | 1.3 | last meaningful line 0.5 h ago (265/1273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | 5_2_route | 3.6 | drt_violations best 49865 last 49865 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | postcts_gate_FF | 3.6 | last meaningful line -0.0 h ago (1097/1097 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-2150498 | kv3_hgi_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4180/4180 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | pregrt_ff_hold | 1.6 | repair_Violations best 967 last 967 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8469/8469 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-2002730 | kv3_pv_v6n | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | tt_setup_repair | 1.3 | repair_Remaining best 249098 last 249098 rows 177 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | pregrt_ff_hold | 3.4 | repair_TNS best 1441.19 last 1441.19 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1622/1629 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (1620/1624 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | tt_setup_repair_grt | 1.6 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (281/493 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (12516/12516 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (8842/8842 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | drd_veh2_before_drt | drd_veh2_before_drt | drt | 0.2 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drd_veh3_0.08_clk_drt | drd_veh3_0.08_clk_drt | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drd_veh3_0.08_dense_drt | drd_veh3_0.08_dense_drt | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drd_veh3_footprint_clk_drt | drd_veh3_footprint_clk_drt | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drd_veh3_footprint_dense_drt | drd_veh3_footprint_dense_drt | drt | 0.1 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drdfull_full5_head_24ed_drt | drdfull_full5_head_24ed_drt | drt | 1.2 | last meaningful line 0.8 h ago (237/237 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | so_2571857_ff_33098 | so_2571857_ff_33098 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_2571857_tt_33098 | so_2571857_tt_33098 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | pregrt_ff_hold | 1.7 | repair_TNS best 54153.4 last 54153.4 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.0982 last 0.0982 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | tt_setup_repair | 1.5 | repair_TNS best 3224.01 last 3224.01 rows 163 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-355998 | cbf_q11 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (4201/4201 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 4.0 | drt_violations best 8651 last 8651 rows 5 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | hat_gate_before_TT | 3.0 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | abstract_exact | 2.7 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (299/1305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | tt_setup_repair | 1.7 | repair_Violations best 11471 last 11471 rows 115 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 3_1_place_gp_skip_io | 2.0 | overflow best 0.6028 last 0.6028 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1685529 | kv3_pc_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1594580 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 3_5_place_dp | 2.4 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-54113 | kv3_pv_v4e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-91014 | serdes__t12 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-4120892 | serdes__t13 | 2_1_floorplan | 0.3 | repair_Viol best 142 last 142 rows 70 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t14-153360 | serdes__t14 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (501/501 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-4098158 | serdes__t15 | 2_1_floorplan | 0.3 | repair_Viol best 142 last 142 rows 31 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-3855525 | serdes__t15 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t16-4165217 | serdes__t16 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-20128 | serdes__t1 | 1_synth | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-67997 | serdes__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t2-3693144 | serdes__t2 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-166855 | serdes__t3 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (354/354 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t4-174237 | serdes__t4 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7911/7911 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (286/1293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_1_grt | 1.2 | repair_Remaining best 47756 last 47756 rows 117 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | pregrt_ff_hold | 1.7 | repair_TNS best 7854.19 last 7854.19 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 2.7 | repair_TNS best 14504.1 last 14504.1 rows 7 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | kvtls-eco-kv3_hg.eco-4175710 | kvtls-eco-kv3_hg.eco | eco_repair | 0.3 | repair_Violations best 33943 last 33943 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | kvtls-place-kv3_hg.place-3426 | kvtls-place-kv3_hg.place | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_4126806_ff_87808 | so_4126806_ff_87808 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | so_4126806_tt_87808 | so_4126806_tt_87808 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | tt_setup_repair | 1.2 | repair_TNS best 64069.1 last 64069.1 rows 230 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | hat_gate_after_FF | 3.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-eng__t1-3095970 | eng__t1 | tt_setup_repair | 0.8 | repair_TNS best 31930.8 last 31930.8 rows 123 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4106/4106 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-341044 | iqf__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 3_3_place_gp | 1.8 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-611851 | serdes__t16 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-281172 | serdes__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | pregrt_ff_hold | 1.5 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (268/1273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.4 | last meaningful line 1.3 h ago (48/48 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.9 | last meaningful line 3.3 h ago (45/45 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.7 | last meaningful line 1.3 h ago (48/48 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 3.9 | last meaningful line 2.5 h ago (50/50 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.1 | last meaningful line 1.0 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-2000822 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 1.2 | repair_Viol best 4033 last 4033 rows 868 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.8 | repair_Viol best 4033 last 4033 rows 324 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 0.9 | repair_Viol best 4036 last 4036 rows 505 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 1.2 | repair_Viol best 4036 last 4036 rows 1219 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 0.8 | repair_Viol best 4029 last 4029 rows 246 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 1.2 | last meaningful line 0.0 h ago (1515/1515 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3230317 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.7 | repair_Viol best 4037 last 4037 rows 74 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 0.8 | repair_Viol best 4029 last 4029 rows 551 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-base-233340 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | eco2-fin-3775744 | eco2-fin | 6_report | 0.5 | last meaningful line 0.3 h ago (106/106 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-306477-17885 | 306477 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | pregrt_ff_hold | 3.6 | repair_TNS best 11240 last 11240 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-1663080 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 2.0 | repair_Violations best 5805 last 5805 rows 78 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | tt_setup_repair_grt | 3.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3453573 | kv3_hgi_v5 | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (305/1312 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-65489 | kv3_hgi_v6 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 2.7 | last meaningful line 2.3 h ago (1426/1426 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-729021 | kv3_pv_v7 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (7264/7264 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (6030/6030 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 1_2_yosys | 1.7 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1585187 | sle_ctl | 2_1_floorplan | 0.3 | repair_Viol best 2599 last 2599 rows 534 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (8686/8686 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6632/6632 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (287/1295 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (12393/12393 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5420/5420 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | tt_setup_measure_grt | 3.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | pregrt_ff_hold | 3.3 | repair_TNS best 14090.3 last 14090.3 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | tt_setup_repair | 2.2 | repair_TNS best 42248.9 last 42248.9 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 3.4 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-1455872 | slw_su_l1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1318436 | cbx_q10 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| intel1 | dpkit-coll_core-840669 | coll_core | 2_1_floorplan | 0.4 | repair_Viol best 1485 last 1485 rows 788 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6301/6301 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (8063/8063 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-915538 | sle_hc0 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (7579/7579 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1318/2035 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | hat_gate_after_FF | 3.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (7211/7211 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | tt_setup_repair_grt | 1.1 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (602/621 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (3944/3944 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-734400 | slw_fe_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6832/6832 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 1.0 | last meaningful line 0.2 h ago (1421/1421 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | eco2-base-166121 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | kvtls-eco-kv3_pve.eco-955753 | kvtls-eco-kv3_pve.eco | eco_repair | 0.3 | repair_TNS best 2910.12 last 2910.12 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | kvtls-place-kv3_pve.place-957387 | kvtls-place-kv3_pve.place | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | otc-1079264-30959 | 1079264 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-gunit__t1-3126796 | gunit__t1 | 3_5_place_dp | 1.6 | last meaningful line 1.0 h ago (49/49 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-hd_host_e-3049098 | hd_host_e | tt_setup_repair | 0.3 | repair_TNS best 16564.1 last 16564.1 rows 86 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v2__cl2862d491-1821050 | kv3_hgi_v2 | tt_setup_repair | 0.5 | repair_Viol best 2 last 2 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v4-3391563 | kv3_hgi_v4 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3427064 | kv3_hgi_v8 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5948/5948 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4n-2103994 | kv3_pv_v4n | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-984715 | kv3_pv_v5e | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5n-3046614 | kv3_pv_v5n | 3_3_place_gp | 1.0 | overflow best 0.0988 last 0.0988 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v5ne-1152760 | kv3_pv_v5ne | 3_4_place_resized | 1.3 | last meaningful line 0.1 h ago (329/329 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7e-1482388 | kv3_pv_v7e | 3_3_place_gp | 1.2 | overflow best 0.099 last 0.099 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-3396960 | kv3_pv_v8 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7538 last 0.7986 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2092586 | sle_hc0 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2141 last 0.2141 rows 47 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (562/593 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7090/7090 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.7 | overflow best 0.3077 last 0.5148 rows 617 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.0 | last meaningful line 1.8 h ago (46/46 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_4_place_resized | 2.4 | repair_Remaining best 327602 last 327602 rows 117 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | 5_1_grt | 0.9 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t12-1085416 | serdes__t12 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 5_1_grt | 1.5 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | 5_1_grt | 1.3 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_1_grt | 1.7 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-serdes__t12-2928937 | serdes__t12 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_1_grt | 3.4 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 2.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair | 1.8 | repair_TNS best 0 last 0 rows 308 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | tt_setup_repair | 2.5 | repair_TNS best 0 last 0 rows 335 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
