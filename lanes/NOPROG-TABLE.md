# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 122, 'NO-DATA': 17, 'KEEP': 54, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 42.2 | last meaningful line 23.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 27.8 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 20.4 | drt_violations best 4030 last 4030 rows 15 | before-window best 4402, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.3 | overflow best 0.2404 last 0.501 rows 234 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 6.1 | drt_violations best 277463 last 277463 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (1574/1574 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | ot-rb-3360679-0-check | ot-rb-3360679-0-check | check | 0.9 | last meaningful line 0.0 h ago (194440/194440 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 3.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 3.0 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-382479-5704 | 382479 | deck | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3851575-24938 | 3851575 | deck | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | hold_after_tt_grt | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (1729/1733 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 149.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1093081-28078 | 1093081 | short | 1.4 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 4.1 | last meaningful line 2.0 h ago (646/646 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 3.2 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 3.1 | last meaningful line 1.0 h ago (646/646 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 6.1 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | otc-3337124-29096 | 3337124 | run | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3420257-23633 | 3420257 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3435993-24279 | 3435993 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-948539-9137 | 948539 | short | 1.5 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | so_2581149_short_5fa4a3d71f | so_2581149_short_5fa4a3d71f | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2697164_short_d9827f3f7a | so_2697164_short_d9827f3f7a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6875 last 0.6887 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 149.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1020019-0-check | ot-rb-1020019-0-check | check | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-1196926-0-check | ot-rb-1196926-0-check | check | 0.0 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1000284-23295 | 1000284 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1036792-26182 | 1036792 | tiled | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1044504-3487 | 1044504 | gds | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1102387-31346 | 1102387 | deep | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1208465-26532 | 1208465 | lb_997_997 | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1211221-23287 | 1211221 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | run | 2.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | run | 1.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-34569-16141 | 34569 | run | 1.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-376353-31811 | 376353 | macros_only_18 | 0.8 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-764410-22866 | 764410 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-775631-1776 | 775631 | run | 0.4 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-837747-21897 | 837747 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (426/1435 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (428/1435 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 6.6 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-151671-1-check | ot-rb-151671-1-check | check | 1.3 | last meaningful line 0.1 h ago (326/326 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | ot-rb-3270353-0-check | ot-rb-3270353-0-check | check | 0.2 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3442890-0-check | ot-rb-3442890-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3658884-0-check | ot-rb-3658884-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3697060-0-check | ot-rb-3697060-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3700661-0-check | ot-rb-3700661-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1504468-22493 | 1504468 | dt_v6.run | 1.2 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1604128-15858 | 1604128 | run | 1.1 | last meaningful line 0.1 h ago (20/20 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2176386-3938 | 2176386 | run | 0.8 | last meaningful line 0.1 h ago (20/20 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2497324-1334 | 2497324 | tiles3 | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | run | 0.6 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | run | 2.9 | last meaningful line 0.1 h ago (20/20 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3063172-6926 | 3063172 | deck | 0.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3145852-607 | 3145852 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3331590-15448 | 3331590 | gds | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3483182-22638 | 3483182 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3541175-32341 | 3541175 | base | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3748769-19972 | 3748769 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2965775_ff_64573 | so_2965775_ff_64573 | sta | 0.1 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2965775_tt_64573 | so_2965775_tt_64573 | sta | 0.4 | last meaningful line 0.1 h ago (1889/1889 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 5.1 | last meaningful line 0.1 h ago (141487/141487 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 5.1 | last meaningful line -0.0 h ago (120127/120127 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | so_3559271_ff_10021 | so_3559271_ff_10021 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3583013_short_4fe7675d95 | so_3583013_short_4fe7675d95 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-739277 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (432/1443 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-3259048 | kit | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2680475 | kv3_pv | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 6.3 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.727 last 0.727 rows 9 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 5.6 | overflow best 0.1284 last 0.1284 rows 40 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (1452/1452 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | kvcore-qkd_hr_core_prompt__254.88x254.88_-3240669 | kvcore-qkd_hr_core_prompt__254.88x254.88_ | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3168934-0-check | ot-rb-3168934-0-check | check | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1308974-21242 | 1308974 | short | 1.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2042669-27699 | 2042669 | gds | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2105204-9458 | 2105204 | deck | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2433552-31114 | 2433552 | c2 | 0.5 | last meaningful line 0.3 h ago (187/187 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2764082-15586 | 2764082 | dk | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-2895389-20093 | 2895389 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3010515-9332 | 3010515 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3049412-31898 | 3049412 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3090617-2316 | 3090617 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3101498-23274 | 3101498 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3167241-27010 | 3167241 | core | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3173066-29268 | 3173066 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3204443-12433 | 3204443 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3263963-7846 | 3263963 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 2.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 2.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2468786_ff_44276 | so_2468786_ff_44276 | sta | 0.4 | last meaningful line -0.0 h ago (52647/52647 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2468786_tt_44276 | so_2468786_tt_44276 | sta | 0.4 | last meaningful line -0.0 h ago (19326/19326 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2549727_short_7033f322dc | so_2549727_short_7033f322dc | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 2.2 | last meaningful line 2.1 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wo-2219824 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 5.2 | last meaningful line -0.0 h ago (105105/105105 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (1605/1605 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 51.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2826268-0-check | ot-rb-2826268-0-check | check | 0.3 | last meaningful line 0.0 h ago (9154/9154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3013695-23667 | 3013695 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3015675-28860 | 3015675 | deck | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3170535-31622 | 3170535 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2335674_pg_31455 | so_2335674_pg_31455 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2465390_short_f282857fff | so_2465390_short_f282857fff | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2493991_ff_15021 | so_2493991_ff_15021 | sta | 0.4 | last meaningful line 0.0 h ago (5188/5188 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2493991_tt_15021 | so_2493991_tt_15021 | sta | 0.5 | last meaningful line 0.0 h ago (6233/6233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_2803832_ff_95649 | so_2803832_ff_95649 | sta | 0.1 | last meaningful line 0.0 h ago (2463/2463 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2916915_short_820f1f9b99 | so_2916915_short_820f1f9b99 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2975077_ff_28959 | so_2975077_ff_28959 | sta | 0.1 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2975077_tt_28959 | so_2975077_tt_28959 | sta | 0.2 | last meaningful line -0.0 h ago (3998/3998 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-1170106-0-check | ot-rb-1170106-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-128542-0-check | ot-rb-128542-0-check | check | 0.6 | last meaningful line 0.1 h ago (88995/88995 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | ot-rb-38627-0-check | ot-rb-38627-0-check | check | 0.6 | last meaningful line 0.1 h ago (3090/3090 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_1169062_short_3849d566e4 | so_1169062_short_3849d566e4 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.3 | last meaningful line 0.5 h ago (174/174 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (2235/2235 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (2280/2280 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 3.8 | last meaningful line 1.0 h ago (1466/1467 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.4 | overflow best 0.5056 last 0.5056 rows 20 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 149.7 |  | NO-DATA: no log found |  |
| intel3 | otc-2610590-8736 | 2610590 | run | 0.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-3104749-6687 | 3104749 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3321489-28981 | 3321489 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-861986-2313 | 861986 | run | 2.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_2612427_short_12948f19de | so_2612427_short_12948f19de | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2786253_short_7ed57fefc0 | so_2786253_short_7ed57fefc0 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2853215_short_bcdb0eb0be | so_2853215_short_bcdb0eb0be | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2882109_pg_90554 | so_2882109_pg_90554 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2920525_short_4df8d492e5 | so_2920525_short_4df8d492e5 | scan | 0.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | so_3019889_short_10c2f437e2 | so_3019889_short_10c2f437e2 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3061465_pg_32948 | so_3061465_pg_32948 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3323967_ff_11834 | so_3323967_ff_11834 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3323967_tt_11834 | so_3323967_tt_11834 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3359931_ff_19345 | so_3359931_ff_19345 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3359931_tt_19345 | so_3359931_tt_19345 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3094985_short_9210e59d7f | so_3094985_short_9210e59d7f | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3116580_pg_92936 | so_3116580_pg_92936 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2136240_short_f4e6ccb6c8 | so_2136240_short_f4e6ccb6c8 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2526649_short_23b88411f1 | so_2526649_short_23b88411f1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2538914_short_4750ab266d | so_2538914_short_4750ab266d | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2544579_short_7ec8c65008 | so_2544579_short_7ec8c65008 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2728225_short_a4597a935f | so_2728225_short_a4597a935f | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2748648_ff_26901 | so_2748648_ff_26901 | sta | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2748648_tt_26901 | so_2748648_tt_26901 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2897264_ff_70298 | so_2897264_ff_70298 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2897264_tt_70298 | so_2897264_tt_70298 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2940157_ff_20171 | so_2940157_ff_20171 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2940157_tt_20171 | so_2940157_tt_20171 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2962206_ff_22368 | so_2962206_ff_22368 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2962206_tt_22368 | so_2962206_tt_22368 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3075053_ff_26675 | so_3075053_ff_26675 | sta | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | so_3075053_tt_26675 | so_3075053_tt_26675 | sta | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | so_3094056_ff_29340 | so_3094056_ff_29340 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3094056_tt_29340 | so_3094056_tt_29340 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3126932_ff_48645 | so_3126932_ff_48645 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3126932_tt_48645 | so_3126932_tt_48645 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3246433_ff_96545 | so_3246433_ff_96545 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3246433_tt_96545 | so_3246433_tt_96545 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2633382_pg_89377 | so_2633382_pg_89377 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2676295_short_14700c2193 | so_2676295_short_14700c2193 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2685071_short_c48098f62d | so_2685071_short_c48098f62d | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2695006_short_254ea9d8e0 | so_2695006_short_254ea9d8e0 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2701833_pg_78647 | so_2701833_pg_78647 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2783666_ff_54900 | so_2783666_ff_54900 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2794780_pg_64561 | so_2794780_pg_64561 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2827430_pg_5469 | so_2827430_pg_5469 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3065639_ff_51384 | so_3065639_ff_51384 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3065639_tt_51384 | so_3065639_tt_51384 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3161341_ff_15638 | so_3161341_ff_15638 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_3161341_tt_15638 | so_3161341_tt_15638 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_667028_pg_40958 | so_667028_pg_40958 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_734979_tt_34851 | so_734979_tt_34851 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 22.3 | drt_violations best 750 last 1829 rows 22 | before-window best 750, window best 1829 | PROGRESS: drt_violations: falling inside the active iteration (1829 -> 1657) |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 28.6 | last meaningful line 8.8 h ago (58026/58026 lines) | PROGRESS: computing (2.48 cores), quiet 8.76 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 2.8 | grt_overflow best 0 last 30 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 6.4 | last meaningful line 0.1 h ago (58/58 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 6.4 | last meaningful line 0.1 h ago (58/58 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 6.4 | last meaningful line 0.4 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 6.7 | last meaningful line 6.6 h ago (2/2 lines) | PROGRESS: computing (0.88 cores), quiet 6.6 h < 12 h: silence is not a stall while the CPU |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 6.7 | last meaningful line 6.6 h ago (2/2 lines) | PROGRESS: computing (0.98 cores), quiet 6.6 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 19.1 | last meaningful line 0.1 h ago (98/98 lines) | PROGRESS: log still growing |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 6.7 | last meaningful line 0.1 h ago (98/98 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 8.1 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 140514 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 18.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 25.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 17.1 | last meaningful line 10.5 h ago (66695/66695 lines) | PROGRESS: computing (2.4 cores), quiet 10.51 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (52084/52084 lines) | PROGRESS: log still growing |  |
