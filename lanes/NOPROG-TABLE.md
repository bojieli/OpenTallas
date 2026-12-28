# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 92, 'NO-DATA': 25, 'KEEP': 8, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 44.7 | last meaningful line 23.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 30.3 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 22.9 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 5.1 | last meaningful line 1.8 h ago (1598/1598 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | ot-rb-3882738-0-check | ot-rb-3882738-0-check | check | 0.0 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 2.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-135448-23556 | 135448 | short | 2.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ko3all | 1.7 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 1.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3030502-31046 | 3030502 | deck | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3188421-15285 | 3188421 | deck | 0.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3797300-3419 | 3797300 | deck | 0.1 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3849596-20381 | 3849596 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3888134-30045 | 3888134 | ko3all | 0.0 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (1500/1555 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 3.1 | drt_violations best 185159 last 185159 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2095449 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7335 last 0.7335 rows 7 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 152.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2549648-30036 | 2549648 | asbuilt.yosys | 0.3 | last meaningful line 0.0 h ago (137254/137254 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2594414-7338 | 2594414 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2599378-11518 | 2599378 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 2.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 2.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-692611-13818 | 692611 | short | 1.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (19/19 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | so_2519016_short_5306ee5ea9 | so_2519016_short_5306ee5ea9 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.5 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 1.0 | overflow best 0.6252 last 0.6252 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (1503/1503 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 151.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3783342-0-check | ot-rb-3783342-0-check | check | 0.2 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-3953220-0-check | ot-rb-3953220-0-check | check | 0.0 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 2.0 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | merged_19 | 1.6 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2482056-4848 | 2482056 | merged_1 | 1.4 | last meaningful line 0.0 h ago (2123/2123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2717071-14528 | 2717071 | short | 1.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-3247464-26426 | 3247464 | macros_only_1 | 0.6 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3585181-22479 | 3585181 | tiled | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3657415-27275 | 3657415 | ctl_22342baf8789 | 0.3 | last meaningful line 0.3 h ago (41/41 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3709356-3383 | 3709356 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3768210-29767 | 3768210 | short | 0.2 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3793173-30085 | 3793173 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-3869845-2081 | 3869845 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3949312-5432 | 3949312 | deep | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 2.9 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 1.6 | last meaningful line -0.0 h ago (26386/26386 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 1.6 | last meaningful line 0.3 h ago (6056/6056 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_2400963_ff_5623 | so_2400963_ff_5623 | sta | 1.4 | last meaningful line 0.3 h ago (5193/5193 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_2400963_tt_5623 | so_2400963_tt_5623 | sta | 1.4 | last meaningful line 0.3 h ago (5306/5306 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 1.9 | last meaningful line 1.8 h ago (38/38 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | ot-rb-3012040-0-check | ot-rb-3012040-0-check | check | 0.1 | last meaningful line 0.0 h ago (2513/2513 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3031462-0-check | ot-rb-3031462-0-check | check | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-221745-13258 | 221745 | short | 2.3 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2451300-13159 | 2451300 | short | 0.6 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2528045-27507 | 2528045 | short | 3.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-3114039-22031 | 3114039 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 2.4 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 1.8 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | so_3005007_ff_67158 | so_3005007_ff_67158 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3005007_tt_67158 | so_3005007_tt_67158 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3138368_ff_16038 | so_3138368_ff_16038 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3138368_tt_16038 | so_3138368_tt_16038 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3138387_ff_56035 | so_3138387_ff_56035 | sta | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3138387_tt_56035 | so_3138387_tt_56035 | sta | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2183952 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.1 | last meaningful line 0.8 h ago (179/179 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 8.1 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.5 | last meaningful line 1.5 h ago (1475/1475 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 5_2_route | 2.5 | last meaningful line -0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1633168-0-check | ot-rb-1633168-0-check | check | 0.8 | last meaningful line 0.2 h ago (375586/375586 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 1.8 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | ot-rb-2491701-1-check_digest | ot-rb-2491701-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2719527-0-check | ot-rb-2719527-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2456532-9862 | 2456532 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2520679-9436 | 2520679 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2526220-4195 | 2526220 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2556614-27198 | 2556614 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2675021-13214 | 2675021 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2679570-29604 | 2679570 | obs | 0.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2700328-14520 | 2700328 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2748998-15499 | 2748998 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2757874-3355 | 2757874 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2804970-15561 | 2804970 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 2.6 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 2.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 2.0 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-440874-14027 | 440874 | dk | 1.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 1.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 1.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_1642845_short_baf0542a19 | so_1642845_short_baf0542a19 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1740853_short_d043fb8c00 | so_1740853_short_d043fb8c00 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_1763529_tt_35685 | so_1763529_tt_35685 | sta | 0.6 | last meaningful line 0.0 h ago (2684/2684 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_1773747_pg_8722 | so_1773747_pg_8722 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 4.7 | last meaningful line 4.6 h ago (4/4 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_3_place_gp | 3.2 | overflow best 0.2052 last 0.2052 rows 35 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 8.1 | drt_violations best 173377 last 173377 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 7.7 | last meaningful line 0.2 h ago (2213/2213 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 1.8 | last meaningful line 0.5 h ago (407/408 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (1726/1728 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 54.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1175128-0-check | ot-rb-1175128-0-check | check | 0.7 | last meaningful line 0.1 h ago (9168/9168 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1588358-32062 | 1588358 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-1589030-1846 | 1589030 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-4063496-0-check | ot-rb-4063496-0-check | check | 0.4 | last meaningful line 0.1 h ago (8088/8088 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 1.6 | last meaningful line 0.1 h ago (1502/1502 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 3.8 | last meaningful line 1.0 h ago (489/1504 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 5.9 | last meaningful line 0.1 h ago (1845/1845 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 152.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1586554-0-check | ot-rb-1586554-0-check | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1469613-254 | 1469613 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1546273-798 | 1546273 | plan6 | 0.0 |  | NO-DATA: empty log |  |
| intel3 | otc-1564769-29331 | 1564769 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 2.3 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | short | 1.9 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 1.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_2365540_short_bd15ff616c | so_2365540_short_bd15ff616c | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3044666 | s2eco-dp_col_h9_r0_p3__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-3468358 | sfcol3h-route | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-3103719-ins | s2eco-dp_col_h9_r0_p5__t1 | drv | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-5 | s81col-c3-pv0713a75a-1029543 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-3 | s81col-c3-pv8995e794-1885270 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 8.6 | drt_violations best 277463 last 277463 rows 1 | before-window best 277463, window best 277463 | PROGRESS: drt_violations: active iteration at 105244 < best completed total 277463 (in-ite |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 6.6 | last meaningful line 4.5 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.8 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 4_1_cts | 3.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 4_1_cts | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 4_1_cts | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 4_1_cts | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 5_1_grt | 2.3 | grt_hold_TNS best 0 last 0 rows 2 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 5.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 10.6 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 40432 < best completed total 252235 (in-iter |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 20.9 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 6.3 | last meaningful line 0.7 h ago (1474/1475 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 27.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 8.8 | last meaningful line 1.0 h ago (55226/55226 lines) | PROGRESS: log still growing |  |
