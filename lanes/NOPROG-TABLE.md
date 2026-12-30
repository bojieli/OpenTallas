# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 23:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 125, 'NO-DATA': 15, 'KEEP': 8, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 88.9 | last meaningful line 29.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 12.7 | last meaningful line 12.5 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (DECK-CENSUS decides; ne |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-4121491 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3652522 | dsdv_slice_c1x_C__t3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3794917 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6761 last 0.6761 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3641343 | dsdv_slice_c1x_C__t5 | 2_1_floorplan | 0.5 | repair_Viol best 282 last 282 rows 312 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3547980 | dsdv_slice_c1x_C__t8 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-194422 | dsdv_slice_lepw_mus_C__t1 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-2750465 | ot_s81sl_leaf__t38 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2751179 | ot_s81sl_leaf__t42 | pregrt_ff_hold | 1.0 | repair_TNS best 442542 last 442542 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 3_3_place_gp | 1.0 | overflow best 0.1994 last 0.1994 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kve0_ff_4028164 | kve0_ff_4028164 | sta | 0.1 | last meaningful line 0.0 h ago (625/625 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-105514-7632 | 105514 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-107781-29009 | 107781 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | rr | 1.7 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 1.3 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-282328-27749 | 282328 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-286555-32580 | 286555 | clk | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-286556-28768 | 286556 | clk | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3629033-30838 | 3629033 | base | 0.5 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3641358-18180 | 3641358 | base | 0.5 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_in | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_in | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3888889-15945 | 3888889 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3899310-29061 | 3899310 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-4184921-25533 | 4184921 | base | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-56710-13818 | 56710 | base | 0.2 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg-1727341 | kv3_hg | 3_3_place_gp | 2.4 | overflow best 0.099 last 0.099 rows 52 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1__r889141819-2725878 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.3 h ago (588/588 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r88f4bfb40-2817898 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r8dffc461a-2817509 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2701761 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 3_2_place_iop | 2.3 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r838481cd7-2809791 | kv3_hg_v1p3__r838481cd7 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.0994 last 0.0994 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 2_4_floorplan_pdn | 2.0 | last meaningful line 0.3 h ago (588/588 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.1 last 0.1 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.0986 last 0.0986 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-2191438 | kv3_hg_v3 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.1 last 0.1 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.1965 last 0.1965 rows 51 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 18.7 | last meaningful line 4.8 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | m8w | 10.4 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 196.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1012401-30495 | 1012401 | rr | 0.2 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1015939-2239 | 1015939 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1074240-24249 | 1074240 | w | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1133628-29839 | 1133628 | add | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 1.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3814847-20478 | 3814847 | rr | 1.2 | last meaningful line 0.3 h ago (2795/2795 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3841053-32552 | 3841053 | rr | 1.2 | last meaningful line 0.5 h ago (545/545 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-587316-16676 | 587316 | rr | 0.5 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-694388-14174 | 694388 | add | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-697028-31880 | 697028 | add | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-749697-14259 | 749697 | apply | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-767571-7444 | 767571 | gds | 0.4 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-838767-8389 | 838767 | add | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-975465-21841 | 975465 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 1.3 | last meaningful line 0.3 h ago (2414/2414 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_3654679_short_2634c115f4 | so_3654679_short_2634c115f4 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 0.9 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2753097 | dsdv_slice_c1x_C__t4 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 2.2 | repair_Viol best 3846 last 3846 rows 490 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 195.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 1.0 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2446902-21830 | 2446902 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2508381-5010 | 2508381 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2528313-16228 | 2528313 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2537900-23609 | 2537900 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2579862-29551 | 2579862 | deck | 0.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2585220-22770 | 2585220 | base | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2589166-14900 | 2589166 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2631297-27381 | 2631297 | base | 0.2 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 3.7 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-2708785-24196 | 2708785 | cf | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2719463-25381 | 2719463 | base | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2774596-6114 | 2774596 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_new | 2.6 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 2.6 | last meaningful line 0.3 h ago (135/135 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_2480692_short_6a8a2440b6 | so_2480692_short_6a8a2440b6 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2588279_ff_29167 | so_2588279_ff_29167 | sta | 0.2 | last meaningful line 0.0 h ago (53380/53380 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2588279_tt_29167 | so_2588279_tt_29167 | sta | 0.2 | last meaningful line 0.0 h ago (1233/1233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2616908_pg_29865 | so_2616908_pg_29865 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2758288_ff_83790 | so_2758288_ff_83790 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2758288_tt_83790 | so_2758288_tt_83790 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | ir_new | 5.2 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | m8w | 8.0 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-432479 | dsdv_slice_c1x_C__t5 | 3_4_place_resized | 3.8 | repair_Remaining best 80251 last 80251 rows 720 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-3543235 | kv3_hg | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-181963 | kv3_hg_v1p5 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 6_report | 20.7 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-237366 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3435735-17913 | 3435735 | macros_only_1 | 2.0 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3436991-13014 | 3436991 | macros_only_1 | 2.0 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | pg_new | 5.6 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | postcts_gate_TT | 2.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3153977 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7997 last 0.8174 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.3751 last 0.7542 rows 144 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t31-2668342 | ot_s81sl_leaf__t31 | 3_3_place_gp | 0.6 | last meaningful line 0.3 h ago (108/108 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t46-1274544 | ot_s81sl_leaf__t46 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 1.3 | last meaningful line 0.0 h ago (1060/1060 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-746958-3-check_gaps | ot-rb-746958-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1862273-20007 | 1862273 | deck | 1.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2540532-8912 | 2540532 | deck | 0.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2859422-12192 | 2859422 | base | 0.5 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2865908-21694 | 2865908 | chk | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2983036-18040 | 2983036 | run | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2988191-1054 | 2988191 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3000079-24582 | 3000079 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3010852-646 | 3010852 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3070061-17625 | 3070061 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1255066 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 98.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy | kvfix_kv3_phy | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy-ot8 | kvfix_kv3_phy-ot8 | chk | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-3243353-0-digest | ot-rb-3243353-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2901952-886 | 2901952 | short | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2930290-6521 | 2930290 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3019224-6836 | 3019224 | dump_TT_max | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3020713-17879 | 3020713 | base | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3025928-26404 | 3025928 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3030879-23131 | 3030879 | dump_FF_min | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 1.9 | last meaningful line 0.2 h ago (1622/1622 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-1920263-10045 | 1920263 | base | 0.5 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1969734-20259 | 1969734 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2054103-29582 | 2054103 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2058574-22683 | 2058574 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2557253-5131 | 2557253 | pr | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 9.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 3.4 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 23.4 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1375/1375 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 196.4 |  | NO-DATA: no log found |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel3 | otc-3965982-22323 | 3965982 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-3732323 | s2eco-sle_su_l1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1075177-22123 | 1075177 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1129949-408 | 1129949 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-2530551 | s2eco-dp_col_h10_r1__t1 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv86f5e3b9-2761299-ins | s2eco-dp_col_h10_r1__t1 | drv | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv2f96c04f-2607411 | s2eco-dp_col_h9_r1__t1 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3029939-20816 | 3029939 | - | 0.0 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 8.6608e+06 last 8.6608e+06 rows 1190 | before-window best 1.01601e+07, window best 8.6608e+06 | PROGRESS: repair_TNS improved 14.8 % in window |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 30.5 | last meaningful line 2.3 h ago (149/150 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 36.6 | drt_violations best 813 last 5406 rows 34 | before-window best 818, window best 813 | PROGRESS: drt_violations: falling inside the active iteration (5406 -> 5211) |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 7.8 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 7.4 | last meaningful line 7.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 7.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 7.0 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
