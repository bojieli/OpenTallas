# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'NO-DATA': 50, 'YOUNG': 217, 'EXCLUDED': 3, 'PROGRESS': 11, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 12.7 | overflow best 0.2952 last 0.306 rows 462 | before-window best 0.2952, window best 0.2984 | NO-PROGRESS: overflow best 0.2984 vs 0.2952 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (SVC-ARRIVAL decides; ne |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:24684 -> 10:6797 | GRT-LABEL: DESIGN-FAIL: overflow 6797 at round 10 > 1000 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3024570 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:17977 -> 10:18073 | GRT-LABEL: DESIGN-FAIL: overflow 18073 at round 10 > 1000 |  |
| epyc10 | ap-render-dpkit-kv3_pc__cl254f2e73__r872e39b5a-160-2680171 | ap-render-dpkit-kv3_pc | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | ap-render-dpkit-kv3_pc__cl5a95b461__r882954158-160-2680594 | ap-render-dpkit-kv3_pc | dump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--2050707 | ap-render-dpkit-kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | ap-render-otc-2022615-17364-1756022 | ap-render-otc-2022615-17364 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | ap-render-otc-2022615-17364-2681022 | ap-render-otc-2022615-17364 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (161/161 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1604822 | kv3_pc | 4_1_cts | 4.1 | last meaningful line 1.5 h ago (5200/5200 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_5_place_dp | 4.0 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_5_place_dp | 11.1 | last meaningful line 3.3 h ago (78/78 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t14-1078148 | ot_s81sl_leaf__t14 | 3_3_place_gp | 1.5 | overflow best 0.3255 last 0.4991 rows 63 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t23-1382934 | ot_s81sl_leaf__t23 | 3_3_place_gp | 1.3 | overflow best 0.3038 last 0.477 rows 164 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-72201 | ot_s81sl_leaf__t26 | 3_3_place_gp | 2.2 | overflow best 0.2993 last 0.3061 rows 440 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1140545 | ot_s81sl_leaf__t29 | 3_3_place_gp | 1.5 | overflow best 0.2991 last 0.4065 rows 209 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 4.0 | overflow best 0.3006 last 0.3058 rows 724 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_3_place_gp | 2.2 | overflow best 0.2981 last 0.5283 rows 395 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t41-495352 | ot_s81sl_leaf__t41 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (275/277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1066147 | ot_s81sl_leaf__t62 | 3_3_place_gp | 1.5 | overflow best 0.2999 last 0.5087 rows 196 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t66-323796 | ot_s81sl_leaf__t66 | 3_3_place_gp | 2.0 | overflow best 0.3041 last 0.6048 rows 225 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-stage1-3782331 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 2.6 | last meaningful line 1.3 h ago (6258/6258 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-1137571 | ot_s81sl_leaf__t9 | 3_3_place_gp | 1.5 | overflow best 0.2995 last 0.5866 rows 143 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 5_2_route | 4.4 | last meaningful line 0.3 h ago (284/285 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | postcts_gate_TT | 4.3 | last meaningful line -0.0 h ago (7084/7084 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.0 | last meaningful line 2.3 h ago (81/81 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.1 | overflow best 0.3052 last 0.4544 rows 63 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | eco2-base-2662899 | eco2-base | signoff | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-1471912 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | 5_2_route | 1.2 | drt_violations best 93 last 93 rows 4 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | otc-1405609-14348 | 1405609 | psm | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 11.6 | repair_Violations best 61 last 92 rows 32 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-3516-4492 | 3516 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-40540-8048 | 40540 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 5.1 | drt_violations best 197382 last 197382 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | ppr-dpkit-kv3_pc__cl254f2e73__r872e39b5a-160-1726018 | ppr-dpkit-kv3_pc | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | ppr-dpkit-kv3_pc__cl5a95b461__r882954158-160-1427925 | ppr-dpkit-kv3_pc | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8e08b358d--1095335 | ppr-dpkit-kv3_pc_v1 | tcl | 1.5 | last meaningful line 1.3 h ago (6/6 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | s81disp-eco-t60b | s81disp-eco-t60b | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2340671_pg_95488 | so_2340671_pg_95488 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2795078_short_8a54ca49a9 | so_2795078_short_8a54ca49a9 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_373773_pg_40006 | so_373773_pg_40006 | s2close.queue | 1.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | so_682153_pg_63316 | so_682153_pg_63316 | s2close.queue | 1.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-kv3_pc_v1__cl23f6a148-3878282-1884869 | ap-render-dpkit-kv3_pc_v1 | dump | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-kv3_pc_v1__cl23f6a148-3878282-2122746 | ap-render-dpkit-kv3_pc_v1 | dump | 0.7 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | ap-render-otc-2536644-22929-1662769 | ap-render-otc-2536644-22929 | dump | 1.2 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | ap-render-otc-2536644-22929-2122954 | ap-render-otc-2536644-22929 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-otc-2539318-21371-1397720 | ap-render-otc-2539318-21371 | dump | 1.5 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-1465131 | bk_sel__t2 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2419061 | cbn_q00 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7142/7142 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-1333534 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.5 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (8589/8589 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 7.4 | last meaningful line 0.1 h ago (7336/7336 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2798341 | hd_lep0N | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn-2043118 | hd_spn | 5_2_route | 0.8 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-3048031 | kv3_hg_v1p2 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (7501/7501 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 3.2 | last meaningful line 1.8 h ago (8644/8644 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-845390 | kv3_pc_v1 | 2_1_floorplan | 2.1 | repair_Viol best 8515 last 8515 rows 1140 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 7.4 | last meaningful line 1.5 h ago (212/215 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 5_2_route | 5.6 | drt_violations best 79029 last 79029 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-632660 | ot_s81sl_leaf__t34 | 3_3_place_gp | 2.3 | overflow best 0.298 last 0.5434 rows 534 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-711086 | ot_s81sl_leaf__t38 | 3_3_place_gp | 2.2 | overflow best 0.2984 last 0.4208 rows 496 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2748109 | ot_s81sl_leaf__t46 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 8.6 | drt_violations best 51536 last 51536 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2743611 | ot_s81sl_leaf__t7 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 5_1_grt | 7.4 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 5_2_route | 9.7 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1111714 | sle_sc_v1 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (8736/8736 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.6 | last meaningful line 0.2 h ago (98/98 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2252112-15571 | 2252112 | FF.client | 0.6 | last meaningful line 0.3 h ago (26/26 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2341892-50 | 2341892 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2413636-24316 | 2413636 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 4.2 | repair_Violations best 8 last 8 rows 20 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-2539318-21371 | 2539318 | 3_5_place_dp | 4.2 | last meaningful line 2.5 h ago (71/71 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | ppr-otc-2536644-22929-1649920 | ppr-otc-2536644-22929 | tcl | 1.2 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | ppr-otc-2539318-21371-1389950 | ppr-otc-2539318-21371 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | so_1372327_pg_7685 | so_1372327_pg_7685 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | so_1847485_pg_80766 | so_1847485_pg_80766 | pg_check | 0.7 | last meaningful line 0.3 h ago (2016/2016 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_2062155_pg_48179 | so_2062155_pg_48179 | pg_check | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_2259995_pg_86475 | so_2259995_pg_86475 | pg_check | 0.5 | last meaningful line 0.4 h ago (20/20 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | ap-render-df60dc11fc42-3412486 | ap-render-df60dc11fc42 | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-490438-1930374 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-490438 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-1870791 | cbx_q10 | abstract_exact | 3.2 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.2 | last meaningful line 1.5 h ago (57/57 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-2869302 | kit | 5_1_grt | 4.7 | last meaningful line 0.8 h ago (291/1296 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_2_route | 24.4 | drt_violations best 139480 last 139480 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | 5_2_route | 4.0 | drt_violations best 42365 last 42365 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 5_2_route | 4.5 | drt_violations best 33383 last 33383 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6979/6979 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 4.7 | overflow best 0.2982 last 0.5121 rows 1014 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-188977 | ot_s81sl_leaf__t4 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-4081999 | ot_s81sl_leaf__t47 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (8392/8392 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | 3_3_place_gp | 5.2 | overflow best 0.2979 last 0.5186 rows 723 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-3315425 | ot_s81sl_leaf__t54 | 5_1_grt | 2.3 | last meaningful line 0.7 h ago (272/1282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-1737264 | ot_s81sl_leaf__t68 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (6824/6824 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7968/7968 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-4089653 | ot_s81sl_leaf__t71 | 3_3_place_gp | 4.3 | overflow best 0.2085 last 0.2085 rows 918 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-197468 | serdes__t14 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_2_route | 8.3 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_2_route | 25.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 26.1 | drt_violations best 72392 last 72392 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | postcts_gate_FF | 24.6 | last meaningful line -0.0 h ago (31395/31395 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | abstract_exact | 14.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_2_route | 25.6 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_2_route | 24.2 | last meaningful line 0.1 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (13017/13017 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-2305692-25964 | 2305692 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_1058536_pg_60500 | so_1058536_pg_60500 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1762143_ff_46330 | so_1762143_ff_46330 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_1762143_tt_46330 | so_1762143_tt_46330 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_1796460_ff_82470 | so_1796460_ff_82470 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_1796460_tt_82470 | so_1796460_tt_82470 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_2929310_pg_80915 | so_2929310_pg_80915 | pg_check | 0.1 | last meaningful line 0.1 h ago (27/27 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3910248_pg_20606 | so_3910248_pg_20606 | s2close.queue | 1.8 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | so_531818_pg_15259 | so_531818_pg_15259 | s2close.queue | 0.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_85505_ff_19957 | so_85505_ff_19957 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | so_85505_tt_19957 | so_85505_tt_19957 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles_tiles_plan | tiles_head14_tiles_tiles_plan | plan | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-kv3_pc__cl254f2e73__r8b421e514-825-2580998 | ap-render-dpkit-kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc__cl5a95b461__r85c02c25c-816-2583415 | ap-render-dpkit-kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027--2585226 | ap-render-dpkit-kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0--2587378 | ap-render-dpkit-kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8422a4b86--2590099 | ap-render-dpkit-kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f--2591698 | ap-render-dpkit-kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e--2593169 | ap-render-dpkit-kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3--2595031 | ap-render-dpkit-kv3_pc_v1 | dump | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ap-render-otc-3257904-31902-2598458 | ap-render-otc-3257904-31902 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-otc-3257904-31902-914161 | ap-render-otc-3257904-31902 | dump | 1.2 | last meaningful line 1.2 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | ap-render-otc-3361188-15327-2598927 | ap-render-otc-3361188-15327 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 5_2_route | 2.7 | last meaningful line 0.3 h ago (282/283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 6.3 | last meaningful line 0.5 h ago (1289/2295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 7.4 | last meaningful line 3.8 h ago (1283/2309 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 4.5 | last meaningful line 1.5 h ago (1283/2303 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_2_route | 4.6 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-1949151 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1966557 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-1866429 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 4_1_cts | 8.6 | last meaningful line 0.3 h ago (9334/9334 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (9866/9866 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 6_report | 8.6 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 2.3 | last meaningful line 1.5 h ago (376/376 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_5_place_dp | 4.6 | last meaningful line 1.5 h ago (127/127 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 1.5 h ago (47/47 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2671025 | kv3_pc_v1 | 3_3_place_gp | 3.5 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_4_place_resized | 4.4 | last meaningful line 1.5 h ago (390/390 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-1488223 | kv3_pc_v1 | 3_3_place_gp | 3.7 | overflow best 0.4836 last 0.4836 rows 30 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 1.5 h ago (47/47 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 4.6 | last meaningful line 1.5 h ago (59/59 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t1-1904078 | ot_s81sl_kv_leaf__t1 | 3_3_place_gp | 0.7 | overflow best 0.2974 last 0.3362 rows 97 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-place-direct-966787 | ot_s81sl_leaf__t11-place-direct | 3_5_place_dp | 2.3 | last meaningful line 1.4 h ago (146/146 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t22-2237631 | ot_s81sl_leaf__t22 | 3_3_place_gp | 0.6 | overflow best 0.5958 last 0.5958 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t42-2267768 | ot_s81sl_leaf__t42 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2036059 | ot_s81sl_leaf__t44 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (188/188 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-652786 | ot_s81sl_leaf__t53 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2249179 | ot_s81sl_leaf__t61 | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (277/277 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1480338 | sle_fe_v2 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (11054/11054 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (11054/11054 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (4986/4986 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2535642 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.5 | repair_Viol best 4030 last 4030 rows 357 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1074540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.2 | overflow best 0.2975 last 0.3381 rows 117 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2083859 | svc_hi_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.9 | last meaningful line 1.5 h ago (70/70 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-1546049-24167 | 1546049 | s2close.queue | 4.5 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | otc-1956804-10155 | 1956804 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 5.7 | last meaningful line 4.0 h ago (1217/1268 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | otc-2833356-18685 | 2833356 | generate_abstract | 0.4 | last meaningful line 0.2 h ago (82/82 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2834021-27946 | 2834021 | generate_abstract | 0.4 | last meaningful line 0.2 h ago (82/82 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 9.8 | repair_Violations best 36 last 44 rows 15 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-332794-29005 | 332794 | 3_5_place_dp | 9.5 | last meaningful line 3.0 h ago (72/72 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 9.8 | repair_Violations best 582 last 590 rows 77 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-3542213-15619 | 3542213 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-580789-17279 | 580789 | 3_5_place_dp | 9.4 | last meaningful line 2.8 h ago (70/70 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | ppr-dpkit-kv3_pc__cl254f2e73__r8b421e514-825-3099907 | ppr-dpkit-kv3_pc | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | ppr-otc-332794-29005-371228 | ppr-otc-332794-29005 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | ppr-otc-580789-17279-879338 | ppr-otc-580789-17279 | tcl | 1.2 | last meaningful line 1.2 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_2355054_pg_1276 | so_2355054_pg_1276 | s2close.queue | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2783714_pg_79521 | so_2783714_pg_79521 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2816245_pg_47580 | so_2816245_pg_47580 | s2close.queue | 0.3 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3346089_short_30faf40f5a | so_3346089_short_30faf40f5a | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_722594_short_7553f80715 | so_722594_short_7553f80715 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ap-render-ap-render-otc-1639557-11742-1963052-2253274 | ap-render-ap-render-otc-1639557-11742-1963052 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-1640948-2918390 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-1640948 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-otc-1639557-11742-1963052 | ap-render-otc-1639557-11742 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-otc-1639557-11742-2919480 | ap-render-otc-1639557-11742 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-otc-809641-2001-2587669 | ap-render-otc-809641-2001 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 7.2 | overflow best 0.682 last 0.8697 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 6.2 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 5.7 | drt_violations best 37984 last 37984 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 7.3 | drt_violations best 63394 last 63394 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1477059 | kv3_hgi_v2 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (411/412 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 2_1_floorplan | 3.3 | last meaningful line 2.5 h ago (1426/1426 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 3_3_place_gp | 3.7 | overflow best 0.1226 last 0.1226 rows 46 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 5_1_grt | 9.9 | last meaningful line 1.5 h ago (144/144 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 10.0 | drt_violations best 48231 last 48231 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3561534 | ot_s81sl_leaf__t13 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-place-direct-3535864 | ot_s81sl_leaf__t3-place-direct | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2469561 | ot_s81sl_leaf__t36 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5403/5403 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3550800 | ot_s81sl_leaf__t37 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 5_2_route | 3.2 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-stage1-328115 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 2.5 | last meaningful line 1.3 h ago (4943/4943 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-3478661 | ot_s81sl_leaf__t73 | 1_synth | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_3_place_gp | 4.7 | overflow best 0.2997 last 0.5792 rows 425 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1389570 | ot_s81sl_leaf__t74 | postcts_gate_FF | 1.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 11.6 | last meaningful line 3.3 h ago (97/97 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2819530 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t5-3425998 | svc_hi_dsdv_svc_rs__t5 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (10768/10768 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 10.6 | overflow best 0.3106 last 0.4298 rows 133 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 9.9 | repair_Violations best 33 last 52 rows 37 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-3105838-24376 | 3105838 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-809641-2001 | 809641 | stage1 | 2.1 | last meaningful line 1.9 h ago (3/3 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-983636-1539 | 983636 | s2close.queue | 2.0 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | ppr-otc-1639557-11742-1942534 | ppr-otc-1639557-11742 | tcl | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | prd-ectlk_slew-prd3-3570262 | ectlk_slew-prd3 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2572997_pg_41412 | so_2572997_pg_41412 | s2close.queue | 0.6 | last meaningful line 0.4 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | ap-render-ap-render-dpkit-kv3_pc_v1__cl7f648944__r-1603803 | ap-render-ap-render-dpkit-kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | ap-render-ap-render-dpkit-kv3_pc_v1__cl7f648944__r-1694431 | ap-render-ap-render-dpkit-kv3_pc_v1 | dump | 1.2 | last meaningful line 0.8 h ago (15/15 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r884969661--3223899 | ap-render-dpkit-kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r884969661--520758 | ap-render-dpkit-kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r817e6c402--3227795 | ap-render-dpkit-kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r817e6c402--514624 | ap-render-dpkit-kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8898d69cf--523149 | ap-render-dpkit-kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8b2213035--3670796 | ap-render-dpkit-kv3_pc_v1 | 4_1_cts | 1.7 | last meaningful line 1.5 h ago (7683/7683 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8c6505067--517651 | ap-render-dpkit-kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | colcredit_mergeg | colcredit_mergeg | diag | 2.6 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | colcredit_mergeh | colcredit_mergeh | route | 0.3 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 4_1_cts | 5.0 | repair_Remaining best 381047 last 381047 rows 55 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3449281 | cbn_q11 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (277/280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 5_2_route | 2.7 | last meaningful line 0.3 h ago (1280/1281 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (11992/11992 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | selrange | 2.6 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 3.3 | last meaningful line 1.5 h ago (135/135 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | 2_1_floorplan | 3.5 | last meaningful line -0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 3.0 | last meaningful line 1.3 h ago (130/130 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-2614939 | kv3_hub_Wo | 3_3_place_gp | 2.3 | overflow best 0.0977 last 0.0999 rows 181 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2660150 | kv3_pc_v1 | 2_1_floorplan | 2.3 | last meaningful line 1.5 h ago (1343/1343 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2667653 | kv3_pc_v1 | 2_1_floorplan | 2.3 | last meaningful line 1.5 h ago (1343/1343 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1093681 | kv3_pc_v1 | 4_1_cts | 3.2 | last meaningful line 1.8 h ago (6752/6752 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2667953 | kv3_pc_v1 | 2_1_floorplan | 2.3 | last meaningful line 1.5 h ago (1343/1343 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1084061 | kv3_pc_v1 | 4_1_cts | 3.2 | last meaningful line 1.8 h ago (7554/7554 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-186137 | kv3_pc_v1 | 3_3_place_gp | 3.7 | overflow best 0.2043 last 0.2043 rows 40 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-3981814 | kv3_pc_v1 | 4_1_cts | 3.9 | last meaningful line 1.6 h ago (7683/7683 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4129993 | kv3_pc_v1 | 3_3_place_gp | 3.8 | overflow best 0.0979 last 0.0979 rows 46 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-2596951 | kv3_pc_v3 | 2_1_floorplan | 2.4 | repair_Viol best 8506 last 8506 rows 1071 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-2101769 | ot_s81sl_leaf__t3 | 5_1_grt | 2.6 | last meaningful line 1.8 h ago (280/1289 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t43-2426370 | ot_s81sl_leaf__t43 | 3_3_place_gp | 2.4 | overflow best 0.3046 last 0.628 rows 279 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t5-2859617 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.2 | overflow best 0.3001 last 0.5189 rows 289 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 3_3_place_gp | 2.7 | overflow best 0.2994 last 0.3074 rows 247 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t56-2385001 | ot_s81sl_leaf__t56 | 3_3_place_gp | 2.5 | overflow best 0.3036 last 0.6501 rows 257 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-2990881 | ot_s81sl_leaf__t59 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-3092597 | ot_s81sl_leaf__t67 | 3_3_place_gp | 2.0 | overflow best 0.3044 last 0.613 rows 143 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t74-2114237 | ot_s81sl_leaf__t74 | 3_3_place_gp | 2.6 | overflow best 0.2669 last 0.2669 rows 218 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-1757923 | serdes__t15 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1643707 | serdes__t2 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl05696ed1-2274419 | sle_hc0 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (9378/9378 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2922545 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2628462-18182 | 2628462 | kvsysc.eco | 2.3 | last meaningful line 0.0 h ago (1321/1321 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-2628502-11380 | 2628502 | kvsysc.eco | 2.3 | last meaningful line 0.0 h ago (1321/1321 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8b2213035--3617100 | ppr-dpkit-kv3_pc_v1 | 4_1_cts | 1.7 | last meaningful line 1.5 h ago (7683/7683 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | so_2124199_ff_75014 | so_2124199_ff_75014 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_2124199_tt_75014 | so_2124199_tt_75014 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 4.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2191128 | serdes__t15 | 4_1_cts | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-1693271 | serdes__t4 | 4_1_cts | 0.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 12.2 | LEC last write -0.0 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 16.4 | drt_violations best 564 last 564 rows 14 | before-window best 140936, window best 564 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | dpkit-gunit__t1-2417002 | gunit__t1 | 5_1_grt | 0.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-hd_lep0N_w-2091103 | hd_lep0N_w | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | tt_setup_repair | 10.1 | repair_TNS best 77669.6 last 77669.6 rows 379 | before-window best 213773, window best 77669.6 | PROGRESS: repair_TNS improved 63.7 % in window |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 25.6 | drt_violations best 66687 last 66687 rows 1 | before-window best 66687, window best 66687 | PROGRESS: drt_violations: active iteration at 24799 < best completed total 66687 (in-itera |  |
| epyc8 | dpkit-serdes__t16-860902 | serdes__t16 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 12.9 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 36.2 | drt_violations best 84 last 84 rows 23 | before-window best 1413, window best 84 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 11.8 | last meaningful line 0.0 h ago (1199/1199 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 4_1_cts | 3.8 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 44.7 | drt_violations best 6 last 6 rows 49 | before-window best 63, window best 6 | END-EARLY: flat low plateau at 6 violations: route ends after the running iteration, ECO ne |  |
