# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'NO-DATA': 27, 'YOUNG': 79, 'KEEP': 20, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 12.5 | last meaningful line 12.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 12.5 | last meaningful line 12.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 42.3 | drt_violations best 1270 last 5078 rows 39 | before-window best 1270, window best 5078 | R5 iteration 35 report: 7380 of | DRT-BOX-STALL: iteration 35 report: 7380 of 7380 markers inside one 100 um box at x2300 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 7.5 | last meaningful line 7.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 13.4 | last meaningful line 13.3 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 69.1 | last meaningful line 29.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | ap-ageom-kw-svc-hi-dsdv-svc-rs--t4-att-dump-3127717 | svc-hi-dsdv-svc-rs--t4-att-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 0.4 | last meaningful line 0.3 h ago (365/366 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 0.8 | overflow best 0.8176 last 0.8194 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.6 | repair_Viol best 3006 last 3006 rows 290 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2287239 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 0.6 | repair_Viol best 4116 last 4116 rows 684 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 55.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1902224-4557 | 1902224 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-2822377-10803 | 2822377 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2871802-1186 | 2871802 | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3050784-12045 | 3050784 | check | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3051989-26285 | 3051989 | check | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3061235-11163 | 3061235 | check | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3112127-22447 | 3112127 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3114907-6011 | 3114907 | check | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3126731-16469 | 3126731 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 28.0 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 4.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2499170 | kv3_hgi_v1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v7-682008 | kv3_hgi_v7 | 6_report | 4.4 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-3372119 | kv3_pv_v1n | 3_3_place_gp | 2.5 | overflow best 0.3022 last 0.5803 rows 94 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3653608 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (85/85 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2265175 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.3 | repair_Viol best 4031 last 4031 rows 1275 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 8.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2632849-25268 | 2632849 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2640047-4451 | 2640047 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 45.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1242312 | s2eco-dp_ot_s81sl_leaf__t8 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 8.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 2.8 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.0 h ago (854/854 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 1.9 | repair_Remaining best 524242 last 524242 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.5 | overflow best 0.2938 last 0.338 rows 855 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.9 | last meaningful line 1.8 h ago (81/81 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.8 | last meaningful line 1.3 h ago (85/85 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.8 | last meaningful line 1.0 h ago (85/85 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 69.3 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 7.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-17012-27829 | 17012 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-30009-28715 | 30009 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-31903-30081 | 31903 | check | 0.0 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-34149-15999 | 34149 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3877073-2533 | 3877073 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3999656-8002 | 3999656 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4000848-24926 | 4000848 | route | 0.3 | last meaningful line 0.0 h ago (427/427 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4009968-16228 | 4009968 | route | 0.3 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4130956-765 | 4130956 | check | 0.1 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4154378-4333 | 4154378 | check | 0.1 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4171128-28567 | 4171128 | g | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4191148-22413 | 4191148 | check | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 6.0 | last meaningful line 6.0 h ago (6/6 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3770383 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 3.2 | last meaningful line 2.5 h ago (2509/3528 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | ot-rb-3738362-0-check | ot-rb-3738362-0-check | check | 0.5 | last meaningful line 0.1 h ago (11302/11302 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | ot-rb-3754910-0-check | ot-rb-3754910-0-check | check | 0.5 | last meaningful line 0.0 h ago (11302/11302 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1051364-31852 | 1051364 | check | 0.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1060813-21376 | 1060813 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1062488-20595 | 1062488 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1062892-9530 | 1062892 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1106221-1518 | 1106221 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1179230-14778 | 1179230 | check | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1180751-16673 | 1180751 | hd_ctl.abs | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1196936-31288 | 1196936 | hd_ctl.abs | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1203123-27366 | 1203123 | check | 0.0 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1227400-19937 | 1227400 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-263491-16555 | 263491 | drc_truth | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-369852-9421 | 369852 | route | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3871149-8755 | 3871149 | base.drc | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-4051145-16078 | 4051145 | route | 0.4 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-424666-11736 | 424666 | check | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | otc-73455-1046 | 73455 | route | 0.3 | last meaningful line 0.0 h ago (556/557 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-856837-20018 | 856837 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2417297-26867 | 2417297 | route | 0.2 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2442080-23208 | 2442080 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2520279-25885 | 2520279 | check | 0.2 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2705479-11997 | 2705479 | check | 0.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2722831-32684 | 2722831 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2722923-19489 | 2722923 | check | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2724440-31540 | 2724440 | check | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2725541-1258 | 2725541 | check | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2727489-24077 | 2727489 | check | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2730947-225 | 2730947 | drc_truth | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2736939-18850 | 2736939 | check | 0.0 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3380568 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 3.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 3.3 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.0 | overflow best 0.3056 last 0.3899 rows 362 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.1 | overflow best 0.2965 last 0.3158 rows 366 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-2261803-799 | 2261803 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-2417560-1703 | 2417560 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2448548-23680 | 2448548 | check | 0.0 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2450039-20110 | 2450039 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_2455180 | s2wide_2455180 | s2close_r4 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_829246_pg_82743 | so_829246_pg_82743 | pg_check | 0.5 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | so_4155825_ff_12782 | so_4155825_ff_12782 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_4155825_tt_12782 | so_4155825_tt_12782 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2881034-30705 | 2881034 | g | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2629963-17443 | 2629963 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2633432-31261 | 2633432 | witness | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2659781-8902 | 2659781 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4034534-1322 | 4034534 | deck_pin | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3845118_short_968275cf79 | so_3845118_short_968275cf79 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2772478-7961 | 2772478 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2773840-30445 | 2773840 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2773866-29958 | 2773866 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408-ins | s2eco-dp_col_h10_r0_p1__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2363535_ff_24020 | so_2363535_ff_24020 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2363535_tt_24020 | so_2363535_tt_24020 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 8.3 | last meaningful line 0.8 h ago (17/17 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.1 | drt_violations best 2488 last 2488 rows 5 | before-window best 226404, window best 2488 | PROGRESS: drt_violations improved 98.9 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
