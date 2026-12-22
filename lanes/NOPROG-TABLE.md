# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 03:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'YOUNG': 113, 'NO-DATA': 28, 'KEEP': 16, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 13.2 | last meaningful line 13.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 13.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 13.2 | last meaningful line 13.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 13.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 8.3 | last meaningful line 8.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 14.2 | last meaningful line 14.0 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 69.8 | last meaningful line 29.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 9.9 | drt_violations best 945 last 945 rows 10 | before-window best 226404, window best 945 | R5 iteration 5 report: 1840 of 2 | DRT-BOX-STALL: iteration 5 report: 1840 of 2035 markers inside one 100 um box at x1200 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 1.2 | last meaningful line 0.3 h ago (375/376 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.8 | overflow best 0.682 last 0.682 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.8273 last 0.8273 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2287239 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.4345 last 0.4345 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 56.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-16097-19453 | 16097 | route | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3333-4149 | 3333 | route | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 28.8 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-3683824-8659 | 3683824 | route | 0.4 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3702438-30041 | 3702438 | base.drc | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3789231-27528 | 3789231 | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3811490-10047 | 3811490 | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3955122-19144 | 3955122 | route | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-4148625-14792 | 4148625 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 5.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2499170 | kv3_hgi_v1 | 5_1_grt | 0.9 | last meaningful line 0.5 h ago (352/1369 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl42bc8b12-3520594 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (487/487 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (1082/1082 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-3513394 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 8.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3521405-28270 | 3521405 | base.drc | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 9.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 3.8 | last meaningful line 0.3 h ago (385/389 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 3.5 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.0 h ago (902/902 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.6 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.5 | repair_Viol best 4030 last 4030 rows 545 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.3 | overflow best 0.2938 last 0.3427 rows 1028 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.6 | last meaningful line 2.5 h ago (81/81 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.6 | overflow best 0.822 last 0.8403 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.6 | last meaningful line 2.0 h ago (85/85 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 2_2_floorplan_macro | 0.6 | last meaningful line -0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.6 | last meaningful line 1.8 h ago (85/85 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 70.1 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 8.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-145682-8676 | 145682 | check | 0.6 | last meaningful line 0.5 h ago (164/164 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-216394-21734 | 216394 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-254359-32024 | 254359 | route | 0.5 | last meaningful line 0.1 h ago (392/392 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-4000848-24926 | 4000848 | route | 1.0 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-402506-4756 | 402506 | route | 0.4 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-406047-2612 | 406047 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-408532-23927 | 408532 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-4191148-22413 | 4191148 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 0.8 | last meaningful line 0.2 h ago (272/272 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-427131-17870 | 427131 | check | 0.3 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-453992-13699 | 453992 | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-469085-27612 | 469085 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-469727-3943 | 469727 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-470134-11316 | 470134 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-514523-5138 | 514523 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-533883-5088 | 533883 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-588270-16267 | 588270 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-663100-1524 | 663100 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_647013_ff_18997 | so_647013_ff_18997 | sta | 0.1 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_647013_tt_18997 | so_647013_tt_18997 | sta | 0.1 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3062709-0-check | ot-rb-3062709-0-check | check | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3121934-0-check | ot-rb-3121934-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3738362-0-check | ot-rb-3738362-0-check | check | 1.2 | last meaningful line 0.1 h ago (11310/11310 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | ot-rb-3754910-0-check | ot-rb-3754910-0-check | check | 1.2 | last meaningful line 0.2 h ago (11310/11310 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1179230-14778 | 1179230 | check | 0.8 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1203123-27366 | 1203123 | check | 0.8 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1227400-19937 | 1227400 | check | 0.8 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1996115-1013 | 1996115 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2112247-17909 | 2112247 | check | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2393921-8880 | 2393921 | route | 0.4 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2453202-3696 | 2453202 | check | 0.3 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2583906-3968 | 2583906 | check | 0.3 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2790314-508 | 2790314 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2860301-24906 | 2860301 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2975334-27314 | 2975334 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3012972-18599 | 3012972 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3062180-4168 | 3062180 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3065640-5794 | 3065640 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3066775-24088 | 3066775 | route | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3098887-2424 | 3098887 | hd_st_k5.abs | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3099048-30472 | 3099048 | abs | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3100096-31025 | 3100096 | abs | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3106038-18096 | 3106038 | hd_st_k5.abs | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3194566-4100 | 3194566 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-539686-20842 | 539686 | macros_only_11 | 1.0 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-856837-20018 | 856837 | check | 0.9 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 9.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1025113-2977 | 1025113 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 0.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2417297-26867 | 2417297 | route | 1.0 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2948285-9985 | 2948285 | check | 0.6 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2974119-26087 | 2974119 | check | 0.6 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3245521-15978 | 3245521 | base.drc | 0.4 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-327059-18368 | 327059 | check | 0.2 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3308668-23396 | 3308668 | check | 0.4 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3312265-29466 | 3312265 | check | 0.4 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3632836-2746 | 3632836 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3791052-24236 | 3791052 | check | 0.3 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3980964-9746 | 3980964 | route | 0.3 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 0.1 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-805602-2615 | 805602 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-828556-6079 | 828556 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-925700-4204 | 925700 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4138884_ff_9531 | so_4138884_ff_9531 | s2close_sk | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_4138884_tt_9531 | so_4138884_tt_9531 | s2close_sk | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_936316_ff_49413 | so_936316_ff_49413 | sta | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_936316_tt_49413 | so_936316_tt_49413 | sta | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | postplace_setup | 4.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.8 | overflow best 0.3056 last 0.3962 rows 425 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 6.8 | overflow best 0.2965 last 0.3024 rows 427 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | ot-rb-3184672-0-check | ot-rb-3184672-0-check | check | 0.1 | last meaningful line 0.0 h ago (11169/11169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2624094-7185 | 2624094 | check | 0.6 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2630182-25780 | 2630182 | check | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2723912-3102 | 2723912 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2945984-14067 | 2945984 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2980438-27784 | 2980438 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2981430-20050 | 2981430 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2982039-28916 | 2982039 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2994298-3383 | 2994298 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3175804-11464 | 3175804 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3191004-17303 | 3191004 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3192235-21308 | 3192235 | check | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3226242-9920 | 3226242 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3269290-14134 | 3269290 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3186205_ff_15608 | so_3186205_ff_15608 | sta | 0.1 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3186205_tt_15608 | so_3186205_tt_15608 | sta | 0.1 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3246480_ff_57112 | so_3246480_ff_57112 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3246480_tt_57112 | so_3246480_tt_57112 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_829246_pg_82743 | so_829246_pg_82743 | pg_check | 1.3 | last meaningful line 0.7 h ago (52/52 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 4.0 |  | NO-DATA: no log found |  |
| intel2 | so_1687793_ff_18438 | so_1687793_ff_18438 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_1687793_tt_18438 | so_1687793_tt_18438 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_4155825_short_8721bf67ab | so_4155825_short_8721bf67ab | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3521355_ff_8754 | so_3521355_ff_8754 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3602730_ff_85422 | so_3602730_ff_85422 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3602730_tt_85422 | so_3602730_tt_85422 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3602783_ff_73491 | so_3602783_ff_73491 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3602783_tt_73491 | so_3602783_tt_73491 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 6.8 | last meaningful line 6.8 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 9.1 | last meaningful line 0.5 h ago (19/19 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
