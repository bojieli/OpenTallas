# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 16:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 3, 'YOUNG': 226, 'NO-DATA': 10, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 6.5 | last meaningful line 6.3 h ago (10/10 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (CODEX3-QCSEAM decides;  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 7.2 | last meaningful line 7.0 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (HEAD-DECKFIX2 decides;  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 14.6 | last meaningful line 13.0 h ago (56/449 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 10.4 | last meaningful line 8.8 h ago (56/406 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 7.1 | last meaningful line 6.8 h ago (245/246 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (CODEX3-HEADCLK decides; |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_2_route | 7.3 | drt_violations best 2865 last 2865 rows 6 | R5 iteration 5 report: 1982 of 2865 markers inside one 100 um box at x350 y2 | DRT-BOX-STALL: iteration 5 report: 1982 of 2865 markers inside one 100 um box at x350 y200 (> 1 | REPORTED (cancel next pass) |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 22.9 | grt rounds 2 overflow 5:56506 -> 10:53952 | GRT-LABEL: DESIGN-FAIL: overflow 53952 at round 10 > 1000 |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 5.9 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc9 | codex3-drt-ubuntu-4011773 | codex3-drt-ubuntu | 5_1_grt | 0.1 | grt rounds 2 overflow 5:24266 -> 10:13898 | GRT-LABEL: DESIGN-FAIL: overflow 13898 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t5_3 | codex2-headdie-route-t5_3 | drt | 1.4 | last meaningful line 0.0 h ago (838/838 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_1 | codex2-headdie-route-t7_1 | drt | 1.6 | last meaningful line 0.1 h ago (619/619 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_12 | codex2-headdie-route-t7_12 | drt | 0.3 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_2 | codex2-headdie-route-t7_2 | drt | 0.1 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_23 | codex2-headdie-route-t7_23 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_3 | codex2-headdie-route-t7_3 | drt | 0.9 | last meaningful line 0.0 h ago (622/622 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t8_14 | codex2-headdie-route-t8_14 | drt | 0.2 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t8_18 | codex2-headdie-route-t8_18 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t8_2 | codex2-headdie-route-t8_2 | drt | 0.7 | last meaningful line 0.0 h ago (491/491 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t8_27 | codex2-headdie-route-t8_27 | drt | 0.7 | last meaningful line 0.0 h ago (1028/1028 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t9_10 | codex2-headdie-route-t9_10 | drt | 0.4 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t9_14 | codex2-headdie-route-t9_14 | drt | 0.2 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex3-drt-ubuntu-784536 | codex3-drt-ubuntu | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 14.8 | last meaningful line 1.7 h ago (279/280 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v6-3339294 | kv3_hgi_v6 | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3691607 | kv3_pc | 3_1_place_gp_skip_io | 2.3 | overflow best 0.7837 last 0.7837 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8312 last 0.9025 rows 18 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.8332 last 0.8983 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8358 last 0.8855 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8294 last 0.898 rows 13 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.8302 last 0.8998 rows 13 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2380182 | kv3_pc_v1 | 3_1_place_gp_skip_io | 3.0 | overflow best 0.8288 last 0.8776 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8346 last 0.8346 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2703103 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v12-2428685 | kv3_pv_v12 | 3_3_place_gp | 3.0 | overflow best 0.5467 last 0.5467 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2450694 | kv3_pv_v4n | 3_3_place_gp | 3.0 | overflow best 0.5365 last 0.5365 rows 9 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v7-2320815 | kv3_pv_v7 | 3_3_place_gp | 3.1 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (242/243 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (246/247 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t21-689463 | ot_s81sl_leaf__t21 | 3_3_place_gp | 1.6 | overflow best 0.5372 last 0.5372 rows 28 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2340087 | ot_s81sl_leaf__t22 | 3_3_place_gp | 3.1 | overflow best 0.3544 last 0.3544 rows 36 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3716611 | ot_s81sl_leaf__t24 | 3_3_place_gp | 2.3 | overflow best 0.4514 last 0.4638 rows 30 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-3523740 | ot_s81sl_leaf__t42 | 3_3_place_gp | 2.4 | overflow best 0.2995 last 0.3809 rows 112 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl501e5681-4001693 | ot_s81sl_leaf__t54 | 3_3_place_gp | 2.2 | overflow best 0.3074 last 0.3128 rows 75 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1645944 | ot_s81sl_leaf__t54 | 3_3_place_gp | 3.5 | overflow best 0.3007 last 0.5788 rows 102 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-85861 | ot_s81sl_leaf__t6 | 3_3_place_gp | 1.9 | last meaningful line 0.0 h ago (613/613 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 12.9 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | hat_gate_before_TT | 20.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 1.5 | repair_Viol best 4777 last 4777 rows 1182 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-815543 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 1.5 | last meaningful line 0.3 h ago (684/684 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-781636 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 1.5 | last meaningful line 0.3 h ago (639/639 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 15.9 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q3__302.4x172.8_-15214 | kvcore-qkd_ectlk_q3__302.4x172.8_ | 5_1_grt | 2.0 | last meaningful line 0.4 h ago (1490/1735 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | run | 6.8 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 6.8 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | merged_1 | 6.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1521988-9467 | 1521988 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1706141-28202 | 1706141 | drt | 1.0 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2688939-3756 | 2688939 | drt | 0.4 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2970884-22512 | 2970884 | drt | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 12.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-937726-21066 | 937726 | drt | 1.5 | last meaningful line 0.2 h ago (206/206 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 5.4 | last meaningful line 5.3 h ago (10/10 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2553290 | cbf_q01_s2 | 5_1_grt | 3.1 | last meaningful line 0.3 h ago (279/1285 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (281/281 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-1274174 | cbx_q10 | 3_5_place_dp | 1.0 | last meaningful line -0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-2841420 | cbx_q10 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2785594 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-983901 | dsdv_slice_c1x_C__t10 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-9043 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2525983 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-702842 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-167004 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-436758 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1803137 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 12.8 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2560574 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.7454 last 0.7454 rows 21 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 11.2 | last meaningful line 0.4 h ago (158/158 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | merged_gds_drc | 8.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | merged_gds_drc | 8.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 5_1_grt | 6.5 | last meaningful line 0.1 h ago (1679/1711 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3121916 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 3.0 | overflow best 0.3198 last 0.3945 rows 165 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 4.8 | overflow best 0.298 last 0.5279 rows 357 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t10-3193564 | ot_s81sl_leaf__t10 | 3_3_place_gp | 2.9 | overflow best 0.304 last 0.4757 rows 94 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_3_place_gp | 4.7 | overflow best 0.3096 last 0.472 rows 255 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-53127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 2.6 | overflow best 0.3051 last 0.552 rows 130 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-2607104 | ot_s81sl_leaf__t38 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1378/1378 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-2529302 | ot_s81sl_leaf__t44 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1964/1964 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_3_place_gp | 4.7 | overflow best 0.249 last 0.249 rows 271 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3118675 | ot_s81sl_leaf__t53 | 3_3_place_gp | 3.0 | overflow best 0.3102 last 0.3124 rows 213 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-770239 | ot_s81sl_leaf__t61 | 3_3_place_gp | 2.4 | overflow best 0.3155 last 0.5069 rows 63 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-1159458 | serdes__t15 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3528791 | serdes__t15 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9334 last 0.9359 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-1997541 | serdes__t3 | 1_2_yosys | 0.6 | last meaningful line 0.1 h ago (369/369 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3791505 | serdes__t3 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.9481 last 0.9481 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 12.1 | last meaningful line 0.1 h ago (1922/1922 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 12.8 | last meaningful line 0.3 h ago (160/160 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 11.3 | last meaningful line 1.4 h ago (156/156 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_2_route | 12.8 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 12.4 | last meaningful line 0.1 h ago (1897/1897 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 12.4 | repair_Remaining best 365770 last 365770 rows 111 | YOUNG: evidence 4.4 h < 6 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | abstract_exact | 15.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 10.9 | last meaningful line 0.0 h ago (1150/1150 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.8181 last 0.8181 rows 31 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-4005581 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.7 | overflow best 0.7123 last 0.7123 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3421688 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 2.9 | repair_Remaining best 236614 last 236614 rows 52 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1318045 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 2.3 | overflow best 0.453 last 0.453 rows 33 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 11.9 | last meaningful line 0.3 h ago (2585/2635 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 5_1_grt | 7.7 | repair_TNS best 37531.3 last 37531.3 rows 37 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 5.2 | last meaningful line 5.0 h ago (90/90 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-1247420-24058 | 1247420 | pinscan | 1.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2036063-29147 | 2036063 | drt | 0.6 | last meaningful line 0.1 h ago (230/230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 4.8 | last meaningful line 0.0 h ago (1043/1043 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-2442682-20045 | 2442682 | drt | 0.4 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2532953-5265 | 2532953 | wire_fresh.otrun | 0.3 | last meaningful line 0.3 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2585205-26693 | 2585205 | drt | 0.3 | last meaningful line 0.1 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 4.6 | last meaningful line 0.4 h ago (579/579 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 4.6 | last meaningful line 0.1 h ago (1136/1136 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-2719565-30012 | 2719565 | 5_1_grt | 1.9 | last meaningful line 1.0 h ago (202/211 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2732296-31664 | 2732296 | drt | 0.2 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2751904-30864 | 2751904 | drt | 0.2 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2753417-22274 | 2753417 | place | 0.2 | last meaningful line 0.1 h ago (535/535 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2840047-12482 | 2840047 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2937111-654 | 2937111 | drt | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2965827-7211 | 2965827 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2987680-32648 | 2987680 | drt | 0.0 | last meaningful line -0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 4.4 | last meaningful line 2.3 h ago (203/208 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 4.3 | last meaningful line 0.0 h ago (693/693 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-382952-29922 | 382952 | drt | 3.9 | last meaningful line 0.0 h ago (946/946 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 5.6 | last meaningful line 0.1 h ago (844/844 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-623314-17980 | 623314 | drt | 1.3 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-666996-21925 | 666996 | drt | 1.3 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-854116-20664 | 854116 | drt | 3.7 | last meaningful line 0.2 h ago (667/667 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-854384-22731 | 854384 | drt | 3.7 | last meaningful line 0.1 h ago (633/633 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-856862-24947 | 856862 | drt | 3.7 | last meaningful line 0.2 h ago (532/532 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 3.6 | last meaningful line 0.1 h ago (537/537 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 2.9 | last meaningful line 1.0 h ago (283/284 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (1320/1380 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-309172 | col_h9_r2__t1 | 5_2_route | 3.0 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | 5_2_route | 2.9 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_ft__cla4a25d77-1776410 | coll_ft | 5_2_route | 2.5 | last meaningful line 0.2 h ago (257/258 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-325782 | hd_lep0N | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1565148 | kv3_hg_v1__r889141819 | 3_5_place_dp | 2.6 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-1615608 | kv3_hg_v1__r88f4bfb40 | 3_5_place_dp | 2.6 | last meaningful line 0.2 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-348625 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.5578 last 0.5578 rows 29 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-171288 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.3366 last 0.3366 rows 33 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 5.1 | overflow best 0.2976 last 0.4229 rows 310 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_5_place_dp | 5.6 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 5.6 | overflow best 0.2977 last 0.5196 rows 472 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 3_3_place_gp | 4.4 | overflow best 0.3028 last 0.4098 rows 314 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3889384 | ot_s81sl_leaf__t53 | 5_2_route | 3.3 | last meaningful line 0.2 h ago (150/150 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-1079228 | sle_hc1 | 3_3_place_gp | 2.8 | overflow best 0.299 last 0.3123 rows 133 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1973763 | sle_st_a_v2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 16.3 | drt_violations best 60353 last 60353 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-1622361 | slw_sc_v2 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1214232 | slw_st_a_v1 | 3_3_place_gp | 0.7 | overflow best 0.2257 last 0.2257 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2032935 | slw_su_c | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 6.0 | last meaningful line 1.5 h ago (311/312 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1270035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1991564 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 2.4 | overflow best 0.518 last 0.518 rows 34 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | eco2-base-1644178 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | eco2-base-3173203 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | 3_3_place_gp | 0.3 | overflow best 0.9586 last 0.9586 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-1661950-13647 | 1661950 | drt | 0.5 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1772335-28083 | 1772335 | drt | 0.4 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | - | 9.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1937696-26459 | 1937696 | drt | 0.3 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1973544-6514 | 1973544 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1999270-10936 | 1999270 | drt | 0.3 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2163205-28808 | 2163205 | drt | 0.2 | last meaningful line 0.2 h ago (217/217 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2218341-11568 | 2218341 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2244877-7506 | 2244877 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2261861-11400 | 2261861 | drt | 0.2 | last meaningful line 0.1 h ago (215/215 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2385922-17740 | 2385922 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 6.3 | last meaningful line 1.5 h ago (1294/1295 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | macros_only_2 | 6.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | macros_only_3 | 6.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 5.6 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-456390-12884 | 456390 | route | 1.1 | last meaningful line 0.5 h ago (114/114 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-649452-24054 | 649452 | 3_3_place_gp | 2.9 | overflow best 0.099 last 0.0998 rows 419 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-697067-21281 | 697067 | 5_2_route | 1.0 | last meaningful line 0.3 h ago (266/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 5_1_grt | 27.3 | last meaningful line 0.5 h ago (182/182 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_2_route | 6.8 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3638618 | kv3_pc | 3_3_place_gp | 3.0 | overflow best 0.3365 last 0.3365 rows 33 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3636210 | kv3_pc | 3_3_place_gp | 3.0 | overflow best 0.2028 last 0.2028 rows 40 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3192821 | kv3_pc_v1 | 3_3_place_gp | 3.3 | overflow best 0.7366 last 0.7554 rows 15 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3142719 | kv3_pc_v1 | 3_3_place_gp | 3.3 | overflow best 0.6579 last 0.6579 rows 27 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-2302219 | ot_s81sl_leaf__t12 | 3_3_place_gp | 1.0 | overflow best 0.3076 last 0.5436 rows 58 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2292337 | ot_s81sl_leaf__t14 | 3_3_place_gp | 1.1 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 5.3 | overflow best 0.2966 last 0.588 rows 429 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2492686 | ot_s81sl_leaf__t28 | 3_3_place_gp | 1.0 | overflow best 0.4027 last 0.4278 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3983625 | ot_s81sl_leaf__t29 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (266/266 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-2563094 | ot_s81sl_leaf__t30 | 3_3_place_gp | 0.9 | overflow best 0.3665 last 0.3665 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2537000 | ot_s81sl_leaf__t31 | 3_3_place_gp | 0.9 | last meaningful line 0.5 h ago (96/96 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-4158312 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.7 | overflow best 0.2995 last 0.4063 rows 309 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-5930 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.7 | overflow best 0.3043 last 0.5017 rows 274 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-2391489 | ot_s81sl_leaf__t46 | 3_3_place_gp | 1.0 | overflow best 0.3747 last 0.3972 rows 32 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-196933 | ot_s81sl_leaf__t47 | 3_3_place_gp | 2.6 | overflow best 0.2972 last 0.3552 rows 265 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t50-3983736 | ot_s81sl_leaf__t50 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-86470 | ot_s81sl_leaf__t56 | 3_3_place_gp | 2.6 | overflow best 0.3044 last 0.6605 rows 252 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t58-4171957 | ot_s81sl_leaf__t58 | 3_3_place_gp | 2.7 | overflow best 0.2983 last 0.5913 rows 308 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t60-1459784 | ot_s81sl_leaf__t60 | 3_3_place_gp | 1.6 | overflow best 0.3023 last 0.4113 rows 168 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t66-25216 | ot_s81sl_leaf__t66 | 3_3_place_gp | 2.6 | overflow best 0.3003 last 0.4806 rows 256 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-2512071 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (290/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t70-157900 | ot_s81sl_leaf__t70 | 3_3_place_gp | 2.6 | overflow best 0.2992 last 0.6683 rows 271 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | abstract_exact | 4.9 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3708524 | ot_s81sl_leaf__t74 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8198 last 0.8628 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-2527719 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (308/308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t9-2527537 | ot_s81sl_leaf__t9 | 3_3_place_gp | 0.9 | overflow best 0.4169 last 0.4286 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-phy__t1-3552780 | phy__t1 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-3985343 | serdes__t14 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-3994609 | serdes__t16 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-3748075 | serdes__t2 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (342/342 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 6.0 | last meaningful line 2.0 h ago (324/325 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 11.5 | drt_violations best 53584 last 53584 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 6.0 | last meaningful line 1.5 h ago (315/316 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_TT | 16.9 | last meaningful line 0.5 h ago (2733/2733 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3985206 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2707364 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.8 | repair_Viol best 4029 last 4029 rows 702 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2343776 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.0 | overflow best 0.683 last 0.683 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3129291 | svc_hi_dsdv_svc_rs__t1_rs | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3985037 | svc_hi_dsdv_svc_rs__t2_att | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-3995204 | svc_hi_dsdv_svc_rs__t3 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2613989 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.9 | overflow best 0.8147 last 0.8195 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1339327 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.7 | last meaningful line 0.2 h ago (71/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1881825 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 1.3 | repair_Viol best 4033 last 4033 rows 1209 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | otc-2727125-26653 | 2727125 | drt | 0.8 | last meaningful line 0.1 h ago (293/293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2970195-9492 | 2970195 | drt | 0.7 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3033616-20090 | 3033616 | gen_lint_yosys | 0.7 | last meaningful line 0.5 h ago (103/103 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3169810-7175 | 3169810 | drt | 0.6 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3398402-22995 | 3398402 | drt | 0.4 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3732505-9328 | 3732505 | drt | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_0 | 6.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_3 | 6.2 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3977542-6908 | 3977542 | fresh | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3978117-1526 | 3978117 | fresh | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3984963-14887 | 3984963 | fresh | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3991396-15899 | 3991396 | merge | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-b0gap_hold_eco_1206-i1-2078596 | b0gap_hold_eco_1206-i1 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 4.6 | last meaningful line 4.5 h ago (10/10 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_2_route | 7.4 | drt_violations best 80816 last 80816 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | 5_2_route | 7.8 | last meaningful line 0.1 h ago (298/299 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 5_1_grt | 7.8 | last meaningful line 0.3 h ago (183/183 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 20.9 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 15.7 | last meaningful line 1.3 h ago (282/283 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 16.0 | last meaningful line 1.5 h ago (282/283 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 7.1 | last meaningful line 4.5 h ago (1217/1225 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 31.2 | drt_violations best 16597 last 16597 rows 4 | before-window best 80375, window best 16597 | PROGRESS: drt_violations improved 79.4 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 15.2 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 7.3 | last meaningful line 1.5 h ago (288/289 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 15.2 | drt_violations best 99039 last 99039 rows 1 | before-window best 99039, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 12.1 | last meaningful line 0.5 h ago (289/290 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 12.4 | drt_violations best 39686 last 39686 rows 1 | before-window best 39686, window best 39686 | PROGRESS: drt_violations: active iteration at 11635 < best completed total 39686 (in-itera |  |
| epyc7 | dpkit-kit-1505622 | kit | pregrt_ff_hold | 15.5 | last meaningful line 0.2 h ago (2485/2485 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 15.5 | last meaningful line 1.8 h ago (2357/2357 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 12.4 | last meaningful line 1.0 h ago (290/291 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 21.4 | repair_TNS best 14.168 last 14.168 rows 6 | before-window best 37.257, window best 14.168 | PROGRESS: repair_TNS improved 62.0 % in window |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 19.0 | drt_violations best 128255 last 128255 rows 1 | before-window best 128255, window best 128255 | PROGRESS: drt_violations: active iteration at 96275 < best completed total 128255 (in-iter |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | pregrt_ff_hold | 14.9 | repair_TNS best 153220 last 153220 rows 2072 | before-window best 1.53238e+06, window best 153220 | PROGRESS: repair_TNS improved 90.0 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 23.7 | grt_hold_TNS best 1.14925e+06 last 1.14925e+06 rows 23 | before-window best 1.35751e+06, window best 1.14925e+06 | PROGRESS: grt_hold_TNS improved 15.3 % in window |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 6.3 | last meaningful line 0.0 h ago (6375/6375 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 23.0 | drt_violations best 3747 last 3747 rows 14 | before-window best 10477, window best 3747 | PROGRESS: drt_violations improved 64.2 % in window |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 22.2 | drt_violations best 151001 last 151001 rows 1 | before-window best 151001, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 21.6 | repair_TNS best 143.137 last 143.137 rows 8 | before-window best 237.777, window best 143.137 | PROGRESS: repair_TNS improved 39.8 % in window |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 7.6 | drt_violations best 291007 last 291007 rows 1 | before-window best 291007, window best 291007 | PROGRESS: drt_violations: active iteration at 255033 < best completed total 291007 (in-ite |  |
| epyc9 | otc-2034527-20180 | 2034527 | route | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 6.9 | last meaningful line 0.4 h ago (329/329 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 22.0 | last meaningful line 0.1 h ago (681/681 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 8.2 | drt_violations best 195033 last 195033 rows 1 | before-window best 195033, window best 195033 | PROGRESS: drt_violations: active iteration at 76226 < best completed total 195033 (in-iter |  |
