# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 9, 'NO-DATA': 14, 'YOUNG': 190, 'EXCLUDED': 1, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-1085416 | serdes__t12 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:10409 -> 10:5784 | GRT-LABEL: DESIGN-FAIL: overflow 5784 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 4.0 | grt rounds 5 overflow 5:10641 -> 10:5707 -> 15:3363 -> 20:2637 -> 25:1244 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 5_1_grt | 3.3 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 5_1_grt | 4.0 | grt rounds 2 overflow 5:93348 -> 10:12152 | GRT-LABEL: DESIGN-FAIL: overflow 12152 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:3196 -> 10:3205 | GRT-LABEL: DESIGN-FAIL: overflow 3205 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | clkbay_proof_hd_tile | clkbay_proof_hd_tile | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6177/6177 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-2749099 | cbn_q00 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | pregrt_ff_hold | 1.7 | repair_TNS best 234909 last 234909 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.1971 last 0.1971 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi_v7-1896187 | kv3_hgi_v7 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6564/6564 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v3-1899405 | kv3_pc_v3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8494 last 0.8519 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v1-1830409 | kv3_pv_v1 | 3_3_place_gp | 0.8 | overflow best 0.0998 last 0.0998 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3ne-2597173 | kv3_pv_v3ne | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t5-327528 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 1.9 | repair_TNS best 708072 last 708072 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | pregrt_ff_hold | 2.0 | repair_TNS best 100618 last 100618 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 1_2_yosys | 2.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (7493/7493 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | postcts_gate_TT | 1.9 | last meaningful line 0.0 h ago (24387/24387 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (655/661 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | pregrt_ff_hold | 1.9 | repair_TNS best 289331 last 289331 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (9135/9135 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 0.7 | last meaningful line 0.3 h ago (1436/1436 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 1.9 | last meaningful line 1.5 h ago (1514/1514 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-2569244-20747 | 2569244 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | clkbay_proof_kv3_hroot | clkbay_proof_kv3_hroot | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | die-integ-s81clk-A | die-integ-s81clk-A | tt_proof2 | 1.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | die-integ-s81clk-C | die-integ-s81clk-C | kit | 0.2 | last meaningful line 0.0 h ago (2441/2441 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 2.8 | repair_TNS best 162255 last 162255 rows 4 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-1142658 | cbn_q00 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 1.1 h ago (70/89 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 50310.7 last 50310.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 50310.7 last 50310.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 102174 last 102174 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | tt_setup_repair | 3.7 | repair_Violations best 16205 last 16213 rows 106 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | postplace_setup | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6e-402157 | kv3_pv_v6e | 3_3_place_gp | 0.7 | overflow best 0.1743 last 0.1743 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | 5_2_route | 2.9 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (6754/6754 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5584/5584 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | tt_setup_repair | 2.3 | repair_Remaining best 23383 last 23383 rows 202 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | eco-abs-1134720 | eco-abs | generate_abstract | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1052484-3436 | 1052484 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-329903-26749 | 329903 | deck_pin | 0.8 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 2_4_floorplan_pdn | 2.5 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_2_route | 4.4 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | abstract_exact | 4.6 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_2_route | 4.6 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-2150498 | kv3_hgi_v1 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (301/1305 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (304/1310 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | tt_setup_repair | 2.3 | repair_TNS best 403.847 last 403.847 rows 321 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v6n-2002730 | kv3_pv_v6n | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8751/8751 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.9579 last 0.9579 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (1294/1977 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | tt_setup_repair_grt | 4.4 | repair_Remaining best 417630 last 417630 rows 100 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | postcts_gate_TT | 2.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | postcts_gate_TT | 2.3 | last meaningful line -0.0 h ago (13979/13979 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | postcts_gate_FF | 2.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | 5_2_route | 2.3 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 5_2_route | 2.6 | drt_violations best 27595 last 27595 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair | 4.5 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drd_veh5_after_dense_drt | drd_veh5_after_dense_drt | drt | 0.2 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drdfull_full5_head_24ed_drt | drdfull_full5_head_24ed_drt | drt | 2.2 | last meaningful line 0.6 h ago (239/239 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-serdes--t12-dump-1902760 | serdes--t12-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (6763/6763 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 3_3_place_gp | 2.5 | overflow best 0.1587 last 0.1662 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-1711816 | cbf_q11 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3717/3717 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 5.0 | drt_violations best 4566 last 4566 rows 11 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1784805 | cbn_q01 | 2_1_floorplan | 0.1 | repair_Viol best 5868 last 5868 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (2029/2067 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | postcts_gate_FF | 4.6 | last meaningful line -0.0 h ago (7575/7575 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | 5_1_grt | 2.7 | last meaningful line 0.3 h ago (310/1314 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 3_3_place_gp | 3.0 | overflow best 0.2228 last 0.2228 rows 42 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (12830/12830 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-1125648 | kv3_pv_v4e | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-54113 | kv3_pv_v4e | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-4120892 | serdes__t13 | 3_4_place_resized | 1.3 | repair_Remaining best 103353 last 103353 rows 248 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t14-153360 | serdes__t14 | 3_3_place_gp | 1.2 | overflow best 0.1913 last 0.2119 rows 117 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-4098158 | serdes__t15 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-3855525 | serdes__t15 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t16-4165217 | serdes__t16 | 3_4_place_resized | 1.3 | repair_Remaining best 109478 last 109478 rows 240 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-20128 | serdes__t1 | 3_4_place_resized | 1.3 | repair_Remaining best 66707 last 66707 rows 257 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-67997 | serdes__t1 | 3_3_place_gp | 1.2 | overflow best 0.185 last 0.2773 rows 113 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-166855 | serdes__t3 | 3_3_place_gp | 1.2 | overflow best 0.4949 last 0.4949 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t4-174237 | serdes__t4 | 3_3_place_gp | 1.2 | overflow best 0.4224 last 0.4719 rows 99 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (8043/8043 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | hat_gate_before_FF | 2.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2007/2024 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (1769/1796 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-1921165 | slw_hc2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (1307/2044 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 3.7 | repair_TNS best 6122.98 last 6122.98 rows 4 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | kvtls-ctl-ctl-kv3_hg.eco-680762 | kvtls-ctl-ctl-kv3_hg.eco | repair | 0.9 | repair_Viol best 574 last 574 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvtls-ctl-eco2-kv3_hg.eco-1642123 | kvtls-ctl-eco2-kv3_hg.eco | repair | 0.2 | repair_Viol best 574 last 574 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvtls-ctl-nomacro-kv3_hg.eco-685288 | kvtls-ctl-nomacro-kv3_hg.eco | repair | 0.9 | repair_Viol best 574 last 574 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvtls-place-kv3_hg.place-3426 | kvtls-place-kv3_hg.place | 4_1_cts | 1.3 | repair_Violations best 543 last 561 rows 60 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 2_1_floorplan | 2.2 | last meaningful line 0.0 h ago (757/757 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-eng__t1-3095970 | eng__t1 | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (264/1273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 5_1_grt | 1.7 | repair_Remaining best 166462 last 166462 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-iqf__t1-341044 | iqf__t1 | tt_setup_repair | 1.2 | repair_Remaining best 48605 last 48605 rows 137 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4508/4508 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-2928937 | serdes__t12 | hold_gate | 1.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | postcts_gate_TT | 4.4 | last meaningful line 0.1 h ago (583/583 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.4 | last meaningful line 2.3 h ago (48/48 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.9 | last meaningful line 4.3 h ago (45/45 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.1 | last meaningful line 2.0 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-2000822 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.9476 last 0.9494 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9674 last 0.9674 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.9714 last 0.9714 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.6533 last 0.6533 rows 32 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9799 last 0.9799 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.4049 last 0.4049 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3230317 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9436 last 0.9436 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-base-233340 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | so_1844113_ff_91613 | so_1844113_ff_91613 | merged_gds_drc | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_1844113_tt_91613 | so_1844113_tt_91613 | merged_gds_drc | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | pregrt_ff_hold | 4.6 | repair_TNS best 81219.4 last 81219.4 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-1663080 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8089/8089 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 3.0 | repair_Violations best 2854 last 2869 rows 96 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 4.4 | last meaningful line 0.5 h ago (302/1309 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-65489 | kv3_hgi_v6 | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (309/1316 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_4_floorplan_pdn | 3.7 | last meaningful line 0.5 h ago (185/185 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4709/4709 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (10880/10880 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-729021 | kv3_pv_v7 | tt_setup_repair | 1.9 | repair_Viol best 1074 last 1074 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (6566/6566 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 3_3_place_gp | 2.7 | overflow best 0.2539 last 0.2539 rows 111 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1585187 | sle_ctl | 3_3_place_gp | 1.3 | overflow best 0.2013 last 0.3811 rows 52 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9270/9270 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (8772/8772 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (7092/7092 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | tt_setup_repair_grt | 2.9 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | postcts_gate_FF | 3.5 | last meaningful line -0.0 h ago (11698/11698 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 5_2_route | 3.5 | drt_violations best 23343 last 23343 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 3.3 | last meaningful line 0.2 h ago (12451/12451 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9464/9464 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | hat_gate_after_FF | 4.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (2150/2192 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | pregrt_ff_hold | 3.2 | repair_TNS best 14090.3 last 14090.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 4.4 | drt_violations best 140273 last 140273 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | pregrt_ff_hold | 0.7 | repair_TNS best 42652.9 last 42652.9 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-coll_core-840669 | coll_core | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-gunit__t1-1702366 | gunit__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | tt_setup_repair | 2.1 | repair_Viol best 660 last 660 rows 3 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | tt_setup_repair | 3.5 | repair_Viol best 695 last 695 rows 9 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5852/5852 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | tt_setup_repair | 1.7 | repair_Viol best 624 last 624 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | tt_setup_repair | 2.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (8155/8155 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-915538 | sle_hc0 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (7809/7810 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | hat_gate_before_FF | 2.9 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | postcts_gate_TT | 4.5 | last meaningful line 0.2 h ago (1042/1042 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1437312 | sle_st_b_v1 | 3_3_place_gp | 1.0 | overflow best 0.5243 last 0.5243 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (1970/2026 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | tt_setup_repair | 2.9 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | postcts_gate_FF | 3.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_2_route | 2.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | 5_2_route | 3.0 | last meaningful line 0.0 h ago (247/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | tt_setup_repair | 2.1 | repair_Remaining best 104288 last 104288 rows 136 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 3.3 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-734400 | slw_fe_v1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 5_1_grt | 2.0 | repair_Remaining best 16808 last 16808 rows 150 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | tt_setup_repair_grt | 2.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 2.0 | last meaningful line 1.1 h ago (1421/1421 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | kvtls-ctl-ctl-kv3_pve.eco-1596532 | kvtls-ctl-ctl-kv3_pve.eco | repair | 0.9 | repair_Viol best 185 last 185 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | kvtls-ctl-eco2-kv3_pve.eco-2512178 | kvtls-ctl-eco2-kv3_pve.eco | repair | 0.2 | repair_Viol best 185 last 185 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | kvtls-eco-kv3_pve.eco-955753 | kvtls-eco-kv3_pve.eco | repair | 1.3 | repair_Viol best 185 last 185 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | kvtls-pc-ctl-2524992 | kvtls-pc-ctl | 3_5_place_dp | 0.2 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | kvtls-pc-new-2525418 | kvtls-pc-new | 3_4_place_resized | 0.2 | last meaningful line 0.1 h ago (383/383 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | qc-tteco-probeA | qc-tteco-probeA | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | qc-tteco-probeB | qc-tteco-probeB | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | ap-ageom-kw-kv3-pv-v7e-dump-3507630 | kv3-pv-v7e-dump | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (9047/9047 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v2__cl2862d491-1821050 | kv3_hgi_v2 | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (300/1308 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-3391563 | kv3_hgi_v4 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5218/5218 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3427064 | kv3_hgi_v8 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6368/6368 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6630/6630 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | 5_2_route | 2.0 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.7 | overflow best 0.3077 last 0.5271 rows 919 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.4 | last meaningful line 1.0 h ago (49/49 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.6 | overflow best 0.8258 last 0.8413 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.0 | last meaningful line 2.8 h ago (46/46 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.4 | last meaningful line 0.8 h ago (49/49 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-3131436-12326 | 3131436 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-191424 | kv3_pc_v1 | 3_3_place_gp | 1.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-eng__t1-4146879 | eng__t1 | tt_setup_repair_grt | 2.2 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 4_2_tapbal_grt | 2.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | 5_1_grt | 2.5 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-serdes__t16-611851 | serdes__t16 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-281172 | serdes__t1 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_1_grt | 2.5 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_1_grt | 2.9 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_1_grt | 2.9 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_1_grt | 4.3 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | kvtls-place-kv3_pve.place-1735851 | kvtls-place-kv3_pve.place | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 28 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-hd_host_e-3049098 | hd_host_e | tt_setup_repair_grt | 1.3 | repair_Violations best 0 last 0 rows 24 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1035513 | serdes__t15 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_1_grt | 2.0 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
