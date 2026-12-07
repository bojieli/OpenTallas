# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 534, 'NO-DATA': 23, 'KEEP': 4, 'PROGRESS': 33}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 22.5 | drt_violations best 79877 last 79877 rows 1 | before-window best 79877, window best 79877 | NO-PROGRESS: drt_violations best 79877 vs 79877 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 22.9 | drt_violations best 6455 last 6455 rows 6 | before-window best 39316, window best 6455 | R5 iteration 5 report: 4514 of  | DRT-BOX-STALL: iteration 5 report: 4514 of 6455 markers inside one 100 um box at x600 y1000 (>  | REPORTED (cancel next pass) |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 13.2 | last meaningful line 13.0 h ago (10/10 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (CODEX3-QCSEAM decides;  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 10.0 | drt_violations best 97918 last 97918 rows 1 | before-window best 97918, window best 97918 | NO-PROGRESS: drt_violations best 97918 vs 97918 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-OWNER decides; never |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 9.2 | drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095 | NO-PROGRESS: drt_violations best 88095 vs 88095 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-OWNER decides; never |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 12.9 | last meaningful line 12.8 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (HEAD-DECKFIX2 decides;  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 14.9 | last meaningful line 14.8 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (HEAD-DECKFIX2 decides;  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 14.9 | last meaningful line 12.2 h ago (247/248 lines) | NO-PROGRESS: no new non-iteration log line for 12.2 h | REPORT-ONLY: lane-own kit (CODEX3-HEADCLK decides; |
| epyc13 | dpkit-cbn_q00__cl622f65d2-3251418 | cbn_q00 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:36634 -> 10:1046 | GRT-LABEL: DESIGN-FAIL: overflow 1046 at round 10 > 1000 |  |
| epyc13 | otc-3543081-4683 | 3543081 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:57058 -> 10:45868 | GRT-LABEL: DESIGN-FAIL: overflow 45868 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2165179 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 406 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2167524 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 196 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2165407 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 344 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2166352 | col_h9_r1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3589 last 3589 rows 847 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2165370 | col_h9_r1__t1 | 2_2_floorplan_macro | 0.2 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-3866323 | hd_lep0N_w | 5_2_route | 3.1 | last meaningful line 0.5 h ago (265/266 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-4141904 | kv3_hub_Wo | 3_3_place_gp | 4.9 | overflow best 0.3366 last 0.7724 rows 64 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2861767 | kv3_pc | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1622136 | kv3_pc | 3_5_place_dp | 6.0 | last meaningful line 0.3 h ago (45/45 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1719512 | kv3_pc_v1 | 3_5_place_dp | 6.0 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2775126 | kv3_pc_v1 | 3_4_place_resized | 5.4 | last meaningful line 0.1 h ago (380/380 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2846554 | kv3_pc_v1 | 3_3_place_gp | 5.4 | overflow best 0.7765 last 0.7767 rows 16 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3853647 | kv3_pc_v1 | 3_5_place_dp | 7.3 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2793595 | kv3_pc_v1 | 3_3_place_gp | 5.4 | overflow best 0.1673 last 0.1673 rows 42 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 3_5_place_dp | 10.5 | last meaningful line 2.5 h ago (67/67 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3671502 | kv3_pc_v1 | 3_5_place_dp | 7.4 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 3_5_place_dp | 10.6 | last meaningful line 2.0 h ago (67/67 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 3_5_place_dp | 10.5 | last meaningful line 3.8 h ago (80/80 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 3_5_place_dp | 10.5 | last meaningful line 2.0 h ago (68/68 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 3_5_place_dp | 10.6 | last meaningful line 2.5 h ago (67/67 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 3_5_place_dp | 10.5 | last meaningful line 2.5 h ago (67/67 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_3_place_gp | 5.4 | overflow best 0.7707 last 0.7709 rows 10 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v3-2926020 | kv3_pc_v3 | 3_3_place_gp | 5.4 | overflow best 0.3056 last 0.3056 rows 32 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2225076 | kv3_pv_v2 | 3_5_place_dp | 3.8 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3n-3557812 | kv3_pv_v3n | 3_4_place_resized | 3.2 | last meaningful line 0.1 h ago (392/392 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2921913 | kv3_pv_v6n | 3_5_place_dp | 5.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1201679 | kv3_pv_v6ne | 3_3_place_gp | 2.4 | overflow best 0.4697 last 0.4771 rows 4 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h9r2__t1-3135365 | ot_s81_spine_h9r2__t1 | abstract_exact | 5.3 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-557749 | ot_s81sl_leaf__t24 | 3_3_place_gp | 2.7 | overflow best 0.2996 last 0.3364 rows 169 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3578917 | ot_s81sl_leaf__t26 | 3_3_place_gp | 3.2 | overflow best 0.3157 last 0.6136 rows 102 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1823445 | ot_s81sl_leaf__t34 | 3_3_place_gp | 5.9 | overflow best 0.3017 last 0.5556 rows 187 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-963193 | ot_s81sl_leaf__t39 | 3_3_place_gp | 6.4 | overflow best 0.2974 last 0.5183 rows 225 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-3612668 | ot_s81sl_leaf__t40 | 3_4_place_resized | 3.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | 5_2_route | 5.4 | last meaningful line 0.3 h ago (270/271 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-3316826 | ot_s81sl_leaf__t43 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (7404/7404 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-3884703 | ot_s81sl_leaf__t5 | 3_3_place_gp | 3.1 | overflow best 0.3016 last 0.5023 rows 236 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 3.2 | overflow best 0.2978 last 0.5822 rows 136 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-2202828 | seqhost__t1 | 3_5_place_dp | 3.9 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-3329560 | serdes__t15 | 3_3_place_gp | 5.2 | overflow best 0.8334 last 0.8485 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-2928410 | serdes__t3 | 3_4_place_resized | 5.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1880293 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 5.9 | last meaningful line 0.5 h ago (98/98 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2889873 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.4 | last meaningful line 2.3 h ago (83/83 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 2.6 | overflow best 0.3033 last 0.3033 rows 33 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2231438 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 3.8 | repair_Remaining best 39803 last 39803 rows 307 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.4 | last meaningful line 0.8 h ago (70/70 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.3 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | merged_2 | 14.6 | last meaningful line 0.0 h ago (1052/1052 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | merged_2 | 14.6 | last meaningful line 0.0 h ago (812/812 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | otc-2070830-16091 | 2070830 | drt | 0.3 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-2205017-25526 | 2205017 | drt | 0.2 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2213099-6376 | 2213099 | drt | 0.2 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2250640-16360 | 2250640 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2269746-4628 | 2269746 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2305967-5749 | 2305967 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2315036-19805 | 2315036 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2341233-17218 | 2341233 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2346795-21843 | 2346795 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2489761-29717 | 2489761 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2516850-17393 | 2516850 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2544893-25105 | 2544893 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2596238-6847 | 2596238 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2604969-9286 | 2604969 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2644625-24627 | 2644625 | fresh | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2715993-3742 | 2715993 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3778220-17798 | 3778220 | 4_1_cts | 3.1 | repair_Violations best 25118 last 25168 rows 145 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3961479-19022 | 3961479 | gen_lint_yosys | 3.1 | last meaningful line 3.1 h ago (1/1 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-4042633-27175 | 4042633 | gen_lint_yosys | 3.0 | last meaningful line 3.0 h ago (1/1 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-906821-13489 | 906821 | 4_1_cts | 2.6 | repair_Violations best 24417 last 24419 rows 104 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-4139867 | cbf_q00 | 3_4_place_resized | 2.8 | last meaningful line 0.5 h ago (32/32 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-3955975 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.8 | repair_Viol best 3306 last 3306 rows 502 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-4012339 | col_h10_r0_p4__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-934580 | col_h9_r1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1918585 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn_wshim_rx-2608649 | hd_spn_wshim_rx | 5_2_route | 1.4 | last meaningful line 0.5 h ago (235/236 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-1058603 | kv3_hg_v1p2 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (199/199 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-740479 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-673580 | kv3_hgi_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-680379 | kv3_hgi_v1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-676340 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-687970 | kv3_hgi_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v5-3639518 | kv3_hgi_v5 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (185/185 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-665042 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-306816 | kv3_pc_v1 | 3_5_place_dp | 2.6 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (188/188 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-3301908 | kv3_pv_v4n | 4_1_cts | 1.1 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | rtl_lint | 0.1 | last meaningful line 0.1 h ago (26/26 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_1_grt | 4.7 | last meaningful line 0.8 h ago (280/1289 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-802128 | ot_s81sl_leaf__t23 | port_bind | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2158291 | ot_s81sl_leaf__t36 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-823569 | ot_s81sl_leaf__t52 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-1279432 | ot_s81sl_leaf__t55 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-1650365 | ot_s81sl_leaf__t55 | 5_1_grt | 4.1 | last meaningful line 0.5 h ago (163/163 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-4124841 | ot_s81sl_leaf__t62 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (383/383 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (833/833 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (187/187 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 4.2 | last meaningful line 0.8 h ago (7203/7203 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 4.6 | last meaningful line 0.5 h ago (9171/9171 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-666308 | slw_su_c | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-4136238 | slw_su_l1 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | hgiw-r_x6-342866 | hgiw-r_x6 | r_y125.otrun | 0.5 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | hgiw-r_xy2-372275 | hgiw-r_xy2 | y3m9.otrun | 0.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | hgiw-r_y125-368642 | hgiw-r_y125 | y3m9.otrun | 0.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | hgiw-y4m8-361563 | hgiw-y4m8 | y3m9.otrun | 0.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1001167-93 | 1001167 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1001734-15078 | 1001734 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1001793-31196 | 1001793 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1001950-13832 | 1001950 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1002021-26987 | 1002021 | drt | 0.0 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1010765-13646 | 1010765 | drt | 0.0 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1011170-24001 | 1011170 | drt | 0.0 | last meaningful line -0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1012951-28406 | 1012951 | drt | 0.0 | last meaningful line -0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1012954-1013 | 1012954 | drt | 0.0 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1014130-30171 | 1014130 | drt | 0.0 | last meaningful line -0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1016552-15137 | 1016552 | drt | 0.0 | last meaningful line -0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1020264-13432 | 1020264 | drt | 0.0 | last meaningful line -0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1032781-30141 | 1032781 | 5_2_route | 2.1 | last meaningful line 0.8 h ago (264/265 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1161678-21950 | 1161678 | 5_2_route | 2.1 | last meaningful line 0.5 h ago (270/271 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-127644-31182 | 127644 | drt | 0.5 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2386266-14398 | 2386266 | shorts | 7.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-3077351-27382 | 3077351 | drv | 1.2 | last meaningful line 1.0 h ago (18/18 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3180174-29451 | 3180174 | follow-upper-local-v2 | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3245343-10864 | 3245343 | drv | 1.1 | last meaningful line 0.1 h ago (361/361 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3767801-2659 | 3767801 | follow-upper-local-v2 | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-3856650-15610 | 3856650 | follow-upper-local-v2 | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-3961074-6546 | 3961074 | follow-upper-local-v2 | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-398276-3380 | 398276 | drt | 0.4 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-43797-20707 | 43797 | launch-accept-guides | 0.5 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-460310-31867 | 460310 | dump_FF_min | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-460312-19387 | 460312 | dump_FF_min | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-509336-27327 | 509336 | drt | 0.3 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-524655-29646 | 524655 | drt | 0.3 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-541496-19065 | 541496 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-561126-20980 | 561126 | 5_2_route | 4.7 | drt_violations best 13 last 13 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-585543-17087 | 585543 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-594663-1330 | 594663 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-598842-18726 | 598842 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-617893-5317 | 617893 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-620655-20638 | 620655 | drt | 0.3 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-620870-6473 | 620870 | drt | 0.3 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-657602-1090 | 657602 | drt | 0.2 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-664304-4539 | 664304 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-667270-22689 | 667270 | drt | 0.2 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-682133-15347 | 682133 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-683127-25356 | 683127 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-684695-3908 | 684695 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-686556-31935 | 686556 | drt | 0.2 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-695071-29171 | 695071 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-705619-31377 | 705619 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-723066-17787 | 723066 | drt | 0.2 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-753199-32348 | 753199 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-781736-3291 | 781736 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-781937-22495 | 781937 | drt | 0.2 | last meaningful line 0.1 h ago (190/190 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-787740-26623 | 787740 | drt | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-794065-2730 | 794065 | 5_2_route | 4.6 | last meaningful line 0.8 h ago (268/269 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-796966-27609 | 796966 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-800189-21134 | 800189 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-808564-23302 | 808564 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-818253-21661 | 818253 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-820664-17229 | 820664 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-821254-17692 | 821254 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-821512-14982 | 821512 | drt | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-821513-27525 | 821513 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-821567-24386 | 821567 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-821571-12678 | 821571 | drt | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-822712-11083 | 822712 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-834148-13383 | 834148 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-847748-22407 | 847748 | drt | 0.1 | last meaningful line -0.0 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-858794-13255 | 858794 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-859143-19693 | 859143 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-862266-11237 | 862266 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-886502-3012 | 886502 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-886811-6154 | 886811 | drt | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-887598-15440 | 887598 | drt | 0.1 | last meaningful line 0.1 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-887940-31678 | 887940 | drt | 0.1 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-887941-32094 | 887941 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-888000-32155 | 888000 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-892576-7925 | 892576 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-894347-10646 | 894347 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-895657-10712 | 895657 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-896273-26930 | 896273 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-896323-13047 | 896323 | drt | 0.1 | last meaningful line -0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-896811-24629 | 896811 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-897629-21679 | 897629 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-897669-6769 | 897669 | drt | 0.0 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-897905-16690 | 897905 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-898212-11847 | 898212 | drt | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-898216-13051 | 898216 | drt | 0.0 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-898721-32678 | 898721 | drt | 0.1 | last meaningful line -0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-898926-28744 | 898926 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-89992-305 | 89992 | drt | 0.5 | last meaningful line 0.1 h ago (281/281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-92172-31824 | 92172 | drt | 0.5 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-931004-14998 | 931004 | drt | 0.1 | last meaningful line -0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-934012-10788 | 934012 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-945924-32191 | 945924 | drt | 0.1 | last meaningful line -0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-951413-2923 | 951413 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-963130-11221 | 963130 | drt | 0.0 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-983038-5920 | 983038 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-990396-26805 | 990396 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-990404-23755 | 990404 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-992139-3022 | 992139 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-996548-28058 | 996548 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1120184_pg_87212 | so_1120184_pg_87212 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3470124_short_39be35f2bc | so_3470124_short_39be35f2bc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-194339 | col_h9_r0_p1__t1 | 3_3_place_gp | 1.4 | overflow best 0.4238 last 0.4238 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-140068 | col_h9_r0_p2__t1 | 3_3_place_gp | 1.3 | overflow best 0.2989 last 0.2989 rows 34 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-244745 | col_h9_r0_p2__t1 | 3_3_place_gp | 1.3 | overflow best 0.3542 last 0.3542 rows 27 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-234032 | col_h9_r0_p2__t1 | 3_3_place_gp | 1.3 | overflow best 0.4107 last 0.4107 rows 6 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-776151 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6058 last 0.6058 rows 29 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-566074 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.2 | overflow best 0.4741 last 0.4741 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-576891 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-790367 | col_h9_r0_p4__t1 | 3_3_place_gp | 1.2 | overflow best 0.3746 last 0.3746 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-625476 | col_h9_r0_p4__t1 | 3_3_place_gp | 1.2 | overflow best 0.3891 last 0.3891 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-646864 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-839898 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.4778 last 0.4778 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1355441 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.6329 last 0.6329 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvb22875c0-586658 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc1b82625-565838 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.2 | overflow best 0.4361 last 0.4382 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-602136 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1336362 | col_h9_r1__t1 | 3_4_place_resized | 1.0 | repair_Remaining best 101653 last 101653 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1214910 | col_h9_r1__t1 | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1116200 | col_h9_r1__t1 | 3_5_place_dp | 1.1 | repair_Violations best 294 last 294 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1269221 | col_h9_r1__t1 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1658361 | col_h9_r1__t1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1144314 | col_h9_r1__t1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-1147117 | col_h9_r1__t1 | 3_5_place_dp | 1.1 | repair_Violations best 214 last 214 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1657849 | col_h9_r1__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1331219 | col_h9_r1__t1 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-1249307 | col_h9_r2__t1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-1957848 | col_h9_r2__t1 | 3_4_place_resized | 0.9 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1523008 | col_h9_r2__t1 | 3_5_place_dp | 1.0 | repair_Violations best 92010 last 92010 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1993533 | col_h9_r2__t1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-1944171 | col_h9_r2__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1846370 | col_h9_r2__t1 | 3_5_place_dp | 0.9 | repair_Violations best 92851 last 92851 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1829284 | col_h9_r2__t1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2045000 | col_h9_r2__t1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-983901 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 8.9 | overflow best 0.1998 last 0.3439 rows 105 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-167004 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 10.3 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-436758 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 10.3 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1803137 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 9.9 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 3.0 | last meaningful line 1.3 h ago (146/146 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-167685 | kit | 5_1_grt | 5.6 | last meaningful line 2.5 h ago (290/1297 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3824311 | kv3_hgi_v6 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (520/520 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | postcts_gate_FF | 18.9 | last meaningful line 0.1 h ago (4902/4902 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-1877346 | ot_s81_spine_h9r0a__t1 | 5_1_grt | 4.7 | last meaningful line 0.5 h ago (1269/2286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b1__t1-1888680 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (1271/2280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b2__t1-1876382 | ot_s81_spine_h9r0b2__t1 | 5_1_grt | 4.7 | last meaningful line 0.5 h ago (1265/2280 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0c__t1-1890348 | ot_s81_spine_h9r0c__t1 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-1916538 | ot_s81sl_kv_leaf__t3 | 3_4_place_resized | 4.7 | last meaningful line 0.1 h ago (240/240 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2137198 | ot_s81sl_leaf__t11 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t21-484717 | ot_s81sl_leaf__t21 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-948097 | ot_s81sl_leaf__t24 | 5_1_grt | 5.2 | last meaningful line 1.0 h ago (275/1284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-1433285 | ot_s81sl_leaf__t25 | 3_3_place_gp | 1.0 | overflow best 0.393 last 0.393 rows 34 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-2002863 | ot_s81sl_leaf__t47 | 3_2_place_iop | 0.8 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t50-1311583 | ot_s81sl_leaf__t50 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-1940840 | ot_s81sl_leaf__t51 | 3_4_place_resized | 4.7 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-4107152 | ot_s81sl_leaf__t53 | 5_1_grt | 5.7 | last meaningful line 0.8 h ago (275/1283 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-159686 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.4 | overflow best 0.3226 last 0.5434 rows 39 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-161597 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.3 | overflow best 0.3275 last 0.3275 rows 33 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-162183 | ot_s81sl_leaf__t54 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5290/5290 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t58-1649181 | ot_s81sl_leaf__t58 | 3_3_place_gp | 4.8 | overflow best 0.2983 last 0.5884 rows 310 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2101296 | ot_s81sl_leaf__t70 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.3788 last 0.3788 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 3_3_place_gp | 2.8 | overflow best 0.4299 last 0.4299 rows 84 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_FF | 19.9 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | postcts_gate_FF | 20.6 | last meaningful line -0.0 h ago (110944/110944 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 19.1 | last meaningful line 1.2 h ago (157/157 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_TT | 20.1 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 20.1 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_FF | 18.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 10.5 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 5.7 | last meaningful line 0.1 h ago (8382/8382 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.3 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2936124 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 6.2 | last meaningful line 1.8 h ago (87/87 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 7.2 | overflow best 0.2952 last 0.5129 rows 162 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 6.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-291490-19469 | 291490 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3776897-19444 | 3776897 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3777951-21351 | 3777951 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3779034-30027 | 3779034 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-381937-4664 | 381937 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q01_s2-2042004 | cbf_q01_s2 | 5_2_route | 5.6 | last meaningful line 0.5 h ago (291/292 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-2744397 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.8821 last 0.8877 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (467/467 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-3281421 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.9527 last 0.9527 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.2 h ago (72/74 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2933053 | col_h10_r1__t1 | 3_5_place_dp | 1.3 | repair_Violations best 616882 last 616882 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2967574 | col_h10_r1__t1 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3024228 | col_h10_r1__t1 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (190/190 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-2934643 | col_h10_r2__t1 | 3_5_place_dp | 1.3 | repair_Violations best 46 last 56 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3219299 | col_h10_r2__t1 | 3_5_place_dp | 1.2 | repair_Violations best 125 last 125 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3302665 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7326 last 0.7326 rows 22 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3210164 | col_h9_r0_p2__t1 | 3_3_place_gp | 1.2 | overflow best 0.4378 last 0.4378 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3437009 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2453 last 0.2453 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3365890 | col_h9_r0_p2__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-3587074 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.849 last 0.8708 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3512668 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.5087 last 0.5087 rows 29 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-66550 | col_h9_r1__t1 | 3_3_place_gp | 0.9 | overflow best 0.4319 last 0.4324 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-4097021 | col_h9_r1__t1 | 3_3_place_gp | 0.9 | overflow best 0.4089 last 0.4089 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-4157189 | col_h9_r1__t1 | 3_3_place_gp | 0.9 | overflow best 0.4262 last 0.4262 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-4145786 | col_h9_r1__t1 | 3_3_place_gp | 0.9 | overflow best 0.4334 last 0.4337 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-771688 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4697 last 0.4736 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-4155109 | col_h9_r2__t1 | 3_5_place_dp | 0.9 | repair_Violations best 92778 last 92778 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-803971 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4669 last 0.4704 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-535421 | col_h9_r2__t1 | 3_3_place_gp | 0.7 | overflow best 0.4674 last 0.4702 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-751114 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4626 last 0.4692 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-200680 | col_h9_r2__t1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-325337 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.3447 last 0.3447 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-52809 | col_h9_r2__t1 | 3_3_place_gp | 0.9 | overflow best 0.31 last 0.31 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-751348 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4413 last 0.4505 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-928319 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.5199 last 0.5199 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-824246 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.472 last 0.476 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-389065 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.3096 last 0.3096 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-757234 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4661 last 0.4725 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-293278 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.3094 last 0.3094 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-169259 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.3954 last 0.3954 rows 19 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | abstract_exact | 10.7 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-773358 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4661 last 0.4735 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-399301 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.3968 last 0.4273 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-549307 | col_h9_r2__t1 | 3_3_place_gp | 0.7 | overflow best 0.4661 last 0.4715 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | 5_3_fillcell | 9.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-754695 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.448 last 0.4526 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-689120 | dsdv_slice_c1x_C__t5 | sdc_lint | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v1__cl42bc8b12-1201748 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v1__cl42bc8b12-65207 | kv3_hgi_v1 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (4328/4328 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-111465 | kv3_hgi_v3 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-2101242 | kv3_hgi_v3 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (502/502 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (4763/4763 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-4190265 | ot_s81sl_leaf__t21 | 3_3_place_gp | 3.1 | overflow best 0.3035 last 0.4085 rows 258 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-1656702 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9071 last 0.9319 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t33-1362644 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.8 | overflow best 0.5216 last 0.5332 rows 18 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-395708 | ot_s81sl_leaf__t35 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3940514 | ot_s81sl_leaf__t44 | 3_3_place_gp | 3.1 | overflow best 0.2978 last 0.6712 rows 188 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.9 | last meaningful line 0.2 h ago (564/564 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-2546559 | serdes__t15 | 3_3_place_gp | 1.4 | overflow best 0.5016 last 0.5016 rows 84 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 5.3 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_2_route | 4.0 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-303630 | slw_su_c | 4_1_cts | 4.0 | last meaningful line 0.5 h ago (1611/1611 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1347396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.8 | overflow best 0.7312 last 0.7312 rows 25 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1338580 | svc_hi_dsdv_svc_rs__t1_rs | 4_1_cts | 1.8 | last meaningful line 0.3 h ago (9193/9193 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | hgiw-g_b-2396006 | hgiw-g_b | g_y125.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | hgiw-g_x4-2398412 | hgiw-g_x4 | g_y125.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | hgiw-g_x6-2400848 | hgiw-g_x6 | g_y125.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | hgiw-g_xy2-2402355 | hgiw-g_xy2 | g_y125.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | hgiw-g_xy4-2404406 | hgiw-g_xy4 | g_y125.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | hgiw-g_y125-2405301 | hgiw-g_y125 | g_y125.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | hgiw-x4m9-2066659 | hgiw-x4m9 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hgiw-xy4m8-2089685 | hgiw-xy4m8 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hgiw-y15m9-2089612 | hgiw-y15m9 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hgiw-y2m9-2089661 | hgiw-y2m9 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hgiw-y3m9-2089723 | hgiw-y3m9 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hgiw-y4m8-2089653 | hgiw-y4m8 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | hgiw-y4m9-2068966 | hgiw-y4m9 | r_y125.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1005381-2708 | 1005381 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (262/263 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1022443-17630 | 1022443 | abstract_exact | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1236096-436 | 1236096 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (1157/1157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1478275-11827 | 1478275 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1499992-17060 | 1499992 | 3_5_place_dp | 0.4 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 0.3 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 0.2 | last meaningful line 0.1 h ago (1143/1143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2104268-19437 | 2104268 | 3_3_place_gp | 1.6 | last meaningful line 0.1 h ago (750/750 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2140742-21485 | 2140742 | drv | 0.1 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2183135-19206 | 2183135 | rotation-route | 1.6 | last meaningful line 0.1 h ago (802/802 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-2301716-25442 | 2301716 | shorts | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2335758-2676 | 2335758 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 1.4 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 3_5_place_dp | 4.3 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3301552-2778 | 3301552 | 5_2_route | 1.2 | last meaningful line 0.2 h ago (261/262 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 3_5_place_dp | 4.3 | last meaningful line 0.3 h ago (73/73 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3485625-32052 | 3485625 | drt | 1.1 | last meaningful line 0.2 h ago (203/203 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3526375-29127 | 3526375 | drt | 1.1 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | so_2095091_pg_15825 | so_2095091_pg_15825 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2199500_ff_1193 | so_2199500_ff_1193 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_2199500_tt_1193 | so_2199500_tt_1193 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2068888 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.6 | repair_Viol best 3306 last 3306 rows 1336 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2057585 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1604149 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7482 last 0.7551 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2070224 | col_h10_r1__t1 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2064817 | col_h10_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4648 last 0.4648 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2063501 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1556/1556 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2068420 | col_h9_r0_p1__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1607437 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8265 last 0.8294 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2212951 | col_h9_r0_p2__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2194030 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.6 | repair_Viol best 3023 last 3023 rows 1126 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2210815 | col_h9_r0_p3__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2053655 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8569 last 0.8569 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1634818 | col_h9_r1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4381 last 0.4381 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2060531 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4573 last 0.4573 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1612239 | col_h9_r1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4317 last 0.4317 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2057097 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4565 last 0.4576 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2067109 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.5237 last 0.5237 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3674200 | col_h9_r1__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1645849 | col_h9_r1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4561 last 0.4578 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-1607884 | col_h9_r1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4561 last 0.4582 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1620292 | col_h9_r1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4566 last 0.4584 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3661632 | col_h9_r1__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1634427 | col_h9_r1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4565 last 0.459 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2159205 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.5247 last 0.5247 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2875449 | col_h9_r1__t1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1547/1547 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3699230 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2156375 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.5237 last 0.5237 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3663388 | col_h9_r1__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2175133 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.5247 last 0.5247 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3800177 | col_h9_r1__t1 | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-2053326 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.5188 last 0.5188 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2060103 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.473 last 0.473 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1638664 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.2733 last 0.2733 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-2069708 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4688 last 0.4688 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-1636497 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.3955 last 0.4172 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2061212 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4633 last 0.4705 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2228664 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4636 last 0.4729 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-2058341 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4661 last 0.4735 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3134906 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-4051509 | dsdv_slice_c1x_C__t3 | selrange | 5.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (2472/2472 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (5474/5474 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6276/6276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-3487745 | kv3_hgi | 3_1_place_gp_skip_io | 1.6 | overflow best 0.5809 last 0.7111 rows 17 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3524073 | kv3_hgi_v2 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (502/502 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-77591 | kv3_hgi_v2 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (4110/4110 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-97478 | kv3_hgi_v4 | 3_4_place_resized | 3.1 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v7-115708 | kv3_hgi_v7 | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v7-3501816 | kv3_hgi_v7 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (511/511 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-2725174 | kv3_hub_C | 2_1_floorplan | 1.8 | last meaningful line 1.2 h ago (1426/1426 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3218527 | kv3_hub_C | 2_1_floorplan | 1.7 | last meaningful line 1.0 h ago (1425/1425 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3236485 | kv3_hub_C | 2_1_floorplan | 1.7 | last meaningful line 1.0 h ago (1426/1426 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-876092 | kv3_hub_C | 2_1_floorplan | 1.0 | last meaningful line 0.2 h ago (1425/1425 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-630890 | kv3_pc | 3_3_place_gp | 2.8 | overflow best 0.7481 last 0.7481 rows 19 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-1987386 | kv3_pc_v1 | 3_3_place_gp | 2.2 | overflow best 0.6125 last 0.6125 rows 26 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-2039926 | kv3_pc_v1 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-673870 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.23 last 0.23 rows 41 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v12e-3127724 | kv3_pv_v12e | 3_1_place_gp_skip_io | 1.7 | overflow best 0.7944 last 0.8116 rows 16 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5-3691539 | kv3_pv_v5 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 3_3_place_gp | 4.4 | overflow best 0.2959 last 0.3612 rows 238 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b1__t1-1602345 | ot_s81_spine_h9r0b1__t1 | 4_2_tapbal_grt | 4.4 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b2__t1-1617760 | ot_s81_spine_h9r0b2__t1 | 4_2_tapbal_grt | 4.4 | repair_Violations best 118 last 221 rows 18 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1616905 | ot_s81_spine_h9r0c__t1 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (261/1270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r2__t1-1296545 | ot_s81_spine_h9r2__t1 | 5_2_route | 4.6 | drt_violations best 9021 last 9021 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.3 | last meaningful line 0.1 h ago (888/888 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1695555 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 4_1_cts | 4.5 | last meaningful line 0.3 h ago (8952/8952 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 3.1 | overflow best 0.3048 last 0.6188 rows 94 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1624479 | ot_s81sl_leaf__t14 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1637927 | ot_s81sl_leaf__t14 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (176/176 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1642601 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.825 last 0.825 rows 21 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1740282 | ot_s81sl_leaf__t14 | 4_1_cts | 4.3 | last meaningful line 0.2 h ago (8075/8075 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 2.7 | overflow best 0.3083 last 0.4719 rows 67 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (1356/1371 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3055178 | ot_s81sl_leaf__t29 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8749 last 0.8847 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3512213 | ot_s81sl_leaf__t29 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-1580027 | ot_s81sl_leaf__t30 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (266/1272 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-1671609 | ot_s81sl_leaf__t31 | 3_3_place_gp | 4.4 | overflow best 0.3065 last 0.4 rows 109 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-3062175 | ot_s81sl_leaf__t33 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8774 last 0.8824 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-2850065 | ot_s81sl_leaf__t38 | 3_3_place_gp | 5.9 | overflow best 0.3032 last 0.5431 rows 305 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-3065803 | ot_s81sl_leaf__t38 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.864 last 0.904 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-2052466 | ot_s81sl_leaf__t40 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.799 last 0.8467 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (362/362 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1242715 | ot_s81sl_leaf__t52 | 3_3_place_gp | 2.6 | overflow best 0.3065 last 0.7268 rows 240 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1469574 | ot_s81sl_leaf__t56 | 4_1_cts | 4.5 | last meaningful line 0.3 h ago (8714/8714 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-3070445 | ot_s81sl_leaf__t73 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9148 last 0.9308 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763726 | ot_s81sl_leaf__t74 | 5_1_grt | 4.3 | last meaningful line -0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2920508 | ot_s81sl_leaf__t74 | generate_abstract | 5.8 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t9-2597945 | ot_s81sl_leaf__t9 | 4_1_cts | 3.8 | last meaningful line 0.2 h ago (8155/8155 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-phy__t1-2352749 | phy__t1 | 5_3_fillcell | 6.1 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-3073154 | serdes__t16 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.0 | overflow best 0.2983 last 0.4686 rows 227 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 6.1 | overflow best 0.1969 last 0.1969 rows 43 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 2.2 | overflow best 0.8304 last 0.8304 rows 20 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2439750 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (1263/1263 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-626556 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.8 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 5.1 | overflow best 0.4564 last 0.4564 rows 37 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | layers-hg-a1-3811026 | layers-hg-a1 | e1.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | layers-hg-d1-3817490 | layers-hg-d1 | e1.otrun | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | layers-hg-d125-3820590 | layers-hg-d125 | e1.otrun | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | layers-hg-d15-3824220 | layers-hg-d15 | e1.otrun | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | layers-hg-d2-3825940 | layers-hg-d2 | e1.otrun | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | layers-hg-s10_1-3813976 | layers-hg-s10_1 | e1.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 3_4_place_resized | 4.4 | last meaningful line 0.2 h ago (415/415 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-263144-28002 | 263144 | 5_2_route | 5.1 | drt_violations best 13 last 13 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-2878154-10305 | 2878154 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2915686-955 | 2915686 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (14/14 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3071316-12550 | 3071316 | drt | 0.3 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3071317-31974 | 3071317 | drt | 0.3 | last meaningful line 0.2 h ago (198/198 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3071318-22485 | 3071318 | drt | 0.3 | last meaningful line 0.2 h ago (196/196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3598009-20620 | 3598009 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3598108-28527 | 3598108 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3624189-25846 | 3624189 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3706796-26108 | 3706796 | drt | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3727376-9999 | 3727376 | build | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3753323-7697 | 3753323 | drt | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_2 | 14.0 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-3811471-912 | 3811471 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (301/302 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | congclass-leaf_t53-b9r-3520419 | congclass-leaf_t53-b9r | b9r.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | congclass-lepw-b9r-3520418 | congclass-lepw-b9r | b9r.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | congclass-su_c_cl92-b9r-3520420 | congclass-su_c_cl92-b9r | b9r.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-3515406 | cbf_q00_s2 | 2_4_floorplan_pdn | 2.9 | last meaningful line 1.1 h ago (47/47 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-586364 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.717 last 0.717 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2739741 | col_h10_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1849924 | col_h10_r1__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4786/4786 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1684450 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8269 last 0.8528 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2661665 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.4 | repair_Viol best 3023 last 3023 rows 1187 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2798618 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 530 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-1638968 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6368 last 0.6368 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2677246 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 905 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2881414 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 812 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2606263 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2784272 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2739373 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2657158 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2570475 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2662852 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2733731 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2243268 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4131 last 0.4131 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1946935 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.2371 last 0.2371 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-coll_core-942910 | coll_core | 3_3_place_gp | 3.9 | overflow best 0.4435 last 0.4435 rows 32 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-2020995 | kv3_hg | 3_3_place_gp | 3.5 | overflow best 0.2451 last 0.2451 rows 36 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-kv3_hg-424415 | kv3_hg | 3_5_place_dp | 4.0 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-2018602 | kv3_hg_v1p2 | 3_3_place_gp | 3.5 | overflow best 0.3276 last 0.3805 rows 9 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p2-416942 | kv3_hg_v1p2 | 3_5_place_dp | 4.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-429840 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 4.0 | last meaningful line 0.2 h ago (547/547 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-3788059 | kv3_hg_v1p3__r81da466fe | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8894 last 0.8894 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi-2809261 | kv3_hgi | 2_4_floorplan_pdn | 3.2 | last meaningful line 0.2 h ago (507/507 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-2809592 | kv3_hgi | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-3408297 | kv3_hgi | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (3863/3863 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-541962 | kv3_pc_v1 | 3_5_place_dp | 4.0 | last meaningful line 2.0 h ago (67/67 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2655698 | kv3_pv_v12e | 3_4_place_resized | 3.2 | last meaningful line 0.3 h ago (361/361 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2668875 | kv3_pv_v12e | 3_5_place_dp | 3.2 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-3575464 | kv3_pv_v12e | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.2 h ago (107/107 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-994888 | kv3_pv_v12e | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4-2756377 | kv3_pv_v4 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t15-2962096 | ot_s81sl_leaf__t15 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-965507 | ot_s81sl_leaf__t3 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (9505/9505 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.6 | overflow best 0.2996 last 0.3918 rows 383 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2966409 | ot_s81sl_leaf__t51 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-1172694 | ot_s81sl_leaf__t66 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (8927/8927 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-2839857 | ot_s81sl_leaf__t7 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-2326496 | serdes__t2 | 1_2_yosys | 0.5 | last meaningful line 0.3 h ago (342/342 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | eco2-base-484148 | eco2-base | s2close.queue | 4.0 | last meaningful line 0.6 h ago (6/6 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | layers-pv-a1-3608041 | layers-pv-a1 | e1.otrun | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | layers-pv-d1-3612496 | layers-pv-d1 | e1.otrun | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | layers-pv-s10_1-3610440 | layers-pv-s10_1 | e1.otrun | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1923186-6943 | 1923186 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2935542-27383 | 2935542 | watch | 0.3 |  | NO-DATA: empty log |  |
| intel2 | qcdrtmass-cl19-SY2e | qcdrtmass-cl19-SY2e | SY2e | 0.3 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | widen-bind-svc-x4r | widen-bind-svc-x4r | qc_stride | 0.1 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-170178 | col_h9_r1__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-7784 | col_h9_r2__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-751148 | col_h9_r2__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-2076468 | col_h9_r1__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-hd_lep0N-1442041 | hd_lep0N | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (806/806 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 20.6 | drt_violations best 329 last 329 rows 9 | before-window best 100127, window best 329 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 23.8 | drt_violations best 34402 last 34402 rows 2 | before-window best 125971, window best 34402 | PROGRESS: drt_violations improved 72.7 % in window |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 6.5 | LEC last write 0.5 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2022615-17364 | 2022615 | 3_3_place_gp | 5.8 | overflow best 0 last 0.1147 rows 360 | PROGRESS: overflow reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 39.0 | drt_violations best 60 last 60 rows 18 | before-window best 8881, window best 60 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 10.6 | last meaningful line 2.2 h ago (303/304 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-783055-1433 | 783055 | 4_1_cts | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 15.0 | drt_violations best 143049 last 143049 rows 1 | before-window best 143049, window best 143049 | PROGRESS: drt_violations: active iteration at 99916 < best completed total 143049 (in-iter |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | 5_1_grt | 2.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t67-1995689 | ot_s81sl_leaf__t67 | 3_3_place_gp | 9.6 | overflow best 0.2092 last 0.2683 rows 979 | before-window best 0.315, window best 0.2092 | PROGRESS: overflow improved 33.6 % in window |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 19.8 | drt_violations best 7284 last 7284 rows 3 | before-window best 64714, window best 7284 | PROGRESS: drt_violations improved 88.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1872703 | col_h9_r2__t1 | 3_5_place_dp | 0.9 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1334143 | col_h9_r2__t1 | 3_5_place_dp | 1.0 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-1809988 | col_h9_r2__t1 | 3_5_place_dp | 0.9 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1518289 | col_h9_r2__t1 | 3_5_place_dp | 1.0 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 20.5 | drt_violations best 54750 last 54750 rows 1 | before-window best 54750, window best 54750 | PROGRESS: drt_violations: active iteration at 42757 < best completed total 54750 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-906393 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 5.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-serdes__t12-1318498 | serdes__t12 | 5_1_grt | 2.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 20.1 | drt_violations best 13782 last 13782 rows 3 | before-window best 94373, window best 13782 | PROGRESS: drt_violations improved 85.4 % in window |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 19.7 | drt_violations best 67157 last 67157 rows 1 | before-window best 67157, window best 67157 | PROGRESS: drt_violations: active iteration at 37103 < best completed total 67157 (in-itera |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 11.4 | last meaningful line 0.1 h ago (1137/1137 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 10.7 | drt_violations best 82628 last 82628 rows 1 | before-window best 82628, window best 82628 | PROGRESS: drt_violations: active iteration at 27448 < best completed total 82628 (in-itera |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 7.4 | LEC last write 0.6 h ago | PROGRESS: LEC still writing |  |
| epyc8 | otc-332794-29005 | 332794 | 3_3_place_gp | 4.0 | overflow best 0 last 0.863 rows 96 | PROGRESS: overflow reached 0 |  |
| epyc8 | otc-580789-17279 | 580789 | 3_3_place_gp | 3.9 | overflow best 0 last 0.9808 rows 41 | PROGRESS: overflow reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 30.7 | drt_violations best 901 last 901 rows 17 | before-window best 3747, window best 901 | PROGRESS: drt_violations improved 76.0 % in window |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_FF | 24.7 | last meaningful line -0.0 h ago (61145/61145 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-353201 | col_h10_r1__t1 | 3_5_place_dp | 1.5 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1885287 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-737642 | col_h9_r1__t1 | 3_5_place_dp | 1.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1878766 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1996878 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
