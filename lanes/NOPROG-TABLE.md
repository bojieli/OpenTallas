# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 04:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 136, 'NO-DATA': 24, 'KEEP': 15, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 14.2 | last meaningful line 14.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 14.2 | last meaningful line 14.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 9.3 | last meaningful line 9.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 15.2 | last meaningful line 15.0 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 70.8 | last meaningful line 29.0 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (73/73 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.5 | overflow best 0.6448 last 0.6448 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (97/97 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.3 | overflow best 0.1994 last 0.1994 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 57.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1188399-32187 | 1188399 | check | 0.2 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1271053-6255 | 1271053 | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1272014-24194 | 1272014 | check | 0.1 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-16097-19453 | 16097 | route | 1.0 | last meaningful line 0.1 h ago (473/473 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3333-4149 | 3333 | route | 1.0 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3955122-19144 | 3955122 | route | 1.2 | last meaningful line 0.1 h ago (436/436 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-530420-22072 | 530420 | route | 0.6 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-704322-27457 | 704322 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | tiles_dry_tiles_plan | tiles_dry_tiles_plan | plan | 0.3 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.6 | overflow best 0.5883 last 0.5883 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9452 last 0.9587 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-210217 | svc_hi_dsdv_svc_rs__t6_rs | 3_1_place_gp_skip_io | 0.5 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dsk-a3 | dsk-a3 | grt | 0.1 | last meaningful line 0.0 h ago (936/936 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 9.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3822305-19706 | 3822305 | route | 0.9 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-386597-19470 | 386597 | route | 0.5 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-440333-4930 | 440333 | route | 0.4 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-453718-22103 | 453718 | route | 0.4 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-459390-12986 | 459390 | route | 0.4 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-494383-8160 | 494383 | route | 0.4 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-495938-4834 | 495938 | route | 0.4 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-510060-28690 | 510060 | route | 0.4 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-595576-23669 | 595576 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-595751-2362 | 595751 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-627547-30864 | 627547 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-861573-8493 | 861573 | build_s81_srx7_m0_hc_xs_bc_bub25_gold | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-861575-24873 | 861575 | build_s81_srx7_m0_hc_xs_bc_bub25_gold | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-861577-29279 | 861577 | build_s81_srx7_m0_hc_xs_bc_bub25_gold | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-861578-26381 | 861578 | build_s81_srx7_m0_hc_xs_bc_bub25_gold | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-959120-527 | 959120 | dump | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-994287-4050 | 994287 | route | 0.1 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-997288-18487 | 997288 | dump | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 4.8 | last meaningful line 1.3 h ago (385/1396 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 4.5 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.1 | last meaningful line 0.0 h ago (974/974 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.6 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.7983 last 0.7983 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.3 | overflow best 0.2938 last 0.3369 rows 1229 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.6 | last meaningful line 3.5 h ago (81/81 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.6 | overflow best 0.66 last 0.66 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.6 | last meaningful line 3.0 h ago (85/85 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.6 | overflow best 0.4346 last 0.4346 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.6 | last meaningful line 2.8 h ago (85/85 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 71.1 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 9.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1230123-0-check | ot-rb-1230123-0-check | check | 0.3 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 0.6 | last meaningful line 0.1 h ago (402/402 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1038076-12430 | 1038076 | route | 0.6 | last meaningful line 0.2 h ago (148/148 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1039409-29979 | 1039409 | route | 0.6 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 0.5 | last meaningful line 0.2 h ago (140/140 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1159265-20621 | 1159265 | check | 0.4 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1166768-25224 | 1166768 | check | 0.4 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 0.4 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1180319-24569 | 1180319 | check | 0.4 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1192149-16562 | 1192149 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1272576-18308 | 1272576 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1291039-1260 | 1291039 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1351522-32155 | 1351522 | route | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1390439-17326 | 1390439 | route | 0.1 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1390637-19312 | 1390637 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1393663-4968 | 1393663 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-254359-32024 | 254359 | route | 1.5 | last meaningful line 0.2 h ago (449/449 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-402506-4756 | 402506 | route | 1.4 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 1.8 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-777195-5804 | 777195 | base.drc | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-793437-2585 | 793437 | base.drc | 0.9 | last meaningful line 0.8 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-848756-11441 | 848756 | check | 0.8 | last meaningful line 0.8 h ago (133/133 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dtrial-grt-461613 | dtrial-grt | grt | 0.3 | last meaningful line 0.0 h ago (285/307 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dtrial-grt-929125 | dtrial-grt | grt | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-610443-0-check | ot-rb-610443-0-check | check | 0.2 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-875352-0-check | ot-rb-875352-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-188985-31486 | 188985 | check | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2790314-508 | 2790314 | base.drc | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-285243-11214 | 285243 | route | 0.4 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3066775-24088 | 3066775 | route | 1.1 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-308166-23587 | 308166 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3572304-11345 | 3572304 | check | 0.8 | last meaningful line 0.8 h ago (130/130 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3660703-16327 | 3660703 | base.drc | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3720458-14516 | 3720458 | base.drc | 0.7 | last meaningful line 0.5 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3751686-26590 | 3751686 | base.drc | 0.7 | last meaningful line 0.5 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3834241-5947 | 3834241 | route | 0.7 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-391643-32004 | 391643 | route | 0.3 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4039393-7821 | 4039393 | check | 0.6 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-4066453-12885 | 4066453 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-4143907-9761 | 4143907 | check | 0.5 | last meaningful line 0.5 h ago (184/184 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-466264-13211 | 466264 | check | 0.3 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | merged_20 | 2.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-588977-11154 | 588977 | check | 0.2 | last meaningful line 0.2 h ago (122/122 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-685976-9897 | 685976 | check | 0.2 | last meaningful line 0.2 h ago (214/214 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-808370-4054 | 808370 | hd_spn.abs | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-815118-25978 | 815118 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-919807-7162 | 919807 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-924594-28156 | 924594 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-931042-17030 | 931042 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-99893-31342 | 99893 | check | 0.5 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_817953_ff_15427 | so_817953_ff_15427 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_817953_tt_15427 | so_817953_tt_15427 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.9 | repair_Viol best 4033 last 4033 rows 693 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | ot-rb-773504-0-check | ot-rb-773504-0-check | check | 0.2 | last meaningful line 0.0 h ago (11314/11314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 1.0 | last meaningful line 0.3 h ago (263/263 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1283651-25957 | 1283651 | check | 1.0 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1741801-8188 | 1741801 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1809361-24880 | 1809361 | base.drc | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1974843-9728 | 1974843 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 0.8 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2850673-7866 | 2850673 | route | 0.7 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-285263-25794 | 285263 | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2956973-23035 | 2956973 | check | 0.6 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3144922-22427 | 3144922 | check | 0.6 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3261855-29954 | 3261855 | check | 0.6 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 0.5 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3700669-17206 | 3700669 | route | 0.5 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-4140351-9421 | 4140351 | route | 0.4 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 1.1 | last meaningful line 0.2 h ago (481/481 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-94734-20291 | 94734 | check | 0.4 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_1172116_short_3afdd80f74 | so_1172116_short_3afdd80f74 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_4138884_short_f4de1532d7 | so_4138884_short_f4de1532d7 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.8 | overflow best 0.3056 last 0.395 rows 449 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 2.6 | last meaningful line 0.1 h ago (903/903 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-3184672-0-check | ot-rb-3184672-0-check | check | 1.1 | last meaningful line 0.2 h ago (11304/11304 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-19423-27403 | 19423 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-25183-28444 | 25183 | check | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3446545-30871 | 3446545 | base.drc | 0.8 | last meaningful line 0.8 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 0.8 | last meaningful line 0.1 h ago (404/404 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 0.8 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3535695-20607 | 3535695 | base.drc | 0.8 | last meaningful line 0.7 h ago (16/16 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3624819-21330 | 3624819 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3673967-20607 | 3673967 | base.drc | 0.6 | last meaningful line 0.5 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3710009-29413 | 3710009 | base.drc | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-37976-16228 | 37976 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3916491-18647 | 3916491 | route | 0.4 | last meaningful line 0.1 h ago (135/135 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 0.3 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-4063442-8052 | 4063442 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-4134487-28812 | 4134487 | route | 0.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4185833-28843 | 4185833 | check | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4192112-3022 | 4192112 | check | 0.1 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-46412-9171 | 46412 | check | 0.1 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-48407-25809 | 48407 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-60524-28635 | 60524 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-89904-27090 | 89904 | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 5.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-873183-23888 | 873183 | parent | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-169097 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177-ins | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659 | s2eco-dp_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 29.8 | last meaningful line 1.3 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 7.8 | last meaningful line 7.7 h ago (6/6 lines) | PROGRESS: computing (2 cores), quiet 7.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 10.1 | last meaningful line 0.5 h ago (21/21 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.9 | drt_violations best 815 last 815 rows 12 | before-window best 226404, window best 815 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
