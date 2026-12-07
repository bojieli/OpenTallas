# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 01:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'NO-DATA': 11, 'YOUNG': 63, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 10, 'PAUSED': 182}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-ot_s81sl_leaf__t36-2158291 | ot_s81sl_leaf__t36 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:62296 -> 10:48555 | GRT-LABEL: DESIGN-FAIL: overflow 48555 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b1__t1-490786 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 0.0 | grt rounds 2 overflow 5:24842 -> 10:6826 | GRT-LABEL: DESIGN-FAIL: overflow 6826 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b2__t1-491356 | ot_s81_spine_h9r0b2__t1 | 5_1_grt | 0.0 | grt rounds 2 overflow 5:23332 -> 10:4520 | GRT-LABEL: DESIGN-FAIL: overflow 4520 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-serdes--t3-dump-1789454 | serdes--t3-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1604822 | kv3_pc | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | 5_2_route | 7.2 | drt_violations best 23878 last 23878 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-3316826 | ot_s81sl_leaf__t43 | 5_1_grt | 5.1 | last meaningful line 0.7 h ago (274/1281 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5418/5418 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_2_place_iop | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1219176-16125 | 1219176 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 1.1 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_1399154_short_0d7603284b | so_1399154_short_0d7603284b | generate_abstract | 0.3 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1625327_short_26b67b263b | so_1625327_short_26b67b263b | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_67562_pg_14975 | so_67562_pg_14975 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_67676_pg_50537 | so_67676_pg_50537 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-3251418 | cbn_q00 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | 5_2_route | 3.9 | drt_violations best 32371 last 32371 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-3048031 | kv3_hg_v1p2 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | qcdrtmass-cl19-SY2f | qcdrtmass-cl19-SY2f | SY2f | 1.2 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_1120184_short_020c12b0a0 | so_1120184_short_020c12b0a0 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-415406 | col_h10_r0_p1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-377345 | col_h10_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4279 last 0.4279 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-983901 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 10.4 | last meaningful line 0.8 h ago (49/49 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-4188697 | dsdv_slice_iq_C__t1 | 1_synth | 0.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | STAGE1_ADVISORY | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-436219 | ot_s81sl_leaf__t16 | 3_1_place_gp_skip_io | 0.0 | overflow best 0.8397 last 0.8397 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-278212 | ot_s81sl_leaf__t25 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3972892 | ot_s81sl_leaf__t53 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-4177084 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-4089653 | ot_s81sl_leaf__t71 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-3906722 | serdes__t14 | port_bind | 0.4 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (1281/1282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 6.8 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3821111-6042 | 3821111 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_249285_ff_877 | so_249285_ff_877 | 6_report | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_249285_tt_877 | so_249285_tt_877 | 6_report | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_349008_pg_50694 | so_349008_pg_50694 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3599360_pg_86835 | so_3599360_pg_86835 | pg_check | 0.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-3925751 | cbn_q00 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (8085/8085 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (1189/1189 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2526540 | col_h10_r1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8508 last 8508 rows 378 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-3869464 | ot_s81sl_leaf__t11 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-2498285 | ot_s81sl_leaf__t21 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-395708 | ot_s81sl_leaf__t35 | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (269/1278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3117265 | sle_fe_v2 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2637373 | sle_hc0 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | drdfull_s81_site_route_ck | drdfull_s81_site_route_ck | combo | 0.1 | last meaningful line 0.0 h ago (889/890 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1236096-436 | 1236096 | 5_2_route | 2.0 | last meaningful line 0.5 h ago (1299/1300 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1573056-26994 | 1573056 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1717750 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1616905 | ot_s81_spine_h9r0c__t1 | 5_2_route | 5.9 | drt_violations best 31761 last 31761 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_1_grt | 6.0 | last meaningful line 0.5 h ago (273/1284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1740282 | ot_s81sl_leaf__t14 | 5_1_grt | 5.8 | last meaningful line 0.3 h ago (279/1284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 5_2_route | 3.8 | drt_violations best 22130 last 22130 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-1922426 | ot_s81sl_leaf__t41 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8049 last 0.8049 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1469574 | ot_s81sl_leaf__t56 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 4.7 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | so_1991591_pg_68941 | so_1991591_pg_68941 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | colcredit_merge | colcredit_merge | chain | 0.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-965507 | ot_s81sl_leaf__t3 | 5_1_grt | 5.3 | last meaningful line 0.3 h ago (281/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 5.1 | overflow best 0.2996 last 0.5014 rows 712 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2966409 | ot_s81sl_leaf__t51 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-3405428 | ot_s81sl_leaf__t59 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7619 last 0.8258 rows 14 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-1172694 | ot_s81sl_leaf__t66 | 5_1_grt | 5.3 | last meaningful line 1.0 h ago (282/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3688662-5480 | 3688662 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3693713-21083 | 3693713 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3698069-3662 | 3698069 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3720034-7975 | 3720034 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-168059 | col_h10_r1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | otc-1171575-13143 | 1171575 | 5_1_grt | 0.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 40.7 | drt_violations best 6 last 6 rows 44 | before-window best 6869, window best 6 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 12.4 | drt_violations best 140936 last 140936 rows 1 | before-window best 140936, window best 140936 | PROGRESS: drt_violations: active iteration at 104211 < best completed total 140936 (in-ite |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 16.8 | drt_violations best 28818 last 28818 rows 2 | before-window best 143049, window best 28818 | PROGRESS: drt_violations improved 79.9 % in window |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 11.5 | drt_violations best 6055 last 6055 rows 2 | before-window best 97918, window best 6055 | PROGRESS: drt_violations improved 93.8 % in window |  |
| epyc7 | dpkit-kit-167685 | kit | 5_1_grt | 7.1 | last meaningful line 4.0 h ago (290/1300 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 4_1_cts | 4.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 12.0 | last meaningful line 4.8 h ago (86/86 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 8.7 | overflow best 0.2952 last 0.2993 rows 246 | before-window best 0.5998, window best 0.2952 | PROGRESS: overflow improved 50.8 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 32.2 | drt_violations best 901 last 7486 rows 18 | before-window best 1998, window best 901 | PROGRESS: drt_violations improved 54.9 % in window |  |
| epyc10 | dpkit-hd_lep0N_w-3866323 | hd_lep0N_w | 5_2_route | 4.8 | drt_violations best 46910 last 46910 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hub_Wo-4141904 | kv3_hub_Wo | 3_3_place_gp | 6.6 | overflow best 0.0977 last 0.0999 rows 181 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1719512 | kv3_pc_v1 | 3_5_place_dp | 7.7 | last meaningful line 1.8 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2775126 | kv3_pc_v1 | 3_5_place_dp | 7.2 | last meaningful line 0.3 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2846554 | kv3_pc_v1 | 3_3_place_gp | 7.1 | overflow best 0.1668 last 0.1668 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3853647 | kv3_pc_v1 | 3_5_place_dp | 9.1 | last meaningful line 1.8 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2793595 | kv3_pc_v1 | 3_5_place_dp | 7.2 | last meaningful line 0.0 h ago (66/66 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3671502 | kv3_pc_v1 | 3_5_place_dp | 9.2 | last meaningful line 2.0 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_3_place_gp | 7.1 | overflow best 0.2023 last 0.2023 rows 40 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v3-2926020 | kv3_pc_v3 | 3_4_place_resized | 7.1 | repair_Remaining best 327458 last 327458 rows 48 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-557749 | ot_s81sl_leaf__t24 | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (86/86 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3578917 | ot_s81sl_leaf__t26 | 3_3_place_gp | 5.0 | overflow best 0.3032 last 0.506 rows 182 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1823445 | ot_s81sl_leaf__t34 | 3_3_place_gp | 7.7 | overflow best 0.3017 last 0.4728 rows 257 | before-window best 0.6335, window best 0.3017 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-1025346 | ot_s81sl_leaf__t37 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (278/278 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-963193 | ot_s81sl_leaf__t39 | 3_3_place_gp | 8.2 | overflow best 0.2974 last 0.6202 rows 297 | before-window best 0.5861, window best 0.2974 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-3884703 | ot_s81sl_leaf__t5 | 3_3_place_gp | 4.8 | overflow best 0.3015 last 0.4053 rows 350 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-4193264 | ot_s81sl_leaf__t59 | 3_3_place_gp | 0.7 | overflow best 0.5782 last 0.5782 rows 5 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | generate_abstract | 22.4 | last meaningful line 0.0 h ago (76/76 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-502470 | ot_s81sl_leaf__t69 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6091 last 0.6666 rows 15 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 4.9 | overflow best 0.2971 last 0.6042 rows 232 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-3329560 | serdes__t15 | 3_3_place_gp | 6.9 | overflow best 0.3844 last 0.4021 rows 105 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1880293 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 7.6 | last meaningful line 2.3 h ago (98/98 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2889873 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 7.1 | last meaningful line 4.0 h ago (83/83 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.4 | last meaningful line 0.0 h ago (110/110 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2231438 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 5.6 | last meaningful line 0.0 h ago (164/164 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 7.1 | last meaningful line 2.5 h ago (70/70 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 11.0 | last meaningful line 1.0 h ago (87/87 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 8.2 | LEC last write 0.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2022615-17364 | 2022615 | 3_5_place_dp | 7.6 | last meaningful line 0.1 h ago (83/83 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2715993-3742 | 2715993 | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-3955975 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.1982 last 0.1982 rows 40 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-4012339 | col_h10_r0_p4__t1 | 3_3_place_gp | 2.2 | overflow best 0.1991 last 0.1991 rows 38 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2461693 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (545/545 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | sdc_lint | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1918585 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 3.2 | last meaningful line 1.8 h ago (133/133 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | selrange | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_spn_wshim_rx-2608649 | hd_spn_wshim_rx | 5_3_fillcell | 2.9 | last meaningful line 0.0 h ago (47/47 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_st_n3_turn-1766901 | hd_st_n3_turn | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (337/364 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hgi_v8-2233000 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6359 last 0.7547 rows 15 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-306816 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.5 h ago (54/54 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (7842/7842 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (5621/5621 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2644962 | ot_s81sl_leaf__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (123/123 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7063/7063 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-802128 | ot_s81sl_leaf__t23 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7711/7712 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2609128 | ot_s81sl_leaf__t57 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (119/119 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-4124841 | ot_s81sl_leaf__t62 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (9344/9344 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t67-1995689 | ot_s81sl_leaf__t67 | 3_3_place_gp | 11.1 | overflow best 0.2092 last 0.2501 rows 1109 | before-window best 0.3141, window best 0.2092 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (396/396 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-2618996 | sle_ctl | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (93/93 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 5.7 | last meaningful line 0.3 h ago (7241/7241 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 6.1 | last meaningful line 0.3 h ago (9231/9231 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 3_3_place_gp | 0.8 | overflow best 0.5854 last 0.5854 rows 16 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1321225-11257 | 1321225 | route | 1.3 | last meaningful line 0.0 h ago (423/423 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1604732-3079 | 1604732 | 5_2_route | 1.2 | drt_violations best 133011 last 133011 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2536644-22929 | 2536644 | 3_5_place_dp | 0.2 | last meaningful line 0.1 h ago (71/71 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2539318-21371 | 2539318 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (305/305 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 2.9 | last meaningful line 0.2 h ago (290/291 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2847886-23941 | 2847886 | drv | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2922060-11790 | 2922060 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2939434-19602 | 2939434 | route | 0.1 | last meaningful line 0.0 h ago (168/168 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3034423-25125 | 3034423 | witness_parent | 0.0 | last meaningful line 0.0 h ago (62/62 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 6_report | 21.3 | last meaningful line 0.0 h ago (142/142 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3844800 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3811365 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 6 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3961228 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2993231 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 4.5 | last meaningful line 2.7 h ago (146/146 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 22.0 | drt_violations best 54750 last 54750 rows 1 | before-window best 54750, window best 54750 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kit-2869302 | kit | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-native59-3329889 | native59 | postcts_gate_FF | 20.4 | last meaningful line -0.0 h ago (32597/32597 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-2443772 | ot_s81_spine_h9r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-1783311 | ot_s81_spine_h9r2__t1 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-2899126 | ot_s81_spine_h9r2__t1 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (76/76 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (213/213 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 0.7 | overflow best 0.5906 last 0.5906 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-1003281 | ot_s81sl_leaf__t4 | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (253/253 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-2002863 | ot_s81sl_leaf__t47 | 3_3_place_gp | 2.3 | overflow best 0.3049 last 0.4694 rows 200 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.2 | overflow best 0.3146 last 0.5272 rows 108 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2101296 | ot_s81sl_leaf__t70 | 3_3_place_gp | 2.3 | overflow best 0.2992 last 0.653 rows 176 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_TT | 21.4 | last meaningful line 0.1 h ago (1882/1882 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 22.1 | last meaningful line 0.1 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 20.6 | repair_Remaining best 395776 last 395776 rows 117 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 10.7 | drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 21.6 | drt_violations best 45 last 45 rows 7 | before-window best 94373, window best 45 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_TT | 21.6 | last meaningful line 0.1 h ago (944/944 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 21.6 | last meaningful line 0.2 h ago (296/297 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_TT | 20.2 | last meaningful line 0.2 h ago (605/605 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 21.2 | drt_violations best 11117 last 11117 rows 2 | before-window best 67157, window best 11117 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 7.9 | last meaningful line 1.7 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | npkit-cbx_q10__cl94a12200_h-482542 | npkit-cbx_q10 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (1324/1367 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3088354-18130 | 3088354 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3250950-14111 | 3250950 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-381937-4664 | 381937 | - | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 3_3_place_gp | 1.0 | overflow best 0.1328 last 0.134 rows 10 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 12.2 | drt_violations best 8845 last 8845 rows 2 | before-window best 82628, window best 8845 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-2744397 | col_h10_r0_p1__t1 | 3_3_place_gp | 2.9 | overflow best 0.2884 last 0.29 rows 9 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3863/3863 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-952157 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 21 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 7 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r1__t1__cld01bb4ae-1377604 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 148 last 148 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1026685 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | abstract_exact | 11.4 | last meaningful line 0.1 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 3_4_place_resized | 4.6 | last meaningful line 1.5 h ago (306/306 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Eo-599323 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (4889/4889 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 2_4_floorplan_pdn | 0.6 | last meaningful line -0.0 h ago (54/54 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1343/1343 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 2_1_floorplan | 0.6 | repair_Viol best 8514 last 8514 rows 1187 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1343/1343 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-829889 | ot_s81sl_leaf__t25 | 3_3_place_gp | 0.6 | overflow best 0.6472 last 0.6565 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-1316055 | ot_s81sl_leaf__t40 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (207/207 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-4084375 | ot_s81sl_leaf__t69 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6091 last 0.667 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 2.4 | overflow best 0.3002 last 0.6171 rows 150 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (186/186 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (295/296 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_2_route | 5.5 | last meaningful line 0.1 h ago (272/273 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 8.9 | LEC last write 0.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1546049-24167 | 1546049 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (278/278 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (1217/1220 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2183135-19206 | 2183135 | rotation-route | 3.1 | last meaningful line 0.0 h ago (894/894 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 2.9 | last meaningful line 2.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3257904-31902 | 3257904 | 3_5_place_dp | 5.8 | last meaningful line 1.8 h ago (72/72 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-332794-29005 | 332794 | 3_3_place_gp | 5.5 | overflow best 0 last 0.2149 rows 294 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 5.8 | repair_Violations best 620 last 636 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-580789-17279 | 580789 | 3_3_place_gp | 5.4 | overflow best 0 last 0.4534 rows 185 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_116963_pg_95722 | so_116963_pg_95722 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_3335946_pg_34686 | so_3335946_pg_34686 | s2close.queue | 0.6 | last meaningful line 0.3 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_3375825_pg_68757 | so_3375825_pg_68757 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2068888 | col_h10_r0_p1__t1 | 3_3_place_gp | 2.1 | last meaningful line -0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2057585 | col_h10_r0_p1__t1 | 3_5_place_dp | 2.1 | last meaningful line -0.0 h ago (48/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1604149 | col_h10_r0_p4__t1 | 3_3_place_gp | 2.3 | overflow best 0.2682 last 0.2682 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2064817 | col_h10_r1__t1 | 3_5_place_dp | 2.1 | repair_Violations best 0 last 0 rows 27 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1274594 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3134906 | dsdv_slice_c1x_C__t3 | sdc_lint | 3.2 | last meaningful line 3.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 3.6 | last meaningful line 1.7 h ago (134/134 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 3.2 | last meaningful line 3.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (5036/5036 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (3883/3883 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (267/1271 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (6626/6626 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-630890 | kv3_pc | 3_3_place_gp | 4.3 | overflow best 0.1568 last 0.1568 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 3_3_place_gp | 5.9 | overflow best 0.2959 last 0.3983 rows 311 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 7.8 | last meaningful line 0.0 h ago (912/912 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4027797 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (188/188 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1695555 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (288/288 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-171417 | ot_s81sl_leaf__t10 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (194/194 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 4.6 | overflow best 0.3048 last 0.6434 rows 143 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 4.2 | overflow best 0.3082 last 0.5179 rows 111 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (10599/10599 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3512213 | ot_s81sl_leaf__t29 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (6786/6786 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-1671609 | ot_s81sl_leaf__t31 | 3_3_place_gp | 5.9 | overflow best 0.2085 last 0.2085 rows 194 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-2850065 | ot_s81sl_leaf__t38 | 3_3_place_gp | 7.4 | overflow best 0.3032 last 0.5178 rows 359 | before-window best 0.5646, window best 0.3032 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-464359 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.9 | overflow best 0.6434 last 0.6434 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.1 | last meaningful line 0.3 h ago (186/186 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (8665/8665 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1242715 | ot_s81sl_leaf__t52 | 3_3_place_gp | 4.1 | overflow best 0.3065 last 0.7562 rows 332 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 2.1 | overflow best 0.3155 last 0.5752 rows 39 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-1602905 | ot_s81sl_leaf__t69 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.2 h ago (1470/1470 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-4038838 | ot_s81sl_leaf__t69 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (224/224 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t7-1276132 | ot_s81sl_leaf__t7 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (201/201 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (50/50 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763726 | ot_s81sl_leaf__t74 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (165/165 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2920508 | ot_s81sl_leaf__t74 | abstract_exact | 7.3 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t9-2597945 | ot_s81sl_leaf__t9 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (193/193 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-phy__t1-2352749 | phy__t1 | abstract_exact | 7.6 | last meaningful line 0.1 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 4_1_cts | 1.8 | repair_Violations best 0 last 0 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-serdes__t16-3073154 | serdes__t16 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.0 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 5.5 | last meaningful line 0.2 h ago (281/282 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.5 | overflow best 0.2983 last 0.4733 rows 291 | before-window best 0.796, window best 0.2983 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_4_place_resized | 7.6 | last meaningful line 0.0 h ago (489/489 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 3.7 | overflow best 0.4089 last 0.4089 rows 34 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 6.6 | overflow best 0.2094 last 0.3296 rows 53 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1639557-11742 | 1639557 | 3_5_place_dp | 5.9 | last meaningful line 0.3 h ago (74/74 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1973969-25648 | 1973969 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-263144-28002 | 263144 | 5_2_route | 6.6 | drt_violations best 13 last 13 rows 1 | before-window best 13, window best 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_3 | 15.5 | last meaningful line 0.0 h ago (46/46 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 3_3_place_gp | 1.0 | overflow best 0.245 last 0.245 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t2-2326496 | serdes__t2 | 3_3_place_gp | 2.0 | overflow best 0.4248 last 0.4248 rows 84 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | eco2-base-484148 | eco2-base | s2close.queue | 5.5 | last meaningful line 1.1 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-2530017-8738 | 2530017 | route | 0.6 | last meaningful line 0.0 h ago (445/445 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
