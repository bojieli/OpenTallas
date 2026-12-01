# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 8, 'YOUNG': 205, 'NO-DATA': 10, 'EXCLUDED': 1, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-eng__t1-4146879 | eng__t1 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:10717 -> 10:6902 | GRT-LABEL: DESIGN-FAIL: overflow 6902 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 3.5 | grt rounds 5 overflow 5:10641 -> 10:5707 -> 15:3363 -> 20:2637 -> 25:1244 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 5_1_grt | 2.8 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 3.9 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-1517543 | cbf_q01 | 3_3_place_gp | 0.6 | overflow best 0.5546 last 0.5546 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5358/5358 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8146/8146 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1482299 | cbn_q11 | 3_3_place_gp | 0.6 | overflow best 0.2822 last 0.2822 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi_v7-1896187 | kv3_hgi_v7 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v3-1899405 | kv3_pc_v3 | port_bind | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_pv_v1-1830409 | kv3_pv_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t5-327528 | ot_s81sl_kv_leaf__t5 | tt_setup_repair | 1.4 | repair_Violations best 37 last 37 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | tt_setup_repair | 1.4 | repair_TNS best 3167.4 last 3167.4 rows 250 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (9986/9986 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | tt_setup_repair | 1.5 | repair_Remaining best 231831 last 231831 rows 192 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7321/7322 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (4334/4335 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (9012/9012 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-400222 | slw_hc2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 0.2 | last meaningful line 0.0 h ago (1428/1428 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 1.4 | last meaningful line 1.0 h ago (1514/1514 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-1165957-31079 | 1165957 | parent_only_1 | 0.9 | last meaningful line -0.0 h ago (1241/1241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81svc-census-svc_hi_dsdv_svc_rs__t1 | s81svc-census-svc_hi_dsdv_svc_rs__t1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81svc-census-svc_hi_dsdv_svc_rs__t2_att | s81svc-census-svc_hi_dsdv_svc_rs__t2_att | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81svc-census-svc_hi_dsdv_svc_rs__t5 | s81svc-census-svc_hi_dsdv_svc_rs__t5 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81svc-census-svc_hi_dsdv_svc_rs__t5_att | s81svc-census-svc_hi_dsdv_svc_rs__t5_att | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81svc-census-svc_hi_dsdv_svc_rs__t6 | s81svc-census-svc_hi_dsdv_svc_rs__t6 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | die-integ-s81clk-A | die-integ-s81clk-A | kit | 0.6 | last meaningful line 0.0 h ago (10540/10540 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | die-integ-s81clk-B | die-integ-s81clk-B | gate2 | 0.6 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 2.3 | repair_TNS best 175269 last 175269 rows 4 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-43290 | cbn_q00 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.6 h ago (70/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 50310.7 last 50310.7 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 50310.7 last 50310.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 1.0 h ago (71/98 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 102174 last 102174 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 4_2_tapbal_grt | 1.8 | last meaningful line 0.5 h ago (58/62 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | tt_setup_repair | 3.2 | repair_Viol best 43 last 43 rows 29 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1971842 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1963846 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1957689 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-3107420 | kv3_pv_v4ne | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6e-402157 | kv3_pv_v6e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | postcts_gate_TT | 2.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_2_route | 2.4 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (6701/6701 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (4374/4374 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 3.6 |  | NO-DATA: no log found |  |
| epyc13 | eco2-fin-436449 | eco2-fin | 6_report | 0.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-329903-26749 | 329903 | parent_only_1 | 0.3 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | pregrt_ff_hold | 2.0 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | 5_2_route | 3.9 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | 5_2_route | 4.1 | drt_violations best 5622 last 5622 rows 3 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_2_route | 4.1 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (304/306 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | tt_setup_repair | 1.8 | repair_TNS best 5441.78 last 5441.78 rows 89 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v6n-2002730 | kv3_pv_v6n | 4_1_cts | 1.1 | repair_Viol best 2859 last 2859 rows 985 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t12-1085416 | serdes__t12 | pregrt_ff_hold | 1.9 | repair_TNS best 10748.1 last 10748.1 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 1_2_yosys | 1.8 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (1295/2027 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (1601/1628 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | 5_2_route | 1.8 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 5_2_route | 2.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (12664/12664 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | tt_setup_repair | 3.9 | repair_TNS best 26280.6 last 26280.6 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | drd_veh4_after_dense_drt | drd_veh4_after_dense_drt | drt | 0.3 | last meaningful line 0.2 h ago (378/378 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | drd_veh4_before_dense_drt | drd_veh4_before_dense_drt | drt | 0.3 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | drdfull_full5_head_24ed_drt | drdfull_full5_head_24ed_drt | drt | 1.7 | last meaningful line 0.2 h ago (239/239 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | pregrt_ff_hold | 2.2 | repair_TNS best 68139 last 68139 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | pregrt_ff_hold | 2.0 | repair_Violations best 431 last 440 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-355998 | cbf_q11 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 4.5 | drt_violations best 6580 last 6580 rows 9 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (282/1292 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | hat_gate_before_FF | 2.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | postcts_gate_TT | 4.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 3_3_place_gp | 2.5 | last meaningful line 0.2 h ago (526/526 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1685529 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1594580 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 3_5_place_dp | 2.4 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-319579 | kv3_pv_v12e | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-1125648 | kv3_pv_v4e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4e-54113 | kv3_pv_v4e | 3_3_place_gp | 0.7 | overflow best 0.1921 last 0.1921 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | 5_1_grt | 3.5 | last meaningful line 0.5 h ago (283/1291 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-91014 | serdes__t12 | 3_3_place_gp | 0.7 | overflow best 0.4283 last 0.4283 rows 90 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t13-4120892 | serdes__t13 | 3_2_place_iop | 0.8 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-153360 | serdes__t14 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7954 last 0.7954 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-4098158 | serdes__t15 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.3502 last 0.3502 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-3855525 | serdes__t15 | 3_3_place_gp | 1.0 | overflow best 0.8598 last 0.8598 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t16-4165217 | serdes__t16 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.306 last 0.306 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-20128 | serdes__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.4945 last 0.4945 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-67997 | serdes__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7053 last 0.7053 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t2-3693144 | serdes__t2 | 3_3_place_gp | 1.0 | overflow best 0.4329 last 0.4329 rows 84 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-166855 | serdes__t3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.946 last 0.9591 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t4-174237 | serdes__t4 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9331 last 0.9418 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (8013/8013 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (1987/2004 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | hat_gate_before_FF | 1.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | hat_gate_before_FF | 2.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (1303/1681 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | hat_gate_before_TT | 2.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 3.2 | repair_TNS best 9640.2 last 9640.2 rows 4 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | eco2-base-738040 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | kvtls-ctl-ctl-kv3_hg.eco-680762 | kvtls-ctl-ctl-kv3_hg.eco | repair | 0.4 | repair_Violations best 27928 last 27928 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | kvtls-ctl-nomacro-kv3_hg.eco-685288 | kvtls-ctl-nomacro-kv3_hg.eco | repair | 0.4 | repair_Violations best 27928 last 27928 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | kvtls-eco-kv3_hg.eco-4175710 | kvtls-eco-kv3_hg.eco | repair | 0.8 | repair_Violations best 27928 last 27928 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | kvtls-place-kv3_hg.place-3426 | kvtls-place-kv3_hg.place | 4_1_cts | 0.8 | repair_Violations best 962 last 1076 rows 71 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-eng__t1-3095970 | eng__t1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | pregrt_ff_hold | 1.2 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-iqf__t1-341044 | iqf__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (3494/3494 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-611851 | serdes__t16 | 4_1_cts | 0.6 | repair_Viol best 909 last 909 rows 548 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | hat_gate_after_FF | 3.9 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.9 | last meaningful line 1.8 h ago (48/48 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.4 | last meaningful line 3.8 h ago (45/45 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.2 | last meaningful line 1.8 h ago (48/48 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 4.4 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.6 | last meaningful line 1.5 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-2000822 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.3 | repair_Viol best 4033 last 4033 rows 1227 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.4 | last meaningful line 0.0 h ago (1516/1516 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.7 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 1.3 | repair_Viol best 4029 last 4029 rows 1166 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9651 last 0.9651 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3230317 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.2 | repair_Viol best 4037 last 4037 rows 1002 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 1.3 | last meaningful line 0.1 h ago (1521/1521 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | eco-abs-1142917 | eco-abs | generate_abstract | 0.3 | last meaningful line 0.1 h ago (41/41 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | eco2-base-233340 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | pregrt_ff_hold | 4.1 | repair_TNS best 11240 last 11240 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-1663080 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7861/7861 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 2.5 | repair_TNS best 5813.72 last 5813.72 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3453573 | kv3_hgi_v5 | 5_1_grt | 2.4 | last meaningful line 1.0 h ago (305/1315 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-65489 | kv3_hgi_v6 | 5_1_grt | 1.8 | last meaningful line 0.3 h ago (309/1313 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_4_floorplan_pdn | 3.2 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (10307/10307 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-729021 | kv3_pv_v7 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7398/7398 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | pregrt_ff_hold | 2.3 | repair_TNS best 753.798 last 753.798 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6200/6200 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.9369 last 0.9442 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1585187 | sle_ctl | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7949 last 0.7949 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8939/8939 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (8723/8723 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (7006/7006 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_1_grt | 2.4 | repair_Remaining best 405609 last 405609 rows 54 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | hat_gate_after_FF | 3.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 2.8 | last meaningful line 0.3 h ago (12420/12420 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (9367/9368 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (1041/1047 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_1_grt | 1.4 | repair_Remaining best 63797 last 63797 rows 90 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_1_grt | 3.8 | last meaningful line 0.2 h ago (160/160 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | tt_setup_measure | 2.7 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 3.9 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5408/5408 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1318436 | cbx_q10 | 3_3_place_gp | 0.6 | overflow best 0.1947 last 0.1947 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-coll_core-840669 | coll_core | 3_3_place_gp | 0.9 | overflow best 0.4547 last 0.4547 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-gunit__t1-1702366 | gunit__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7493 last 0.7516 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_5_place_dp | 3.4 | last meaningful line 1.5 h ago (42/42 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t32-789783 | ot_s81sl_leaf__t32 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (8094/8094 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-915538 | sle_hc0 | 3_3_place_gp | 0.8 | overflow best 0.5433 last 0.5433 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (7585/7585 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (2145/2151 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | postcts_gate_TT | 4.0 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1437312 | sle_st_b_v1 | 1_synth | 0.5 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (1317/1926 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (7247/7247 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (630/636 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | postcts_gate_FF | 2.5 | last meaningful line 0.0 h ago (567/567 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (4016/4016 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-734400 | slw_fe_v1 | 3_3_place_gp | 0.9 | overflow best 0.099 last 0.099 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (1308/2019 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 1.5 | last meaningful line 0.6 h ago (1421/1421 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | eco2-base-166121 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel1 | kvtls-ctl-ctl-kv3_pve.eco-1596532 | kvtls-ctl-ctl-kv3_pve.eco | eco_repair | 0.4 | repair_TNS best 657.825 last 657.825 rows 168 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | kvtls-eco-kv3_pve.eco-955753 | kvtls-eco-kv3_pve.eco | eco_repair | 0.8 | repair_TNS best 657.825 last 657.825 rows 168 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | kvtls-place-kv3_pve.place-1735851 | kvtls-place-kv3_pve.place | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8935/8935 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-gunit__t1-3126796 | gunit__t1 | 3_5_place_dp | 2.1 | last meaningful line 1.5 h ago (49/49 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-hd_host_e-3049098 | hd_host_e | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (259/1287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v2__cl2862d491-1821050 | kv3_hgi_v2 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (286/299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-3391563 | kv3_hgi_v4 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4973/4973 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3427064 | kv3_hgi_v8 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (6292/6292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5n-3046614 | kv3_pv_v5n | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5ne-1152760 | kv3_pv_v5ne | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7e-1482388 | kv3_pv_v7e | 3_4_place_resized | 1.7 | last meaningful line 0.3 h ago (320/320 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3396960 | kv3_pv_v8 | 3_4_place_resized | 0.7 | repair_Remaining best 83668 last 83668 rows 106 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1035513 | serdes__t15 | 4_1_cts | 0.4 | repair_Viol best 150 last 150 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2092586 | sle_hc0 | 3_3_place_gp | 1.0 | overflow best 0.0987 last 0.0987 rows 52 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (554/573 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (274/276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.2 | overflow best 0.3077 last 0.5043 rows 761 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.9 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2633201 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (477/477 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.5 | last meaningful line 2.3 h ago (46/46 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.9 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-191424 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-2150498 | kv3_hgi_v1 | pregrt_ff_hold | 1.0 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 5_1_grt | 1.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 5_1_grt | 1.8 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | tt_setup_repair | 1.7 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t12-2928937 | serdes__t12 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-281172 | serdes__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_1_grt | 2.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_1_grt | 2.4 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_1_grt | 1.5 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 5_1_grt | 2.4 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | tt_setup_repair | 1.6 | repair_TNS best 0 last 0 rows 66 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | tt_setup_repair | 3.0 | repair_TNS best 0 last 0 rows 479 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_1_grt | 1.6 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
