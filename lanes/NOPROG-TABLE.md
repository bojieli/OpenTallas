# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 01:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 104, 'NO-DATA': 26, 'KEEP': 22, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 43.7 | last meaningful line 23.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 8.2 | last meaningful line 8.1 h ago (2/2 lines) | NO-PROGRESS: no new non-iteration log line for 8.1 h | REPORT-ONLY: lane-own kit (REVIEW-IQLK decides; ne |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 29.3 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 21.9 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 18.6 | last meaningful line 12.0 h ago (66695/66695 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (REVIEW-SVC-LO decides;  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.6 | grt rounds 11 overflow 5:41766 -> 6:27361 -> 7:16008 -> 8:13992 -> 9:9774 -> 10:6350 | GRT-LABEL: DESIGN-FAIL: overflow 6350 at round 10 > 1000 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 4.1 | last meaningful line 0.8 h ago (1598/1598 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | ot-rb-2536708-0-check | ot-rb-2536708-0-check | check | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2656597-0-check | ot-rb-2656597-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 1.1 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 1.7 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | job2 | 0.7 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 0.6 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2457296-18946 | 2457296 | deck | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2517817-18910 | 2517817 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2592234-20463 | 2592234 | cd | 0.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2625961-6409 | 2625961 | job2 | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2676480-6844 | 2676480 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (447/1454 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_3_place_gp | 2.1 | overflow best 0.0851 last 0.0958 rows 119 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (431/432 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 151.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 5.6 | last meaningful line 3.5 h ago (646/646 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | otc-1535372-30999 | 1535372 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 1.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 1.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-692611-13818 | 692611 | short | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 2.6 | last meaningful line 2.5 h ago (19/19 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | so_201869_short_14ab45cae1 | so_201869_short_14ab45cae1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_276818_short_e8f56012eb | so_276818_short_e8f56012eb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_349460_short_13f74247aa | so_349460_short_13f74247aa | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_536308_ff_20956 | so_536308_ff_20956 | sta | 0.5 | last meaningful line -0.0 h ago (32055/32055 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_536308_tt_20956 | so_536308_tt_20956 | sta | 0.7 | last meaningful line 0.1 h ago (107937/107937 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_64104_short_54b95015e7 | so_64104_short_54b95015e7 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_693302_short_c834d856f1 | so_693302_short_c834d856f1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.8 h ago (112/112 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-1929080 | ot_s81sl_kv_leaf__t2 | 2_1_floorplan | 0.8 | repair_Viol best 5114 last 5114 rows 147 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kqc-qfd_tile_nk_a0c_a0nksf-988967-lec | qfd_tile_nk_a0c_a0nksf | lec | 1.5 | LEC last write 0.1 h ago | YOUNG: evidence 1.5 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 150.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1225509-25353 | 1225509 | short | 1.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 1.2 | LEC last write 0.1 h ago | YOUNG: evidence 1.2 h < 6 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 1.0 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | landing | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2458713-15699 | 2458713 | deck | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2482056-4848 | 2482056 | parent_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-2491220-1511 | 2491220 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2674573-5347 | 2674573 | gds | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2691722-3840 | 2691722 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2703910-32274 | 2703910 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2717071-14528 | 2717071 | short | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2767821-17970 | 2767821 | deep | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2834956-29304 | 2834956 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 3.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 1.9 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc14 | so_1683651_short_2a88e45d32 | so_1683651_short_2a88e45d32 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 0.6 | last meaningful line 0.3 h ago (2628/2628 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 0.6 | last meaningful line 0.3 h ago (2667/2667 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_2400963_ff_5623 | so_2400963_ff_5623 | sta | 0.4 | last meaningful line 0.3 h ago (2562/2562 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_2400963_tt_5623 | so_2400963_tt_5623 | sta | 0.4 | last meaningful line 0.3 h ago (2560/2560 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 5_1_grt | 4.0 | last meaningful line 1.7 h ago (428/1447 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 0.9 | last meaningful line 0.8 h ago (38/38 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | ot-rb-1683101-1-check_digest | ot-rb-1683101-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-553642-1-check | ot-rb-553642-1-check | check | 0.6 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1588730-9345 | 1588730 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1588779-14483 | 1588779 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1621687-19238 | 1621687 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | otc-1727321-30558 | 1727321 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-1868265-11191 | 1868265 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1948235-24231 | 1948235 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | run | 1.3 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | run | 2.1 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | run | 1.4 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | run | 0.8 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-96308 | kv3_pv | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-1190574 | kv3_pv_v1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7846 last 0.7846 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 7.1 | last meaningful line 0.2 h ago (1910/1910 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.5 | last meaningful line 0.5 h ago (1475/1475 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | lec | 1.3 | LEC last write 0.0 h ago | YOUNG: evidence 1.3 h < 6 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (251/584 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-1212999-0-check | ot-rb-1212999-0-check | check | 0.1 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1278293-0-check | ot-rb-1278293-0-check | check | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1290756-0-check | ot-rb-1290756-0-check | check | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 0.8 | last meaningful line 0.2 h ago (324/324 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-457112-3-check_gaps | ot-rb-457112-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1172706-3989 | 1172706 | obs | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1306048-11174 | 1306048 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1312022-24948 | 1312022 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1322312-16164 | 1322312 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1374589-28678 | 1374589 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1379565-20222 | 1379565 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 1.6 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3567950-1238 | 3567950 | deck | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 1.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 1.0 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-440874-14027 | 440874 | dk | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 0.5 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_210774_short_4d1c9d6fb9 | so_210774_short_4d1c9d6fb9 | scan | 0.3 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_294632_short_ae64fd1f67 | so_294632_short_ae64fd1f67 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_297243_ff_46258 | so_297243_ff_46258 | sta | 0.6 | last meaningful line 0.1 h ago (79978/79978 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 3.7 | last meaningful line 3.6 h ago (4/4 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.2 | overflow best 0.2154 last 0.2154 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 7.1 | last meaningful line 0.3 h ago (427/428 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 6.7 | last meaningful line 0.3 h ago (1133/1133 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | postcts_gate_FF | 0.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 3.6 | last meaningful line 2.0 h ago (1605/1605 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 53.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-576728-6363 | 576728 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-636307-27958 | 636307 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-671381-24635 | 671381 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-857632-13155 | 857632 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3066174-19413 | 3066174 | fix | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 0.6 | last meaningful line 0.0 h ago (1445/1445 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2819713_short_d0b86436e6 | so_2819713_short_d0b86436e6 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3352618_ff_51177 | so_3352618_ff_51177 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3352618_tt_51177 | so_3352618_tt_51177 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_4_place_resized | 3.8 | repair_Remaining best 40847 last 40847 rows 641 | YOUNG: stage 0.4 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (472/488 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 5.3 | last meaningful line 1.2 h ago (1470/1471 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 4.9 | repair_Remaining best 895337 last 895337 rows 858 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 151.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3732578-3-check | ot-rb-3732578-3-check | check | 0.2 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 1.3 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-365800-7769 | 365800 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | short | 0.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-617010-13125 | 617010 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-621101-17822 | 621101 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-650031-17570 | 650031 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1271844_pg_90493 | so_1271844_pg_90493 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1322094_ff_55034 | so_1322094_ff_55034 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1322094_tt_55034 | so_1322094_tt_55034 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1326038_ff_48777 | so_1326038_ff_48777 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1326038_tt_48777 | so_1326038_tt_48777 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1449664_short_8a33d5dfda | so_1449664_short_8a33d5dfda | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-506070 | s2eco-dp_col_h9_r0_p3__t1 | route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-957430 | sfcol3h-route | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1964806-23735 | 1964806 | rail_before | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1183461_ff_40645 | so_1183461_ff_40645 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1183461_tt_40645 | so_1183461_tt_40645 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_796580_short_05ce123ec2 | so_796580_short_05ce123ec2 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_808773_short_6c7c9ef94e | so_808773_short_6c7c9ef94e | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_839890_short_c7d0ac34f7 | so_839890_short_c7d0ac34f7 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_882319_short_d272492bb9 | so_882319_short_d272492bb9 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-815052-23432 | 815052 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-816074-27369 | 816074 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_305381_short_6a8a2440b6 | so_305381_short_6a8a2440b6 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_310019_short_ff32ff4c92 | so_310019_short_ff32ff4c92 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 7.6 | drt_violations best 277463 last 277463 rows 1 | before-window best 277463, window best 277463 | PROGRESS: drt_violations: active iteration at 173052 < best completed total 277463 (in-ite |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 30.1 | last meaningful line 10.3 h ago (58026/58026 lines) | PROGRESS: computing (2.53 cores), quiet 10.26 h < 12 h: silence is not a stall while the C |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 3_5_place_dp | 2.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 3_5_place_dp | 2.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 3_5_place_dp | 2.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 3_5_place_dp | 2.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 8.2 | last meaningful line 8.1 h ago (2/2 lines) | PROGRESS: computing (0.99 cores), quiet 8.1 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 4.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 9.6 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 85975 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 19.9 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 26.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 7.8 | last meaningful line 0.1 h ago (55226/55226 lines) | PROGRESS: log still growing |  |
