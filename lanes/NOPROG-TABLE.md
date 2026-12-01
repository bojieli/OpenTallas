# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 6, 'YOUNG': 177, 'NO-DATA': 10, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:6157 -> 10:1743 | GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-1905639 | kv3_hgi_v2 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 2.5 | grt rounds 4 overflow 5:10641 -> 10:5707 -> 15:3363 -> 20:2637 | GRT-LABEL: DESIGN-FAIL: overflow 5707 at round 10 > 1000 |  |
| epyc7 | dpkit-cbn_q01__cld9ff4c40-3144592 | cbn_q01 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:1912 -> 10:1681 | GRT-LABEL: DESIGN-FAIL: overflow 1681 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi-4132048 | kv3_hgi | 5_1_grt | 2.9 | grt rounds 2 overflow 5:31634 -> 10:24421 | GRT-LABEL: DESIGN-FAIL: overflow 24421 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cle0015330-4138543 | kv3_hgi_v2 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:25602 -> 10:15817 | GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-322049 | cbf_q01_s2 | 3_3_place_gp | 0.4 | overflow best 0.4798 last 0.4798 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-eng__t1-3798270 | eng__t1 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (264/1271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-eng__t1-4146879 | eng__t1 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p2-138994 | kv3_hg_v1p2 | 3_3_place_gp | 0.6 | overflow best 0.533 last 0.533 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-69313 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.6 | overflow best 0.4587 last 0.4587 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi_v7-4168766 | kv3_hgi_v7 | 3_3_place_gp | 0.7 | overflow best 0.0994 last 0.0994 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Ei-3123145 | kv3_hub_Ei | 3_5_place_dp | 1.3 | last meaningful line 0.2 h ago (125/125 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-407566 | kv3_pv_v2ne | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1859 last 0.1859 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t5-327528 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-144744 | ot_s81sl_leaf__t6 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6850/6850 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-486468 | slice_station__t26 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (2553/2553 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3304/3304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3827/3827 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-400222 | slw_hc2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 0.4 | last meaningful line 0.1 h ago (1514/1514 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1020748-25344 | 1020748 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1028395-19792 | 1028395 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-3301088 | bk_sel__t2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7139 last 0.7139 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-bk_sel__t2-3329298 | bk_sel__t2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7278 last 0.7766 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3918/3918 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 30044.5 last 30044.5 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.1 h ago (71/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | tt_setup_repair | 0.7 | repair_TNS best 53382.3 last 53382.3 rows 67 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-2557604 | hd_lep0N | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (9916/9916 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2911018 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.0984 last 0.191 rows 124 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-2916926 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.0968 last 0.193 rows 125 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-2925444 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.0997 last 0.2242 rows 122 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-2984282 | hd_lep0N | 3_3_place_gp | 0.5 | overflow best 0.0988 last 0.0988 rows 118 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 4_2_tapbal_grt | 2.2 | last meaningful line 0.1 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1971842 | kv3_pc_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1963846 | kv3_pc_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2327646 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.621 last 0.621 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2325984 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.4932 last 0.4932 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1957689 | kv3_pc_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2881464 | kv3_pv_v3e | 3_3_place_gp | 0.6 | overflow best 0.5077 last 0.5077 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-3107420 | kv3_pv_v4ne | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6126 last 0.6126 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v6ne-2691150 | kv3_pv_v6ne | 3_3_place_gp | 0.7 | overflow best 0.0994 last 0.0994 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slice_station__t49-1843105 | slice_station__t49 | tt_setup_repair_grt | 1.4 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t50__cld84c9e24-1791195 | slice_station__t50 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (6353/6353 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-2601549 | tt_ctlm | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dproto-s81-c085_r3-otclk | dproto-s81-c085_r3-otclk | run_sta_B | 1.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | eco2-base-2670360 | eco2-base | - | 3.7 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-287859 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3736708-15657 | 3736708 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8313/8313 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl5cc92dfe-2758262 | cbn_q11 | hat_gate_after_TT | 2.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-eng__t1-1149253 | eng__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_ctl-2486580 | hd_ctl | 5_2_route | 3.1 | last meaningful line 0.1 h ago (265/266 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-2496056 | hd_lep0N_w | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (2055/2055 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-2510161 | hd_spn_end | 6_report | 3.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-900154 | kv3_hgi_v3 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7596/7596 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8290/8290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-2002730 | kv3_pv_v6n | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (9017/9017 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | tt_setup_measure | 2.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t38-903161 | slice_station__t38 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-1153396 | slice_station__t40 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t45-903901 | slice_station__t45 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (251/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-909708 | slice_station__t6 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (561/586 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (12512/12512 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (8726/8726 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | drdfull_full5_head_24ed_drt | drdfull_full5_head_24ed_drt | drt | 0.7 | last meaningful line 0.3 h ago (237/237 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1782702 | bk_sel__t2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7692/7692 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7198/7198 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 3.5 | drt_violations best 24096 last 24096 rows 3 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2078274 | cbx_q10 | pregrt_ff_hold | 1.0 | repair_TNS best 9438.72 last 9438.72 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-3833241 | coll_ft | 5_2_route | 2.2 | drt_violations best 18459 last 18459 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-hd_serdes-1534396 | hd_serdes | tt_setup_repair_grt | 3.1 | repair_Viol best 44 last 44 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-1743448 | kv3_hg | tt_setup_repair | 1.2 | repair_Violations best 68866 last 68866 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi-467892 | kv3_hgi | 5_1_grt | 1.8 | last meaningful line 1.0 h ago (299/1308 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1192556 | kv3_hub_Wi | 2_1_floorplan | 1.5 | last meaningful line 0.3 h ago (355/355 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1685529 | kv3_pc_v1 | 3_5_place_dp | 1.2 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1594580 | kv3_pc_v1 | 3_5_place_dp | 1.3 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1264696 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.1664 last 0.1664 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-146239 | kv3_pc_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-112014 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t2-3693144 | serdes__t2 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2452614 | sle_st_a_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7205/7205 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2427434 | sle_st_a_v2 | pregrt_ff_hold | 0.8 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4836/4836 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1713830 | slw_st_a_v1 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_1_grt | 2.2 | repair_Remaining best 45782 last 45782 rows 84 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | eco-abs-3753833 | eco-abs | generate_abstract | 0.0 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3213608-8857 | 3213608 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3758887-13686 | 3758887 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3776135-11099 | 3776135 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | phscan-2930190 | phscan | pregrt_ff_hold | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | ap-ageom-kw-serdes--t1--clb45db5be-dump-3803604 | serdes--t1--clb45db5be-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6075/6075 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-eng__t1-3095970 | eng__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3099/3099 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3113/3113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-419442 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.7691 last 0.7691 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-3996975 | seqhost__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-2928937 | serdes__t12 | 4_1_cts | 0.3 | repair_Viol best 885 last 885 rows 111 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7855/7855 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | hold_gate | 1.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3353891 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.8 h ago (48/48 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1369854 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.4 | last meaningful line 2.8 h ago (45/45 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1512210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (48/48 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1559942 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 3.4 | last meaningful line 2.0 h ago (50/50 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3814221 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.6 | last meaningful line 0.5 h ago (46/46 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t1-2000822 | svc_lo_dsdv_svc_rs__t1 | synth_odb_v | 0.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2922428 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (615/615 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2717511 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (635/635 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-1894584 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.7 | repair_Viol best 4036 last 4036 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t5-3037784 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1879688 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.7 | repair_Viol best 4117 last 4117 rows 249 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-3230317 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2946030 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (638/638 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | eco2-fin-3775744 | eco2-fin | 6_1_fill | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3056306_ff_84538 | so_3056306_ff_84538 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | so_3056306_tt_84538 | so_3056306_tt_84538 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (4698/4698 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3676839 | hd_mesh | tt_setup_repair | 3.1 | repair_TNS best 135.305 last 135.305 rows 1680 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 1.5 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3453573 | kv3_hgi_v5 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-65489 | kv3_hgi_v6 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6966/6967 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 2_1_floorplan | 2.2 | last meaningful line 1.8 h ago (1426/1426 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-803316 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1029434 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3794444 | kv3_pv_v2 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-729021 | kv3_pv_v7 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6849/6849 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair | 1.3 | repair_TNS best 979.989 last 979.989 rows 76 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-3744288 | serdes__t2 | tt_setup_repair | 1.2 | repair_TNS best 8710.7 last 8710.7 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8607/8607 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5966/5966 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | tt_setup_repair | 1.4 | repair_Violations best 44 last 44 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-2145825 | slice_station__t50 | tt_setup_repair_grt | 2.0 | last meaningful line 0.0 h ago (359/359 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t8-2137989 | slice_station__t8 | postcts_gate_FF | 2.0 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (12298/12298 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1682827 | slw_hc3 | tt_setup_repair | 2.2 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-75864 | slw_hc3 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (1041/1041 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7198/7198 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | hold_gate | 2.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (9705/9705 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 2.9 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1122784-25172 | 1122784 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-852187-23252 | 852187 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-781432 | kv3_pc_v1 | 3_5_place_dp | 2.4 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5734/5734 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | tt_setup_repair | 2.0 | repair_TNS best 739.214 last 739.214 rows 160 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-serdes__t14-227016 | serdes__t14 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (8016/8016 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (7525/7525 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (1324/2066 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | pregrt_ff_hold | 2.9 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7101/7101 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-3773638 | slice_station__t24 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-2272947 | slice_station__t29 | hat_gate_before_TT | 1.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3563/3563 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-1693116 | slice_station__t6 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (594/624 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6666/6666 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (9340/9340 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 0.5 | last meaningful line 0.2 h ago (1414/1414 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | eco2-base-166121 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | otc-3893843-31140 | 3893843 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-gunit__t1-3126796 | gunit__t1 | 3_5_place_dp | 1.1 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-461563 | kv3_pc_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-138267 | kv3_pc_v1 | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-118792 | kv3_pc_v1 | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1807239 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.4449 last 0.4449 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4n-2103994 | kv3_pv_v4n | 3_3_place_gp | 0.6 | overflow best 0.5327 last 0.5327 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v5e-984715 | kv3_pv_v5e | 3_3_place_gp | 0.8 | overflow best 0.2007 last 0.2007 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v5n-3046614 | kv3_pv_v5n | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7031 last 0.7031 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v5ne-1152760 | kv3_pv_v5ne | 3_3_place_gp | 0.8 | overflow best 0.478 last 0.478 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v7e-1482388 | kv3_pv_v7e | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2816230 | slice_station__t28 | hold_gate | 0.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6907/6907 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-169048 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.2 | overflow best 0.3077 last 0.5215 rows 463 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2240295 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.9 | overflow best 0.3075 last 0.3075 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-3090379 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.5 | last meaningful line 1.3 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-2254033 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.9 | overflow best 0.3058 last 0.3058 rows 69 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-serdes__t13-212724 | serdes__t13 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t12-1085416 | serdes__t12 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1160376 | serdes__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slice_station__t42__clcf44e680-907383 | slice_station__t42 | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-slice_station__t44-1153820 | slice_station__t44 | 5_1_grt | 0.8 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | tt_setup_repair | 2.1 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | pregrt_ff_hold | 2.5 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | tt_setup_repair | 0.7 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3244908 | cbx_q10 | 5_1_grt | 2.9 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | tt_setup_repair | 1.4 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t15__cla2127225-3657377 | serdes__t15 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1829362 | serdes__t15 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t16-1839212 | serdes__t16 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | 5_1_grt | 1.5 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
