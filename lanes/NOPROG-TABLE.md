# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 28, 'YOUNG': 179, 'NO-DATA': 9, 'EXCLUDED': 2, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 169314 last 169314 rows 1 | before-window best 169314, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 7.2 | last meaningful line 6.8 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 8.4 | last meaningful line 8.0 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc9 | dpkit-kv3_pv_v3-1630832 | kv3_pv_v3 | pregrt_ff_hold | 7.7 | repair_TNS best 130754 last 130754 rows 1 | before-window best 130754, window best 130754 | NO-PROGRESS: repair_TNS best 130754 vs 130754 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | drt | 8.5 | last meaningful line 7.6 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 7.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc10 | dpkit-ot_s81sl_leaf__t39-790333 | ot_s81sl_leaf__t39 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:27366 -> 10:18154 | GRT-LABEL: DESIGN-FAIL: overflow 18154 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1241315 | ot_s81sl_leaf__t44 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:35145 -> 10:18071 | GRT-LABEL: DESIGN-FAIL: overflow 18071 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 8.7 | grt rounds 4 overflow 5:93767 -> 10:6297 -> 15:2210 -> 20:1982 | GRT-LABEL: DESIGN-FAIL: overflow 6297 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-701141 | hd_lep0N | 5_1_grt | 10.2 | grt rounds 2 overflow 5:51999 -> 10:48734 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t42-3003862 | ot_s81sl_leaf__t42 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:25920 -> 10:16522 | GRT-LABEL: DESIGN-FAIL: overflow 16522 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1842799 | slw_hc2 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:72762 -> 10:76717 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-coll_core-40999 | coll_core | 5_1_grt | 5.9 | grt rounds 2 overflow 5:21932 -> 10:6593 | GRT-LABEL: DESIGN-FAIL: overflow 6593 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-3132492 | kv3_hgi_v2 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:21014 -> 10:15276 | GRT-LABEL: DESIGN-FAIL: overflow 15276 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v4-1135541 | kv3_pv_v4 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-4009098 | cbf_q00 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-2059161 | cbf_q00_s2 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-492500 | cbf_q11 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:10912 -> 10:3118 | GRT-LABEL: DESIGN-FAIL: overflow 3118 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-90375 | ot_s81sl_leaf__t40 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:17360 -> 10:5591 | GRT-LABEL: DESIGN-FAIL: overflow 5591 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-98199 | ot_s81sl_leaf__t51 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:23706 -> 10:5000 | GRT-LABEL: DESIGN-FAIL: overflow 5000 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2563980 | serdes__t13 | 5_1_grt | 6.1 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-2622961 | serdes__t14 | 5_1_grt | 6.1 | grt rounds 5 overflow 5:13904 -> 10:6479 -> 15:3356 -> 20:2552 -> 25:1784 | GRT-LABEL: DESIGN-FAIL: overflow 6479 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t15__cla3d02796-2716175 | serdes__t15 | 5_1_grt | 6.0 | grt rounds 4 overflow 5:29931 -> 10:8269 -> 15:4268 -> 20:3507 | GRT-LABEL: DESIGN-FAIL: overflow 8269 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t4-2810476 | serdes__t4 | 5_1_grt | 6.0 | grt rounds 5 overflow 5:23660 -> 10:9011 -> 15:5992 -> 20:4497 -> 25:2651 | GRT-LABEL: DESIGN-FAIL: overflow 9011 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1662867 | cbn_q11 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:3980 -> 10:1418 | GRT-LABEL: DESIGN-FAIL: overflow 1418 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3131396 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.5 | grt rounds 2 overflow 5:71256 -> 10:50100 | GRT-LABEL: DESIGN-FAIL: overflow 50100 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-2374434 | kv3_hgi_v1 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:103217 -> 10:86506 | GRT-LABEL: DESIGN-FAIL: overflow 86506 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:20748 -> 10:14643 | GRT-LABEL: DESIGN-FAIL: overflow 14643 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:76558 -> 10:46801 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv-3650440 | kv3_pv | 5_1_grt | 8.6 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pve-1374605 | kv3_pve | 5_1_grt | 10.0 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v5-320188 | kv3_hgi_v5 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:71259 -> 10:65366 | GRT-LABEL: DESIGN-FAIL: overflow 65366 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3164917 | cbf_q01 | 5_2_route | 6.4 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-1831865 | cbf_q01_s2 | 5_2_route | 7.3 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-916898 | cbf_q01_s2 | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (282/1292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-749974 | cbn_q01 | 5_2_route | 8.2 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3097030 | cbn_q11 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t1-2082364 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-1713821 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2483184 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2960211 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2484344 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-2252237 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-2963856 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t9-2252328 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-918321 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-292413 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 2.3 | repair_Remaining best 289118 last 289118 rows 301 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_kv512_C__t1-288203 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1712908 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-1824105 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-1464717 | dsdv_slice_lepw_mus_C__t1 | 1_1_yosys_canonicalize | 1.3 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 6.7 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-405166 | ot_s81sl_leaf__t24 | 5_2_route | 8.4 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1841373 | ot_s81sl_leaf__t52 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | tt_setup_repair_grt | 6.4 | repair_Remaining best 6335 last 6335 rows 481 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | hat_gate_after_FF | 8.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t27-489354 | slice_station__t27 | generate_abstract | 8.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | 5_2_route | 8.4 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | hat_gate_before_TT | 8.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3298209-26927 | 3298209 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3311741-851 | 3311741 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | tt_setup_measure_grt | 0.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3270137 | col_h10_r1__t1 | 5_1_grt | 8.3 | last meaningful line 0.0 h ago (1282/1283 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2619287 | col_h10_r2__t1 | merged_gds_drc | 8.8 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 8.3 | drt_violations best 11873 last 11873 rows 3 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-1397082 | coll_core | 3_3_place_gp | 0.8 | overflow best 0.1671 last 0.1671 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (12091/12091 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-1444076 | kv3_pv_v4n | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | pregrt_ff_hold | 6.5 | repair_TNS best 34303.1 last 34303.1 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_pve-2002380 | kv3_pve | 3_3_place_gp | 0.5 | overflow best 0.4622 last 0.4622 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-2219523 | ot_s81sl_leaf__t12 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t13-3894753 | ot_s81sl_leaf__t13 | pregrt_ff_hold | 1.9 | repair_TNS best 815651 last 815651 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t17-2237731 | ot_s81sl_leaf__t17 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-1868698 | ot_s81sl_leaf__t2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t22-3304307 | ot_s81sl_leaf__t22 | pregrt_ff_hold | 2.3 | repair_TNS best 763069 last 763069 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t28-2248966 | ot_s81sl_leaf__t28 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2778 last 0.2778 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3224614 | ot_s81sl_leaf__t3 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (10160/10160 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t37-3718290 | ot_s81sl_leaf__t37 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t41-2402158 | ot_s81sl_leaf__t41 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-3949043 | ot_s81sl_leaf__t44 | tt_setup_repair | 1.9 | repair_Viol best 2845 last 2845 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t47-3911188 | ot_s81sl_leaf__t47 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (10089/10089 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2317378 | ot_s81sl_leaf__t54 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-1381068 | ot_s81sl_leaf__t65 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 6.7 | drt_violations best 54 last 54 rows 13 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | drdfull_drt_s81_v2_drt | drdfull_drt_s81_v2_drt | drt | 1.7 | last meaningful line 1.5 h ago (2508/2508 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2128630-11734 | 2128630 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 2.5 | last meaningful line 0.7 h ago (310/1317 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1105/1105 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2832805 | sle_hc0 | 5_2_route | 10.9 | drt_violations best 4784 last 4784 rows 3 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2837785 | sle_hc0 | 6_1_fill | 10.9 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5403/5403 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2751217 | slw_fe_v1 | tt_setup_repair_grt | 11.0 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_fw_v3-2843977 | slw_fw_v3 | 5_2_route | 10.9 | last meaningful line 0.2 h ago (309/310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | drdfull_v2_drt_m4m7_drt | drdfull_v2_drt_m4m7_drt | drt | 3.2 | last meaningful line 1.6 h ago (241/241 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | otc-1661484-25078 | 1661484 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v4e-2393748 | kv3_pv_v4e | pregrt_ff_hold | 6.2 | repair_TNS best 45899.6 last 45899.6 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8e-3165056 | kv3_pv_v8e | tt_setup_repair_grt | 10.5 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3467508 | ot_s81sl_leaf__t15 | tt_setup_repair | 0.1 | repair_Violations best 722 last 722 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t21-3470808 | ot_s81sl_leaf__t21 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1287332 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 1.5 | repair_TNS best 715908 last 715908 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t30-1271092 | ot_s81sl_leaf__t30 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (273/1283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t38-1286694 | ot_s81sl_leaf__t38 | pregrt_ff_hold | 1.5 | repair_TNS best 486677 last 486677 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t43-3427351 | ot_s81sl_leaf__t43 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.3381 last 0.3381 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-3428741 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.1 | overflow best 0.6724 last 0.6832 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t57-3451834 | ot_s81sl_leaf__t57 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-3879091 | ot_s81sl_leaf__t60 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (281/1286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t66-1104465 | ot_s81sl_leaf__t66 | tt_setup_repair | 1.6 | repair_TNS best 22529.3 last 22529.3 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-1089822 | ot_s81sl_leaf__t7 | pregrt_ff_hold | 1.6 | repair_TNS best 562851 last 562851 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t73-1106000 | ot_s81sl_leaf__t73 | pregrt_ff_hold | 1.6 | repair_TNS best 37427.7 last 37427.7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t9-3468845 | ot_s81sl_leaf__t9 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2022557 | serdes__t12 | 5_1_grt | 6.4 | last meaningful line 4.5 h ago (280/1318 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-2332171 | serdes__t1 | 5_1_grt | 6.2 | last meaningful line 3.7 h ago (280/1308 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2810353 | serdes__t1 | 5_1_grt | 6.0 | last meaningful line 3.5 h ago (282/1312 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t2-2020346 | serdes__t2 | 5_1_grt | 6.4 | last meaningful line 4.5 h ago (280/1320 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3302972 | serdes__t3 | 5_1_grt | 5.6 | last meaningful line 2.5 h ago (284/1320 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-1684369 | sle_hc0 | 5_2_route | 9.2 | last meaningful line 0.1 h ago (295/296 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2520160 | sle_st_a_v2 | 5_2_route | 8.7 | drt_violations best 407 last 2611 rows 18 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2050807 | sle_su_l1 | 5_2_route | 9.0 | drt_violations best 1556 last 8868 rows 18 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t43-1744266 | slice_station__t43 | abstract_exact | 9.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3872349 | slw_su_l1 | 5_2_route | 10.2 | drt_violations best 116548 last 116548 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-2049729 | cbx_q10 | 5_1_grt | 8.7 | repair_TNS best 457061 last 457061 rows 6 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | tt_setup_repair | 3.7 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 123184 last 123184 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-iqf__t1-3271514 | iqf__t1 | generate_abstract | 8.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7402/7402 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7797/7797 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6958/6958 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6889/6889 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (7728/7728 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (8210/8210 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-3754834 | kv3_hub_Eo | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-3772579 | kv3_hub_Wo | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | tt_setup_repair | 4.5 | repair_TNS best 93.22 last 93.22 rows 443 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | postcts_gate_FF | 7.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 10.9 | drt_violations best 3 last 3 rows 25 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1391503 | sle_st_a_v1 | 5_2_route | 9.0 | drt_violations best 72181 last 72181 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t25-326372 | slice_station__t25 | 5_2_route | 9.4 | drt_violations best 11941 last 11941 rows 3 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2180304 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 0.8 | overflow best 0.4223 last 0.4223 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9112 last 0.9283 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | reg_fanout | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | ap-ageom-kw-kv3-pv-v5-dump-2082259 | kv3-pv-v5-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-1454432 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.6 | overflow best 0.2582 last 0.2582 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6869/6869 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 2.3 | repair_Violations best 34932 last 34932 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_1_grt | 1.9 | last meaningful line 0.8 h ago (299/1308 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | pregrt_ff_hold | 2.2 | repair_Violations best 498 last 514 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (292/305 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_4_place_resized | 10.2 | last meaningful line 2.3 h ago (481/481 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v12-656028 | kv3_pv_v12 | 3_4_place_resized | 1.3 | last meaningful line 0.1 h ago (353/353 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-1975976 | kv3_pv_v2 | tt_setup_repair | 7.4 | repair_TNS best 6923.7 last 6923.7 rows 1397 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 5.1 | last meaningful line 1.3 h ago (278/1287 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3464342 | kv3_pv_v8e | tt_setup_repair_grt | 9.3 | repair_Violations best 113 last 139 rows 151 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | postcts_gate_TT | 8.2 | last meaningful line 0.0 h ago (4773/4773 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (16173/16173 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-361840 | sle_fw_v2 | 5_1_grt | 8.6 | repair_TNS best 173902 last 173902 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3275677 | sle_hc0 | postcts_gate_FF | 9.5 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-98755 | sle_hc2 | 5_2_route | 8.8 | last meaningful line 0.0 h ago (293/294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | 5_2_route | 9.4 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 8.5 | drt_violations best 132 last 186 rows 19 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t37-3303931 | slice_station__t37 | 6_report | 9.4 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_1_grt | 8.6 | last meaningful line 0.2 h ago (1992/2040 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (5063/5063 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-647246 | slw_st_a_v2 | 5_2_route | 8.4 | drt_violations best 111 last 111 rows 9 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-124233 | slw_st_b_v1 | 5_2_route | 10.8 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | postcts_gate_FF | 9.7 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 7.2 | drt_violations best 397 last 397 rows 9 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | otc-1100245-20156 | 1100245 | signoff | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-87140-17193 | 87140 | signoff | 1.8 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | so_2068769_ff_45275 | so_2068769_ff_45275 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_2068769_tt_45275 | so_2068769_tt_45275 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-2849461 | cbx_q10 | 5_2_route | 6.4 | last meaningful line 0.3 h ago (274/275 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | tt_setup_repair | 7.7 | repair_TNS best 13727.3 last 13727.3 rows 1698 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | postcts_gate_FF | 10.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2008799 | sle_hc2 | postcts_gate_FF | 10.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 9.4 | drt_violations best 74061 last 74061 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1519278 | sle_st_a_v1 | 5_2_route | 11.0 | drt_violations best 8776 last 8776 rows 3 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2057341 | sle_stm_v1 | 5_2_route | 10.9 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | postcts_gate_TT | 9.4 | last meaningful line 0.1 h ago (814/814 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_c-4004536 | sle_su_c | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (9365/9365 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t22-2264347 | slice_station__t22 | abstract_exact | 9.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | 5_2_route | 8.6 | last meaningful line 0.3 h ago (282/283 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3340269 | slw_fe_v1 | 4_1_cts | 6.1 | last meaningful line 0.1 h ago (9200/9200 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3893617 | slw_st_a_v1 | 5_2_route | 8.5 | last meaningful line 0.1 h ago (288/289 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3365325 | slw_st_a_v2 | 5_2_route | 8.8 | drt_violations best 57266 last 57266 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | otc-3737503-14405 | 3737503 | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | otc-3738285-18673 | 3738285 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | pregrt_ff_hold | 4.1 | repair_TNS best 132936 last 132936 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3446169 | cbn_q01 | hat_gate_before_TT | 7.7 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-685746 | kv3_hgi_v1 | 5_1_grt | 3.1 | last meaningful line 1.5 h ago (301/1310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (313/1318 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-279109 | kv3_hub_Wi | 2_1_floorplan | 1.0 | last meaningful line 0.3 h ago (1414/1414 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1806737 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1852894 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-1713844 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-1788965 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-993800 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.0989 last 0.0989 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v3-1026565 | kv3_pc_v3 | 3_3_place_gp | 1.6 | overflow best 0.2192 last 0.2192 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-4105874 | kv3_pv_v2n | pregrt_ff_hold | 8.3 | repair_TNS best 29956.9 last 29956.9 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v6n-1662989 | kv3_pv_v6n | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 7.1 | last meaningful line 1.3 h ago (285/1293 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-3406547 | kv3_pv_v7 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6849/6849 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-767412 | serdes__t2 | tt_setup_repair | 1.6 | repair_Viol best 36 last 36 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | hat_gate_before_TT | 8.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9816/9816 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clb036e152-2991832 | slw_st_a_v1 | 5_2_route | 8.5 | drt_violations best 14094 last 14094 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.6 | overflow best 0.7792 last 0.7792 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.6 | overflow best 0.8213 last 0.8399 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3129033 | svc_hi_dsdv_svc_rs__t1_rs | 3_3_place_gp | 0.6 | overflow best 0.3153 last 0.3153 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-2653184 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.6 | overflow best 0.7135 last 0.7135 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.6 | overflow best 0.212 last 0.212 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-2778084 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 0.6 | overflow best 0.7113 last 0.7152 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 0.6 | overflow best 0.6528 last 0.6528 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.5 | overflow best 0.6422 last 0.6422 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1754335 | kv3_pc_v1 | 3_3_place_gp | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2504408 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-1244302 | ot_s81sl_leaf__t16 | 5_1_grt | 4.8 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-1901755 | cbn_q00 | 5_1_grt | 9.3 | repair_TNS best 48598.2 last 48598.2 rows 9 | before-window best 53248.5, window best 48598.2 | PROGRESS: repair_TNS improved 8.7 % in window |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2623037 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 0 last 0 rows 14 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-kv3_pv_v3e-1118560 | kv3_pv_v3e | tt_setup_repair | 6.5 | repair_TNS best 0 last 0 rows 953 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t12-3391114 | serdes__t12 | 5_1_grt | 10.5 | repair_Remaining best 75239 last 75239 rows 304 | before-window best 378239, window best 75239 | PROGRESS: repair_Remaining improved 80.1 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbf_q11-684063 | cbf_q11 | 5_2_route | 11.5 | drt_violations best 1298 last 1435 rows 23 | before-window best 3687, window best 1298 | PROGRESS: drt_violations improved 64.8 % in window |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-4108710 | slw_su_l1 | 5_2_route | 10.9 | drt_violations best 38 last 46 rows 52 | before-window best 140273, window best 38 | PROGRESS: drt_violations improved 100.0 % in window |  |
