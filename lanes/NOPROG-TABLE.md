# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 97, 'NO-DATA': 22, 'KEEP': 10, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 43.9 | last meaningful line 23.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 29.8 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 22.4 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 4.6 | last meaningful line 1.3 h ago (1598/1598 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | ot-rb-3252641-0-check | ot-rb-3252641-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-3273361-0-check | ot-rb-3273361-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 1.6 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 2.2 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | m4all | 1.2 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 1.1 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-3030502-31046 | 3030502 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-3106745-3736 | 3106745 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3128556-6547 | 3128556 | m4all | 0.1 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3188421-15285 | 3188421 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3233098-20330 | 3233098 | m4all | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3234041-25891 | 3234041 | m4all | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3272878-16381 | 3272878 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 1.3 | last meaningful line 0.5 h ago (447/1462 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_4_place_resized | 2.3 | last meaningful line 0.1 h ago (490/490 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (435/436 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 151.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 5.9 | last meaningful line 3.8 h ago (646/646 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | otc-1803599-15199 | 1803599 | drc | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 1.6 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 1.4 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-692611-13818 | 692611 | short | 0.8 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (19/19 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | so_4080522_short_a40f8b91b3 | so_4080522_short_a40f8b91b3 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.0 | last meaningful line 0.1 h ago (119/119 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 151.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3282821-1-check_digest | ot-rb-3282821-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1225509-25353 | 1225509 | short | 2.0 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 1.7 | LEC last write 0.5 h ago | YOUNG: evidence 1.7 h < 6 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 1.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | macros_only_35 | 1.1 | last meaningful line -0.0 h ago (1810/1810 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2482056-4848 | 2482056 | macros_only_18 | 0.9 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2717071-14528 | 2717071 | short | 0.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3161127-7205 | 3161127 | gds | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3204671-20223 | 3204671 | gds | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3247464-26426 | 3247464 | landing | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3257781-25486 | 3257781 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3359190-10171 | 3359190 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3385932-27930 | 3385932 | f2.run | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 2.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 1.1 | last meaningful line 0.1 h ago (5769/5769 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 1.1 | last meaningful line 0.2 h ago (6047/6047 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_2400963_ff_5623 | so_2400963_ff_5623 | sta | 0.9 | last meaningful line 0.3 h ago (5184/5184 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | so_2400963_tt_5623 | so_2400963_tt_5623 | sta | 0.9 | last meaningful line 0.3 h ago (5297/5297 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 1.4 | last meaningful line 1.3 h ago (38/38 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | ot-rb-2309703-1-check_digest | ot-rb-2309703-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-553642-1-check | ot-rb-553642-1-check | check | 1.1 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1621687-19238 | 1621687 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | short | 1.8 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2451300-13159 | 2451300 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2510687-22330 | 2510687 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 2.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 1.9 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 1.3 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-96308 | kv3_pv | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 4_1_cts | 2.7 | repair_Violations best 169 last 169 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.6 | last meaningful line 0.3 h ago (179/179 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.6 | last meaningful line 0.2 h ago (108/108 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.0 | last meaningful line 1.0 h ago (1475/1475 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1192765-0-digest | ot-rb-1192765-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1633168-0-check | ot-rb-1633168-0-check | check | 0.3 | last meaningful line 0.0 h ago (375580/375580 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-1811523-2-check_gaps | ot-rb-1811523-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1922650-0-check | ot-rb-1922650-0-check | check | 0.1 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1933994-1-check_digest | ot-rb-1933994-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 1.3 | last meaningful line 0.2 h ago (328/328 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-1989374-0-check | ot-rb-1989374-0-check | check | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1610238-18289 | 1610238 | flat | 0.3 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1711004-30374 | 1711004 | drc | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | otc-1969445-14968 | 1969445 | obs | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1987969-15058 | 1987969 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2017478-3526 | 2017478 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2019265-2211 | 2019265 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2029753-24475 | 2029753 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 2.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 1.6 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 1.5 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-440874-14027 | 440874 | dk | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 1.1 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 1.0 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_1642845_ff_61494 | so_1642845_ff_61494 | sta | 0.3 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1642845_tt_61494 | so_1642845_tt_61494 | sta | 0.3 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1701147_short_ea7a4d551d | so_1701147_short_ea7a4d551d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1740853_short_d043fb8c00 | so_1740853_short_d043fb8c00 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1763529_ff_35685 | so_1763529_ff_35685 | sta | 0.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1763529_tt_35685 | so_1763529_tt_35685 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1773747_ff_8722 | so_1773747_ff_8722 | sta | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_1773747_tt_8722 | so_1773747_tt_8722 | sta | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_297243_short_d67a8288e2 | so_297243_short_d67a8288e2 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 4.2 | last meaningful line 4.1 h ago (4/4 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 2.7 | overflow best 0.6269 last 0.6269 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 7.6 | last meaningful line 0.3 h ago (433/434 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 7.2 | last meaningful line 0.1 h ago (2207/2207 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 1.3 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 53.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1175128-0-check | ot-rb-1175128-0-check | check | 0.2 | last meaningful line 0.0 h ago (9154/9154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-671381-24635 | 671381 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-3945093-31561 | 3945093 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 1.1 | last meaningful line 0.0 h ago (1455/1455 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.3 | last meaningful line 0.5 h ago (489/1498 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 5.8 | last meaningful line 1.0 h ago (1472/1473 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 5.4 | repair_Remaining best 352337 last 352337 rows 1401 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 151.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1097662-1803 | 1097662 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-3590243-1948 | 3590243 | run | 1.8 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-365800-7769 | 365800 | deck | 0.8 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | run | 1.4 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | run | 0.6 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1322094_short_c834d856f1 | so_1322094_short_c834d856f1 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1832113_ff_68118 | so_1832113_ff_68118 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1832113_tt_68118 | so_1832113_tt_68118 | sta | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1885897_ff_67001 | so_1885897_ff_67001 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1885897_tt_67001 | so_1885897_tt_67001 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3044666 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-3 | s81col-c3-pv8995e794-1885270 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 8.1 | drt_violations best 277463 last 277463 rows 1 | before-window best 277463, window best 277463 | PROGRESS: drt_violations: active iteration at 158513 < best completed total 277463 (in-ite |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 5_1_grt | 2.0 | grt_hold_TNS best 0 last 0 rows 3 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 5.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 4.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 10.1 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 75138 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 20.4 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.3 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 27.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 8.3 | last meaningful line 0.5 h ago (55226/55226 lines) | PROGRESS: log still growing |  |
