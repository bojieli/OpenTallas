# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 15:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 2, 'GRT-LABEL': 23, 'YOUNG': 212, 'NO-DATA': 8, 'EXCLUDED': 1, 'KEEP': 6, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 12.2 | last meaningful line 11.8 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 15.7 | repair_Violations best 6 last 24 rows 86 | before-window best 6, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | tt_setup_repair_grt | 10.1 | repair_Viol best 1159 last 1159 rows 45 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -322.13 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | tt_setup_repair | 5.0 | repair_Viol best 3927 last 3927 rows 41 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -507.61 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 11.7 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 7.2 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 11.5 | grt rounds 2 overflow 5:51454 -> 10:34921 | GRT-LABEL: DESIGN-FAIL: overflow 34921 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t26-3516501 | ot_s81sl_leaf__t26 | 5_1_grt | 4.5 | grt rounds 2 overflow 5:75679 -> 10:51152 | GRT-LABEL: DESIGN-FAIL: overflow 51152 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:33336 -> 10:6219 | GRT-LABEL: DESIGN-FAIL: overflow 6219 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t5-1075919 | ot_s81sl_leaf__t5 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:88745 -> 10:35744 | GRT-LABEL: DESIGN-FAIL: overflow 35744 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:39121 -> 10:13274 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 9.5 | grt rounds 2 overflow 5:61339 -> 10:42853 | GRT-LABEL: DESIGN-FAIL: overflow 42853 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 15.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 6.2 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: overflow 40533 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 14.5 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:27273 -> 10:17536 | GRT-LABEL: DESIGN-FAIL: overflow 17536 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 3.3 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: overflow 54774 at round 10 > 1000 |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:2201 -> 10:1873 | GRT-LABEL: DESIGN-FAIL: overflow 1873 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 12.1 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-3295542 | cbf_q01_s2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 11.7 | repair_TNS best 346657 last 346657 rows 7 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | tt_setup_repair | 1.5 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 26500.2 last 26500.2 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 19529.4 last 19529.4 rows 278 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2529437 | dsdv_slice_c1x_C__t1 | selrange | 1.0 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2755316 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-3020746 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3754324 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t6-2683532 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.3902 last 0.3902 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2930072 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-26717 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-3549631 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.8 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-2401923 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 3.5 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2210369 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.2 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-2244735 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_2_route | 11.4 | last meaningful line 0.1 h ago (297/298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-3972767 | slice_station__t37 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__cl1ea9de02-3994785 | slice_station__t40 | 3_3_place_gp | 0.2 | overflow best 0.218 last 0.218 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t43-3910503 | slice_station__t43 | 3_3_place_gp | 0.3 | overflow best 0.2864 last 0.2864 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 6_report | 13.4 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 13.4 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.1 | last meaningful line 0.1 h ago (657/657 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.2 | overflow best 0.7869 last 0.7869 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 2.1 | overflow best 0.8018 last 0.8018 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.2 | overflow best 0.7766 last 0.7766 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 0.4 | last meaningful line 0.1 h ago (1514/1514 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-107117-28444 | 107117 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 5.3 | drt_violations best 1569 last 1569 rows 8 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-1156042 | cbn_q11 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | 5_2_route | 3.7 | drt_violations best 353 last 353 rows 6 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (277/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 3_3_place_gp | 2.9 | overflow best 0.0911 last 0.0911 rows 89 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (625/625 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-3718630 | kv3_pv_v4n | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7699/7699 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-1016226 | kv3_pve | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-1200356 | kv3_pve | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-995555 | kv3_pve | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | 5_1_grt | 5.3 | last meaningful line 0.5 h ago (1319/1868 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-1239201 | ot_s81sl_leaf__t23 | pregrt_ff_hold | 3.1 | repair_TNS best 823436 last 823436 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_2_route | 7.5 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t56-2871617 | ot_s81sl_leaf__t56 | 5_1_grt | 4.9 | last meaningful line 0.5 h ago (283/1291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t61-1124277 | ot_s81sl_leaf__t61 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3277649 | ot_s81sl_leaf__t65 | pregrt_ff_hold | 4.6 | repair_TNS best 1.56795e+06 last 1.56795e+06 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (7270/7270 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-1058527-4618 | 1058527 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-874529-12053 | 874529 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | qctiming-c2-coll_core-1214054 | qctiming-c2-coll_core | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | tiles_tiles_s81_Tcheck_plan | tiles_tiles_s81_Tcheck_plan | plan | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-3191116 | cbf_q11 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4003/4003 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q00__cld7bf7197-2817360 | cbn_q00 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 1.8 h ago (70/123 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 1.0 h ago (70/103 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.8 h ago (70/88 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-3251204 | col_h10_r1__t1 | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (4732/4732 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 24930.4 last 24930.4 rows 416 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 26596.7 last 26596.7 rows 537 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 1370.42 last 1370.42 rows 126 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 122694 last 122694 rows 54 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3236164 | col_h9_r1__t1 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 27860.1 last 27860.1 rows 432 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2630774 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3158080 | col_h9_r1__t1 | 3_5_place_dp | 0.4 | repair_Violations best 2078 last 2078 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 50828.6 last 50828.6 rows 786 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3257652 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4986/4986 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 6928.5 last 6928.5 rows 77 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3518104 | col_h9_r2__t1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | tt_setup_repair | 2.0 | repair_TNS best 798.602 last 798.602 rows 449 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | tt_setup_repair | 3.1 | repair_TNS best 136814 last 136814 rows 752 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 13.6 | last meaningful line 0.8 h ago (278/1287 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 2.6 | repair_TNS best 813374 last 813374 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (10657/10657 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | tt_setup_measure_grt | 5.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | hat_gate_after_TT | 5.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-1960091 | serdes__t1 | 3_3_place_gp | 1.2 | overflow best 0.6434 last 0.6434 rows 75 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_2_route | 9.2 | drt_violations best 78912 last 78912 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (2132/2149 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 5.0 | drt_violations best 68092 last 68092 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cleece78ec-3486411 | slice_station__t24 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (1698/1698 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-3470377 | slice_station__t29 | 3_3_place_gp | 0.2 | overflow best 0.2957 last 0.2962 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slice_station__t41-3229052 | slice_station__t41 | 3_3_place_gp | 0.3 | overflow best 0.2378 last 0.2378 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slice_station__t52-3237529 | slice_station__t52 | 3_3_place_gp | 0.3 | overflow best 0.3181 last 0.3321 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slice_station__t6__cl0755c26e-3168366 | slice_station__t6 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | abstract_exact | 15.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-col-h9-r1--t1--cl49d7a23e--pv58f6356d-dump-3478823 | col-h9-r1--t1--cl49d7a23e--pv58f6356d-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 8.7 | last meaningful line 0.1 h ago (1179/1179 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 1.8 h ago (70/117 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 40803.5 last 40803.5 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 2.1 h ago (70/123 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (70/79 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2650438 | col_h10_r2__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 9.6 | repair_Remaining best 65482 last 65482 rows 177 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 3417.42 last 3417.42 rows 147 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2616477 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2568062 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 2259.49 last 2259.49 rows 198 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2551100 | col_h9_r1__t1 | 3_5_place_dp | 0.4 | repair_Violations best 150991 last 150991 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | tt_setup_measure | 1.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 3.0 | repair_TNS best 78641.9 last 78641.9 rows 817 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 5.7 | last meaningful line 0.8 h ago (318/1324 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 5.8 | last meaningful line 1.3 h ago (318/1326 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 5.7 | last meaningful line 1.0 h ago (318/1325 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 5.6 | last meaningful line 0.8 h ago (318/1324 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 5.7 | last meaningful line 1.5 h ago (318/1326 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 5.7 | last meaningful line 0.5 h ago (318/1324 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1725772 | kv3_hub_Wo | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (12009/12009 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 5_2_route | 12.6 | drt_violations best 42549 last 42549 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t42__clcf44e680-2482147 | slice_station__t42 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.8 | last meaningful line 3.0 h ago (49/49 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.8 | last meaningful line 3.5 h ago (49/49 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.5 | last meaningful line 2.0 h ago (63/63 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | eco2-base-4131340 | eco2-base | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | eco2-fin-2633512 | eco2-fin | 6_report | 0.4 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ap-ageom-kw-col-h9-r1--t1--cl49d7a23e--pv4bd36c74-dump-4165425 | col-h9-r1--t1--cl49d7a23e--pv4bd36c74-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | die-integ-kvroute-kit | die-integ-kvroute-kit | kit | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 81793.4 last 81793.4 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-4067401 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3857813 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 20317.3 last 20317.3 rows 127 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3736393 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5439/5439 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3890810 | col_h9_r2__t1 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 1.8 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7664/7664 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_2_route | 6.9 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (301/1308 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | hat_gate_after_FF | 8.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 15.2 | last meaningful line 4.0 h ago (59/59 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-4095586 | kv3_pv_v3 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3894704 | serdes__t3 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (324/324 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 6_report | 14.4 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t25-3672735 | slice_station__t25 | 3_3_place_gp | 0.3 | overflow best 0.4528 last 0.4531 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 14.8 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 13.6 | last meaningful line 0.2 h ago (306/307 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | tt_setup_repair | 7.0 | repair_TNS best 289689 last 289689 rows 1305 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | abstract_exact | 15.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | 5_2_route | 14.7 | drt_violations best 7939 last 7939 rows 3 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-3469433-30535 | 3469433 | signoff | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-4145678-1349 | 4145678 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4157097-17868 | 4157097 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_4107525_ff_2260 | so_4107525_ff_2260 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_4107525_tt_2260 | so_4107525_tt_2260 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | 5_2_route | 3.3 | last meaningful line 0.3 h ago (284/285 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1929478 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (70/74 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 42352.9 last 42352.9 rows 169 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.5 h ago (71/95 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2435655 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (71/83 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 17813.7 last 17813.7 rows 370 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 112547 last 112547 rows 190 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-4163323 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4475 last 0.4502 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-451755 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-40247 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.5133 last 0.5133 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4086475 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3968 last 0.3976 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_iq_C__t1-2184542 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.8789 last 0.89 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.7116 last 0.7116 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v7-3516452 | kv3_pv_v7 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2037 last 0.2037 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 3.3 | last meaningful line 1.5 h ago (273/1282 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2296376 | serdes__t12 | 3_3_place_gp | 1.3 | overflow best 0.4251 last 0.4251 rows 90 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-17035 | serdes__t15 | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | tt_setup_repair_grt | 12.7 | repair_Remaining best 64033 last 64033 rows 463 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-2550131 | sle_fw_v2 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (350/350 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 15.9 | last meaningful line 0.4 h ago (303/304 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | 5_2_route | 3.3 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | 5_2_route | 3.3 | last meaningful line 0.1 h ago (278/279 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 14.4 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | postcts_gate_FF | 3.3 | last meaningful line 0.2 h ago (1692/1692 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 3.3 | last meaningful line 1.0 h ago (300/1309 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl66b71008-4119105 | slice_station__t24 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | generate_abstract | 13.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (9009/9009 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | 5_2_route | 3.3 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | 5_2_route | 3.3 | last meaningful line 0.3 h ago (276/277 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | otc-1944409-1450 | 1944409 | gen_lint_yosys | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 1.5 h ago (70/85 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 2.0 h ago (70/108 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 62178 last 62178 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 30766.4 last 30766.4 rows 321 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 4364.71 last 4364.71 rows 360 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 3_5_place_dp | 6.0 | last meaningful line 0.1 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-709119 | serdes__t12 | 3_3_place_gp | 1.4 | overflow best 0.197 last 0.197 rows 127 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-serdes__t13-3793654 | serdes__t13 | 3_3_place_gp | 1.6 | overflow best 0.4432 last 0.4432 rows 90 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-3921093 | serdes__t15 | 3_3_place_gp | 1.5 | overflow best 0.2265 last 0.7665 rows 120 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t16-387287 | serdes__t16 | 3_3_place_gp | 1.4 | overflow best 0.2465 last 0.2465 rows 68 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1160065 | serdes__t1 | 3_3_place_gp | 1.3 | overflow best 0.8487 last 0.8619 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-924186 | serdes__t1 | 3_3_place_gp | 1.3 | overflow best 0.845 last 0.8585 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t3-1299456 | serdes__t3 | 3_3_place_gp | 2.0 | overflow best 0.1869 last 0.1979 rows 124 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-serdes__t4-1192917 | serdes__t4 | 3_3_place_gp | 1.3 | overflow best 0.943 last 0.9785 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 13.0 | last meaningful line 0.3 h ago (294/295 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | tt_setup_repair_grt | 8.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 5.6 | last meaningful line 4.0 h ago (46/46 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.5 | overflow best 0.2983 last 0.4629 rows 608 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.8535 last 0.8535 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.6 | last meaningful line 3.8 h ago (45/45 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.7 | overflow best 0.6625 last 0.6625 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-782034 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 1.3 | repair_Remaining best 171939 last 171939 rows 101 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.6 | last meaningful line 4.8 h ago (47/47 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.6 | last meaningful line 4.3 h ago (46/46 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 1.5 | repair_Remaining best 243250 last 243250 rows 80 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.6 | last meaningful line 4.3 h ago (47/47 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5_att-834016 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 1.3 | overflow best 0.6596 last 0.6596 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.6 | overflow best 0.6397 last 0.6397 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 5.5 | last meaningful line 4.3 h ago (47/47 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2120699 | kv3_pc_v1 | 3_5_place_dp | 2.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2195599 | col_h9_r2__t1 | tt_setup_repair | 1.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1865416 | col_h9_r2__t1 | tt_setup_repair | 1.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-serdes__t13-1899710 | serdes__t13 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | 5_2_route | 13.6 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 13.3 | drt_violations best 4 last 4 rows 44 | before-window best 93708, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 13.7 | last meaningful line 0.8 h ago (2359/3443 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1222554 | ot_s81sl_leaf__t24 | 5_1_grt | 3.2 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 11.7 | drt_violations best 1 last 1 rows 53 | before-window best 38253, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3178791 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3467438 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3468763 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 2.5 | grt_overflow best 0 last 173 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-slice_station__t12-3460889 | slice_station__t12 | 5_1_grt | 0.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2286339 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t16-1993958 | serdes__t16 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 15.9 | drt_violations best 1 last 1 rows 50 | before-window best 2543, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 14.3 | repair_Violations best 113 last 139 rows 151 | before-window best 532, window best 113 | PROGRESS: repair_Violations improved 78.8 % in window |  |
| epyc9 | dpkit-native59-1032838 | native59 | 5_2_route | 13.2 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 7.1 | last meaningful line 0.3 h ago (16317/16317 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 13.5 | drt_violations best 92 last 92 rows 31 | before-window best 404, window best 92 | PROGRESS: drt_violations improved 77.2 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 12.2 | drt_violations best 3 last 3 rows 50 | before-window best 36655, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 14.4 | drt_violations best 1 last 1 rows 42 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 13.5 | last meaningful line 4.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t2-1593847 | serdes__t2 | 3_5_place_dp | 2.0 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
