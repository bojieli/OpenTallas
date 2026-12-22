# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'YOUNG': 111, 'NO-DATA': 30, 'KEEP': 14, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 13.0 | last meaningful line 12.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 13.0 | last meaningful line 12.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 8.0 | last meaningful line 7.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 13.9 | last meaningful line 13.8 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 69.6 | last meaningful line 29.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.6 | drt_violations best 986 last 986 rows 9 | before-window best 226404, window best 986 | R5 iteration 5 report: 1840 of 20 | DRT-BOX-STALL: iteration 5 report: 1840 of 2035 markers inside one 100 um box at x1200 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (373/374 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.3 | repair_Viol best 4036 last 4036 rows 293 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2287239 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9324 last 0.9324 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 55.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3348791-15963 | 3348791 | base.drc | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3588032-11942 | 3588032 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3610297-15192 | 3610297 | check | 0.2 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 28.5 | last meaningful line 0.2 h ago (646/646 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-3653228-6079 | 3653228 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3683824-8659 | 3683824 | route | 0.1 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3702438-30041 | 3702438 | base.drc | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3789231-27528 | 3789231 | check | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3807578-9877 | 3807578 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3810514-11586 | 3810514 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3811490-10047 | 3811490 | check | 0.0 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 4.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2499170 | kv3_hgi_v1 | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (352/1365 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v7-682008 | kv3_hgi_v7 | abstract_exact | 4.9 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-3372119 | kv3_pv_v1n | 3_3_place_gp | 3.0 | overflow best 0.3022 last 0.5178 rows 172 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.3 | repair_Viol best 4029 last 4029 rows 944 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3653608 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.8 | last meaningful line 0.8 h ago (85/85 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2265175 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 0.8 | overflow best 0.6617 last 0.6617 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.3 | repair_Viol best 4031 last 4031 rows 647 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 8.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3219695-21715 | 3219695 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3335964-23079 | 3335964 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3378947-5842 | 3378947 | base.drc | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 46.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1242312 | s2eco-dp_ot_s81sl_leaf__t8 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2846024_pg_47938 | so_2846024_pg_47938 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3174261_ff_89739 | so_3174261_ff_89739 | s2close_sk | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3174261_tt_89739 | so_3174261_tt_89739 | s2close_sk | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3369092_ff_26089 | so_3369092_ff_26089 | sta | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3369092_tt_26089 | so_3369092_tt_26089 | sta | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3371695_ff_16652 | so_3371695_ff_16652 | sta | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3371695_tt_16652 | so_3371695_tt_16652 | sta | 0.0 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 8.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (385/387 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 3.3 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.0 h ago (886/886 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.0 | overflow best 0.2938 last 0.34 rows 976 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.4 | last meaningful line 2.3 h ago (81/81 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1407/1407 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.4 | repair_Viol best 4035 last 4035 rows 722 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.3 | last meaningful line 1.8 h ago (85/85 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.4 | repair_Viol best 4777 last 4777 rows 317 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.3 | last meaningful line 1.5 h ago (85/85 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 69.8 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 8.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-145682-8676 | 145682 | check | 0.4 | last meaningful line 0.3 h ago (164/164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-216394-21734 | 216394 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-254359-32024 | 254359 | route | 0.3 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-34149-15999 | 34149 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-382263-8226 | 382263 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-4000848-24926 | 4000848 | route | 0.8 | last meaningful line 0.0 h ago (490/490 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-402506-4756 | 402506 | route | 0.1 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-406047-2612 | 406047 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-408532-23927 | 408532 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-4191148-22413 | 4191148 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 0.6 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-427131-17870 | 427131 | check | 0.1 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-453992-13699 | 453992 | check | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-469085-27612 | 469085 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-469727-3943 | 469727 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-470134-11316 | 470134 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3770383 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 3.7 | last meaningful line 3.0 h ago (2509/3528 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | ot-rb-2379702-0-check | ot-rb-2379702-0-check | check | 0.1 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2442823-0-check | ot-rb-2442823-0-check | check | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3738362-0-check | ot-rb-3738362-0-check | check | 1.0 | last meaningful line 0.2 h ago (11306/11306 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | ot-rb-3754910-0-check | ot-rb-3754910-0-check | check | 1.0 | last meaningful line 0.2 h ago (11306/11306 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1062488-20595 | 1062488 | check | 0.6 | last meaningful line 0.5 h ago (126/126 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1179230-14778 | 1179230 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1203123-27366 | 1203123 | check | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1227400-19937 | 1227400 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1811040-4091 | 1811040 | check | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1898861-27560 | 1898861 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1966957-17395 | 1966957 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1996115-1013 | 1996115 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2112247-17909 | 2112247 | check | 0.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2393921-8880 | 2393921 | route | 0.1 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2453202-3696 | 2453202 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2578343-15699 | 2578343 | g | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2583906-3968 | 2583906 | check | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2656483-7301 | 2656483 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2657339-26335 | 2657339 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | otc-856837-20018 | 856837 | check | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3215462-0-check | ot-rb-3215462-0-check | check | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2417297-26867 | 2417297 | route | 0.7 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2705479-11997 | 2705479 | check | 0.6 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2722831-32684 | 2722831 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2843255-19052 | 2843255 | check | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2884998-10814 | 2884998 | check | 0.4 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2948285-9985 | 2948285 | check | 0.4 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2974119-26087 | 2974119 | check | 0.4 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3245521-15978 | 3245521 | base.drc | 0.2 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3308668-23396 | 3308668 | check | 0.2 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3312265-29466 | 3312265 | check | 0.1 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3632836-2746 | 3632836 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3709476-10157 | 3709476 | abs | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3784065-8024 | 3784065 | check | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3791052-24236 | 3791052 | check | 0.0 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3922267-11479 | 3922267 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3923416-28180 | 3923416 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3980964-9746 | 3980964 | route | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ap-ageom-kw-dsdv-slice-c1x-C--t3-dump-2994832 | dsdv-slice-c1x-C--t3-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 3.8 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.5 | overflow best 0.3056 last 0.3994 rows 407 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.7559 last 0.7559 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.7264 last 0.7264 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.6 | overflow best 0.2965 last 0.5028 rows 409 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | otc-2573749-32665 | 2573749 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2624094-7185 | 2624094 | check | 0.4 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2630182-25780 | 2630182 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2715356-16505 | 2715356 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2723912-3102 | 2723912 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2876605-15639 | 2876605 | build_s81_srx7_m0_hc_xs_bc_a4951_bub25 | 0.1 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2876608-27334 | 2876608 | build_s81_srx7_m0_hc_xs_bc_a4951_bub25 | 0.1 | last meaningful line 0.0 h ago (747/747 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2899414-26487 | 2899414 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2945984-14067 | 2945984 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2959701-8424 | 2959701 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2980438-27784 | 2980438 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2981430-20050 | 2981430 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2982039-28916 | 2982039 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2982348-32085 | 2982348 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2994298-3383 | 2994298 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344-ins | s2eco-dp_kv3_pc | s2close_r4 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_829246_pg_82743 | so_829246_pg_82743 | pg_check | 1.0 | last meaningful line 0.5 h ago (52/52 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | so_4155825_pg_12782 | so_4155825_pg_12782 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3377660-27635 | 3377660 | witness_parent | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3378478_ff_33731 | so_3378478_ff_33731 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3378478_tt_33731 | so_3378478_tt_33731 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881-ins | s2eco-dp_col_h9_r0_p5__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 6.5 | last meaningful line 6.5 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 6.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | grt | 8.8 | last meaningful line 2.6 h ago (44/45 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
