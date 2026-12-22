# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 142, 'NO-DATA': 33, 'KEEP': 14, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 14.0 | last meaningful line 13.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 14.0 | last meaningful line 13.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 9.0 | last meaningful line 8.8 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 14.9 | last meaningful line 14.8 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 70.6 | last meaningful line 29.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 1.9 | drt_violations best 846 last 846 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.3 | last meaningful line 0.5 h ago (73/73 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.3 | overflow best 0.8176 last 0.8194 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3110891 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.1 | overflow best 0.8399 last 0.8399 rows 15 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 56.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-1002366-27448 | 1002366 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1029685-25487 | 1029685 | 5_2_route | 0.0 | drt_violations best 846 last 846 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | otc-1079990-24394 | 1079990 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-16097-19453 | 16097 | route | 0.8 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3333-4149 | 3333 | route | 0.8 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 29.5 | last meaningful line 1.0 h ago (646/646 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | otc-3955122-19144 | 3955122 | route | 0.9 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-530420-22072 | 530420 | route | 0.4 | last meaningful line 0.1 h ago (284/284 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-704322-27457 | 704322 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-768708-5989 | 768708 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 5.9 |  | NO-DATA: no log found |  |
| epyc10 | tiles_dry_tiles_plan | tiles_dry_tiles_plan | plan | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl42bc8b12-3520594 | kv3_hgi_v1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2951428 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-222987 | svc_hi_dsdv_svc_rs__t5 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 3_3_place_gp | 1.0 | overflow best 0.3206 last 0.3206 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-174709 | svc_hi_dsdv_svc_rs__t6_rs | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-210217 | svc_hi_dsdv_svc_rs__t6_rs | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-3513394 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | 6_report | 0.6 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 9.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-122075-13194 | 122075 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-168828-11266 | 168828 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-172152-20659 | 172152 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-175133-22218 | 175133 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-200475-5209 | 200475 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-205101-29795 | 205101 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-213663-2874 | 213663 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-214506-3617 | 214506 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-234839-13492 | 234839 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-259521-4359 | 259521 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3822305-19706 | 3822305 | route | 0.4 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-4169976-7996 | 4169976 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4172655-15755 | 4172655 | build_s81_srx7_m3_hc_xs_bc_a4951_bub25 | 0.2 | last meaningful line 0.2 h ago (753/753 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_202694_short_0831b8de6b | so_202694_short_0831b8de6b | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_254302_ff_87859 | so_254302_ff_87859 | sta | 0.0 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_254302_tt_87859 | so_254302_tt_87859 | sta | 0.0 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_275868_ff_88242 | so_275868_ff_88242 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_275868_tt_88242 | so_275868_tt_88242 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 9.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 5_1_grt | 4.5 | last meaningful line 1.0 h ago (385/1396 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 4.3 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.9 | last meaningful line 0.0 h ago (953/953 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.4 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-294811 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.9347 last 0.9356 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.0 | overflow best 0.2938 last 0.34 rows 1179 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.4 | last meaningful line 3.3 h ago (81/81 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-190532 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.3 | repair_Remaining best 230056 last 230056 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-135834 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | overflow best 0.8777 last 0.8813 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.3 | last meaningful line 2.8 h ago (85/85 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-164048 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.4 | overflow best 0.6364 last 0.6364 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.3 | last meaningful line 2.5 h ago (85/85 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 70.8 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 9.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1230123-0-check | ot-rb-1230123-0-check | check | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1014005-6236 | 1014005 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1026012-1329 | 1026012 | route | 0.3 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1038076-12430 | 1038076 | route | 0.3 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1039409-29979 | 1039409 | route | 0.3 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1080140-31422 | 1080140 | route | 0.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1159265-20621 | 1159265 | check | 0.1 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1166768-25224 | 1166768 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1167523-4174 | 1167523 | route | 0.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1180319-24569 | 1180319 | check | 0.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1192149-16562 | 1192149 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1202016-26915 | 1202016 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1258713-5773 | 1258713 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-254359-32024 | 254359 | route | 1.3 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-402506-4756 | 402506 | route | 1.1 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-4192733-3426 | 4192733 | route | 1.6 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-663100-1524 | 663100 | base.drc | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-719509-8183 | 719509 | check | 0.7 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-777195-5804 | 777195 | base.drc | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-793437-2585 | 793437 | base.drc | 0.6 | last meaningful line 0.5 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-848756-11441 | 848756 | check | 0.5 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dtrial-grt-461613 | dtrial-grt | grt | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-188985-31486 | 188985 | check | 0.2 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2790314-508 | 2790314 | base.drc | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-285243-11214 | 285243 | route | 0.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3012972-18599 | 3012972 | check | 0.8 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3066775-24088 | 3066775 | route | 0.8 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-308166-23587 | 308166 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3309227-14329 | 3309227 | route | 0.7 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3370478-4379 | 3370478 | route | 0.7 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-340559-717 | 340559 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3417698-2257 | 3417698 | route | 0.7 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3572304-11345 | 3572304 | check | 0.6 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3660703-16327 | 3660703 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3720458-14516 | 3720458 | base.drc | 0.5 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-374335-6606 | 374335 | geo | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3751686-26590 | 3751686 | base.drc | 0.5 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3834241-5947 | 3834241 | route | 0.4 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-391643-32004 | 391643 | route | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4039393-7821 | 4039393 | check | 0.3 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4066453-12885 | 4066453 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-4143907-9761 | 4143907 | check | 0.3 | last meaningful line 0.2 h ago (184/184 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-440960-4358 | 440960 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-462312-20329 | 462312 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-466264-13211 | 466264 | check | 0.0 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-466460-7192 | 466460 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-483622-26516 | 483622 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-539686-20842 | 539686 | merged_10 | 1.7 | last meaningful line -0.0 h ago (824/824 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-99893-31342 | 99893 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_483647_ff_17936 | so_483647_ff_17936 | sta | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_483647_tt_17936 | so_483647_tt_17936 | sta | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_490288_ff_49601 | so_490288_ff_49601 | sta | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_490288_tt_49601 | so_490288_tt_49601 | sta | 0.0 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-1664479 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4033 last 4033 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | otc-1030429-18699 | 1030429 | route | 0.8 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1283651-25957 | 1283651 | check | 0.7 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1546055-3369 | 1546055 | check | 0.7 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1809361-24880 | 1809361 | base.drc | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2105753-29049 | 2105753 | check | 0.6 | last meaningful line 0.5 h ago (126/126 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2173148-6905 | 2173148 | check | 0.5 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2222457-27343 | 2222457 | route | 0.5 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2366685-762 | 2366685 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2615286-18501 | 2615286 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2850673-7866 | 2850673 | route | 0.4 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-285263-25794 | 285263 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2956973-23035 | 2956973 | check | 0.4 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3144922-22427 | 3144922 | check | 0.4 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3261855-29954 | 3261855 | check | 0.3 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-327059-18368 | 327059 | check | 0.9 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3447916-15339 | 3447916 | route | 0.3 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3700669-17206 | 3700669 | route | 0.2 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4140351-9421 | 4140351 | route | 0.2 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-634093-9827 | 634093 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-663824-26594 | 663824 | c3_m2_side_spacing_10.deck | 0.0 | last meaningful line -0.0 h ago (2546/2546 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-673629-17377 | 673629 | route | 0.8 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-674543-7522 | 674543 | geo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-94734-20291 | 94734 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_4138884_ff_9531 | so_4138884_ff_9531 | s2close_sk | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_560552_ff_41926 | so_560552_ff_41926 | sta | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_560552_tt_41926 | so_560552_tt_41926 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | acl-3999439 | acl | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | boring_proskuriakova | boring_proskuriakova | short | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3069590 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.5 | overflow best 0.3056 last 0.395 rows 449 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.3 | overflow best 0.1966 last 0.1966 rows 44 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 7.6 | overflow best 0.2965 last 0.5302 rows 480 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | ot-rb-3184672-0-check | ot-rb-3184672-0-check | check | 0.8 | last meaningful line 0.1 h ago (11302/11302 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3367054-19665 | 3367054 | check | 0.7 | last meaningful line 0.5 h ago (129/129 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3433027-15762 | 3433027 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3436706-25582 | 3436706 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3446545-30871 | 3446545 | base.drc | 0.6 | last meaningful line 0.5 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3514979-5926 | 3514979 | route | 0.5 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3516230-8538 | 3516230 | route | 0.5 | last meaningful line 0.3 h ago (138/138 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3535695-20607 | 3535695 | base.drc | 0.5 | last meaningful line 0.5 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3624819-21330 | 3624819 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3673967-20607 | 3673967 | base.drc | 0.4 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3688691-21679 | 3688691 | base.drc | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3710009-29413 | 3710009 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3741450-7347 | 3741450 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-3830032-5051 | 3830032 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3880921-19221 | 3880921 | build_s81_srx7_m0_hc_xs_bc_bub25 | 0.2 | last meaningful line 0.0 h ago (731/731 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3916491-18647 | 3916491 | route | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3995150-30324 | 3995150 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3996194-10973 | 3996194 | route | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2947344 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_3186205_short_c79c3773c4 | so_3186205_short_c79c3773c4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3246480_short_d6d9fadcdb | so_3246480_short_d6d9fadcdb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 4.7 |  | NO-DATA: no log found |  |
| intel2 | so_1687793_short_9c649b1d45 | so_1687793_short_9c649b1d45 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-169097-ins | s2eco-dp_col_h9_r0_p5__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177-ins | s2eco-dp_col_h9_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-4034659-ins | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1959881 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2730789 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 7.5 | last meaningful line 7.5 h ago (6/6 lines) | PROGRESS: computing (2.65 cores), quiet 7.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 9.8 | last meaningful line 0.8 h ago (20/20 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 10.6 | drt_violations best 815 last 815 rows 12 | before-window best 226404, window best 815 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
