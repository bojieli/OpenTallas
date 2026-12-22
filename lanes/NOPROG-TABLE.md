# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 03:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'YOUNG': 97, 'NO-DATA': 24, 'KEEP': 14, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 12.7 | last meaningful line 12.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 12.7 | last meaningful line 12.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 7.8 | last meaningful line 7.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 13.7 | last meaningful line 13.5 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 69.3 | last meaningful line 67.5 h ago (3606/3606 lines) | NO-PROGRESS: no new non-iteration log line for 67.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.4 | drt_violations best 1250 last 1250 rows 7 | before-window best 226404, window best 1250 | R5 iteration 5 report: 1840 of | DRT-BOX-STALL: iteration 5 report: 1840 of 2035 markers inside one 100 um box at x1200 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (369/370 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.1 | overflow best 0.6448 last 0.6448 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.3 | repair_Viol best 4037 last 4037 rows 757 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2287239 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 55.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3050784-12045 | 3050784 | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3051989-26285 | 3051989 | check | 0.3 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3114907-6011 | 3114907 | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3126731-16469 | 3126731 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3294780-17490 | 3294780 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3348791-15963 | 3348791 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3392391-17715 | 3392391 | drc_truth | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3416042-23230 | 3416042 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 28.3 | last meaningful line 0.1 h ago (631/631 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2499170 | kv3_hgi_v1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (352/356 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v7-682008 | kv3_hgi_v7 | generate_abstract | 4.7 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-3372119 | kv3_pv_v1n | 3_3_place_gp | 2.7 | overflow best 0.3022 last 0.6055 rows 135 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3653608 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (85/85 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2265175 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 8.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2632849-25268 | 2632849 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2818448-23484 | 2818448 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3011004-30375 | 3011004 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 46.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1242312 | s2eco-dp_ot_s81sl_leaf__t8 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2846024_short_5fa6d60c86 | so_2846024_short_5fa6d60c86 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 8.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 3.0 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.0 h ago (870/870 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 2.1 | last meaningful line 0.1 h ago (601/601 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.8 | overflow best 0.2938 last 0.3438 rows 917 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.1 | last meaningful line 2.0 h ago (81/81 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.1 | last meaningful line 1.5 h ago (85/85 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (85/85 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 69.6 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 7.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-145682-8676 | 145682 | check | 0.1 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-146609-11661 | 146609 | truth | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-216394-21734 | 216394 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-254359-32024 | 254359 | route | 0.0 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-31903-30081 | 31903 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-34149-15999 | 34149 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3999656-8002 | 3999656 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-4000848-24926 | 4000848 | route | 0.5 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-4009968-16228 | 4009968 | route | 0.5 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-4154378-4333 | 4154378 | check | 0.3 | last meaningful line 0.3 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4191148-22413 | 4191148 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 0.3 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3770383 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 3.4 | last meaningful line 2.8 h ago (2509/3528 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | infallible_goodall | infallible_goodall | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3738362-0-check | ot-rb-3738362-0-check | check | 0.7 | last meaningful line 0.2 h ago (11304/11304 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | ot-rb-3754910-0-check | ot-rb-3754910-0-check | check | 0.7 | last meaningful line 0.2 h ago (11304/11304 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1051364-31852 | 1051364 | check | 0.3 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1060813-21376 | 1060813 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1062488-20595 | 1062488 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1062892-9530 | 1062892 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1179230-14778 | 1179230 | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1203123-27366 | 1203123 | check | 0.3 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1227400-19937 | 1227400 | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1304843-32505 | 1304843 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1804662-8125 | 1804662 | drc_truth | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1811040-4091 | 1811040 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1896773-20880 | 1896773 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1898861-27560 | 1898861 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1966957-17395 | 1966957 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1996115-1013 | 1996115 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2072054-3681 | 2072054 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3871149-8755 | 3871149 | base.drc | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-4051145-16078 | 4051145 | route | 0.6 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | merged.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | otc-856837-20018 | 856837 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 8.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2417297-26867 | 2417297 | route | 0.5 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2442080-23208 | 2442080 | base.drc | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2705479-11997 | 2705479 | check | 0.3 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2722831-32684 | 2722831 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2722923-19489 | 2722923 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2724440-31540 | 2724440 | check | 0.3 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2725541-1258 | 2725541 | check | 0.3 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2727489-24077 | 2727489 | check | 0.3 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2730947-225 | 2730947 | drc_truth | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2843255-19052 | 2843255 | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2884998-10814 | 2884998 | check | 0.2 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2929716-20222 | 2929716 | check | 0.2 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2948285-9985 | 2948285 | check | 0.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2974119-26087 | 2974119 | check | 0.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2999384-23487 | 2999384 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3084956-30460 | 3084956 | wiremat | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3380568 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 3.5 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.3 | overflow best 0.3056 last 0.4377 rows 389 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9972 last 0.9972 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.979 last 0.979 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.3 | overflow best 0.2965 last 0.3082 rows 390 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-2448548-23680 | 2448548 | check | 0.3 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2479355-7632 | 2479355 | check | 0.2 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2573749-32665 | 2573749 | check | 0.2 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2624094-7185 | 2624094 | check | 0.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2630182-25780 | 2630182 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2683223-1807 | 2683223 | check | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2715356-16505 | 2715356 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2723912-3102 | 2723912 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_2455180 | s2wide_2455180 | s2close_r4 | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_829246_pg_82743 | so_829246_pg_82743 | pg_check | 0.8 | last meaningful line 0.2 h ago (52/52 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 3.5 |  | NO-DATA: no log found |  |
| intel2 | so_4155825_ff_12782 | so_4155825_ff_12782 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_4155825_tt_12782 | so_4155825_tt_12782 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3447545-10272 | 3447545 | g | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3451688-19039 | 3451688 | g | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3452346-8974 | 3452346 | g | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4034534-1322 | 4034534 | shorts | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881-ins | s2eco-dp_col_h9_r0_p5__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 6.3 | last meaningful line 6.3 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 8.6 | last meaningful line 0.5 h ago (18/18 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
