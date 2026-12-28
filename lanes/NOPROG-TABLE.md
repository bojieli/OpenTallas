# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 02:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 106, 'NO-DATA': 27, 'KEEP': 10, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 44.4 | last meaningful line 23.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 30.1 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 22.7 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 4.9 | last meaningful line 1.5 h ago (1598/1598 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | ot-rb-3487541-1-check_digest | ot-rb-3487541-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 1.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 2.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ko2all | 1.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 1.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-3030502-31046 | 3030502 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3188421-15285 | 3188421 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3446296-1231 | 3446296 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3474485-15161 | 3474485 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3603584-30619 | 3603584 | ko2all | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hub_Eo-2347009 | kv3_hub_Eo | 3_5_place_dp | 2.8 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 2.9 | drt_violations best 185159 last 185159 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2095449 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9971 last 0.9971 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 151.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2382150-1-check_digest | ot-rb-2382150-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2460593-0-check | ot-rb-2460593-0-check | check | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2549648-30036 | 2549648 | asbuilt.yosys | 0.1 | last meaningful line -0.0 h ago (135798/135798 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2594414-7338 | 2594414 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2599378-11518 | 2599378 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 2.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 1.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-692611-13818 | 692611 | short | 1.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 3.4 | last meaningful line 3.3 h ago (19/19 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2519016_ff_61222 | so_2519016_ff_61222 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2519016_tt_61222 | so_2519016_tt_61222 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2552829_ff_83040 | so_2552829_ff_83040 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2552829_tt_83040 | so_2552829_tt_83040 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2557267_ff_2715 | so_2557267_ff_2715 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2557267_tt_2715 | so_2557267_tt_2715 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2568725_ff_5861 | so_2568725_ff_5861 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_2568725_tt_5861 | so_2568725_tt_5861 | range | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.2 h ago (121/121 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.6 | repair_Violations best 34 last 34 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 151.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1511654-2701 | 1511654 | lec | 2.0 | LEC last write 0.7 h ago | YOUNG: evidence 2.0 h < 6 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | run | 1.8 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | merged_11 | 1.3 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2482056-4848 | 2482056 | macros_only_8 | 1.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2717071-14528 | 2717071 | run | 0.9 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3161127-7205 | 3161127 | gds | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3204671-20223 | 3204671 | gds | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3247464-26426 | 3247464 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-3257781-25486 | 3257781 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-3359190-10171 | 3359190 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3418974-16840 | 3418974 | cd | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3452890-18743 | 3452890 | gds | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3513763-21785 | 3513763 | tiled | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3579117-19763 | 3579117 | deep | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3585181-22479 | 3585181 | deep | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3642098-30661 | 3642098 | short | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3657415-27275 | 3657415 | deep | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3689031-21362 | 3689031 | short | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | run | 2.7 | last meaningful line 0.2 h ago (22/22 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 1.3 | last meaningful line 0.3 h ago (5769/5769 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 1.3 | last meaningful line 0.2 h ago (6056/6056 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_2400963_ff_5623 | so_2400963_ff_5623 | sta | 1.2 | last meaningful line 0.2 h ago (5193/5193 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | so_2400963_tt_5623 | so_2400963_tt_5623 | sta | 1.2 | last meaningful line 0.2 h ago (5306/5306 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 1.6 | last meaningful line 1.5 h ago (38/38 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | ot-rb-553642-2-check_digest | ot-rb-553642-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1621687-19238 | 1621687 | deck | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | short | 2.0 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2451300-13159 | 2451300 | short | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 2.9 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2660974-29125 | 2660974 | check | 0.2 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2667134-30221 | 2667134 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 2.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 1.6 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-96308 | kv3_pv | postplace_setup | 1.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (287/287 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 4_1_cts | 2.9 | repair_Viol best 140 last 140 rows 84 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.8 | last meaningful line 0.5 h ago (179/179 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.9 | last meaningful line 0.2 h ago (122/122 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.2 | last meaningful line 1.3 h ago (1475/1475 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (258/576 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-1192765-0-digest | ot-rb-1192765-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1633168-0-check | ot-rb-1633168-0-check | check | 0.6 | last meaningful line 0.2 h ago (375582/375582 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 1.5 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ot-rb-2295830-1-check_digest | ot-rb-2295830-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1610238-18289 | 1610238 | flat | 0.6 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1711004-30374 | 1711004 | drc | 0.5 |  | NO-DATA: empty log |  |
| epyc8 | otc-2029753-24475 | 2029753 | deck | 0.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2089206-19859 | 2089206 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2261677-4376 | 2261677 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2262053-20430 | 2262053 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2264085-18032 | 2264085 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2284485-8645 | 2284485 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2365951-17633 | 2365951 | obs | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2380216-25991 | 2380216 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 2.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 1.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 1.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-440874-14027 | 440874 | dk | 1.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 1.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 1.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_1642845_ff_61494 | so_1642845_ff_61494 | sta | 0.5 | last meaningful line -0.0 h ago (55760/55760 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1642845_tt_61494 | so_1642845_tt_61494 | sta | 0.5 | last meaningful line -0.0 h ago (47749/47749 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1740853_short_d043fb8c00 | so_1740853_short_d043fb8c00 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1763529_ff_35685 | so_1763529_ff_35685 | sta | 0.5 | last meaningful line 0.0 h ago (2324/2324 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1763529_tt_35685 | so_1763529_tt_35685 | sta | 0.3 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1773747_ff_8722 | so_1773747_ff_8722 | sta | 0.5 | last meaningful line 0.0 h ago (1500/1500 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1773747_tt_8722 | so_1773747_tt_8722 | sta | 0.5 | last meaningful line 0.0 h ago (876/876 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 4.5 | last meaningful line 4.3 h ago (4/4 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 2.9 | overflow best 0.2783 last 0.2783 rows 32 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 7.9 | drt_violations best 173377 last 173377 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 7.4 | last meaningful line 0.2 h ago (2207/2207 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 1.6 | last meaningful line 0.2 h ago (407/408 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (1709/1725 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 53.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1175128-0-check | ot-rb-1175128-0-check | check | 0.5 | last meaningful line 0.0 h ago (9162/9162 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1588358-32062 | 1588358 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1589030-1846 | 1589030 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | charming_ardinghelli | charming_ardinghelli | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-4063496-0-check | ot-rb-4063496-0-check | check | 0.2 | last meaningful line 0.0 h ago (8084/8084 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 1.3 | last meaningful line 0.1 h ago (1459/1459 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | postplace_setup | 4.5 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.5 | last meaningful line 0.8 h ago (489/1502 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 6.0 | last meaningful line 1.3 h ago (1472/1473 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 5.7 | repair_Remaining best 246337 last 246337 rows 1507 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 151.9 |  | NO-DATA: no log found |  |
| intel3 | ot-canary-1366951 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1201847-0-check | ot-rb-1201847-0-check | check | 0.2 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1353601-30805 | 1353601 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 2.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | short | 1.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 0.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2221733_short_984fe6ab1e | so_2221733_short_984fe6ab1e | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2243709_short_09ad8fd838 | so_2243709_short_09ad8fd838 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2365540_ff_90954 | so_2365540_ff_90954 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2365540_tt_90954 | so_2365540_tt_90954 | sta | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3044666 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-3468358 | sfcol3h-route | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-3 | s81col-c3-pv8995e794-1885270 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 8.4 | drt_violations best 277463 last 277463 rows 1 | before-window best 277463, window best 277463 | PROGRESS: drt_violations: active iteration at 134444 < best completed total 277463 (in-ite |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 1.8 | grt_overflow best 0 last 63 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 6.4 | last meaningful line 4.3 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 4_1_cts | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 4_1_cts | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 5_1_grt | 2.2 | grt_hold_TNS best 0 last 0 rows 3 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 5.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 10.4 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 75138 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 20.7 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 27.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 8.6 | last meaningful line 0.8 h ago (55226/55226 lines) | PROGRESS: log still growing |  |
