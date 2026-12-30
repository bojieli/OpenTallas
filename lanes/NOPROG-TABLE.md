# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 124, 'NO-DATA': 14, 'KEEP': 5, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 88.7 | last meaningful line 29.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 12.5 | last meaningful line 12.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (DECK-CENSUS decides; ne |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3652522 | dsdv_slice_c1x_C__t3 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3794917 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8201 last 0.8201 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3641343 | dsdv_slice_c1x_C__t5 | selrange | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3547980 | dsdv_slice_c1x_C__t8 | synth_odb_v | 0.3 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 8.82426e+06 last 8.82426e+06 rows 1075 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-2750465 | ot_s81sl_leaf__t38 | 3_3_place_gp | 0.7 | overflow best 0.5627 last 0.5627 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 3_3_place_gp | 0.5 | overflow best 0.4242 last 0.4551 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | kve0_tt_4028164 | kve0_tt_4028164 | sta | 0.0 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | rr | 1.5 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 1.0 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3629033-30838 | 3629033 | base | 0.3 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3641358-18180 | 3641358 | base | 0.3 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3804493-32262 | 3804493 | p_in | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3821499-3362 | 3821499 | p_in | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3888889-15945 | 3888889 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3899310-29061 | 3899310 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4075671-12915 | 4075671 | prep291 | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_3400523_short_c48098f62d | so_3400523_short_c48098f62d | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3446744_short_bd15ff616c | so_3446744_short_bd15ff616c | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3524009_short_7817baefdf | so_3524009_short_7817baefdf | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3542242_short_c43c2b4bd1 | so_3542242_short_c43c2b4bd1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3741103_pg_35376 | so_3741103_pg_35376 | pg_check | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg-1727341 | kv3_hg | 3_3_place_gp | 2.1 | overflow best 0.099 last 0.099 rows 52 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1__r889141819-2725878 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (588/588 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r88f4bfb40-2817898 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (585/585 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r8dffc461a-2817509 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (585/585 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2701761 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.2 h ago (585/585 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 3_1_place_gp_skip_io | 2.0 | overflow best 0.0996 last 0.0996 rows 45 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r838481cd7-2809791 | kv3_hg_v1p3__r838481cd7 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (585/585 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.2306 last 0.2306 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.2 h ago (588/588 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.3223 last 0.3223 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.218 last 0.218 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-2191438 | kv3_hg_v3 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.3441 last 0.3441 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.1965 last 0.1965 rows 51 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 18.4 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | m8w | 10.2 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 196.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-27129-11770 | 27129 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 1.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3814847-20478 | 3814847 | rr | 0.9 | last meaningful line 0.2 h ago (2795/2795 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3841053-32552 | 3841053 | rr | 0.9 | last meaningful line 0.2 h ago (545/545 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-587316-16676 | 587316 | rr | 0.3 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-625509-15655 | 625509 | deck | 0.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-644222-29764 | 644222 | rr | 0.2 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-694388-14174 | 694388 | add | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-697028-31880 | 697028 | add | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-737259-2647 | 737259 | w | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-749697-14259 | 749697 | apply | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-767571-7444 | 767571 | w | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-838767-8389 | 838767 | add | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 1.0 | last meaningful line 0.1 h ago (2414/2414 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_3654679_pg_5814 | so_3654679_pg_5814 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3677984_short_509c13959f | so_3677984_short_509c13959f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2069526 | dsdv_slice_c1x_C__t4 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2314254 | dsdv_slice_c1x_C__t4 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (518/518 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 195.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 0.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1852612-9499 | 1852612 | clk | 0.6 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2278680-13986 | 2278680 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2310060-3175 | 2310060 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2336940-32157 | 2336940 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2376593-10209 | 2376593 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2446902-21830 | 2446902 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2473209-13106 | 2473209 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2475490-21601 | 2475490 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2508381-5010 | 2508381 | base | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2528313-16228 | 2528313 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2533261-1846 | 2533261 | add | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2537900-23609 | 2537900 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_plant | 2.4 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_new | 2.3 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_2221947_short_4750ab266d | so_2221947_short_4750ab266d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2260829_short_570a8a26d6 | so_2260829_short_570a8a26d6 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2368773_short_4ed2203f9e | so_2368773_short_4ed2203f9e | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2480692_ff_35381 | so_2480692_ff_35381 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2480692_tt_35381 | so_2480692_tt_35381 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | pg_new | 5.0 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | m8w | 7.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-432479 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.6 | overflow best 0.1835 last 0.1991 rows 267 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-3543235 | kv3_hg | 3_3_place_gp | 1.7 | overflow best 0.2018 last 0.2454 rows 48 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-181963 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.8676 last 0.8676 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v3-3915408 | kv3_hg_v3 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 6_report | 20.4 | last meaningful line 0.3 h ago (195/195 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-237366 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3435735-17913 | 3435735 | macros_only_1 | 1.8 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3436991-13014 | 3436991 | macros_only_1 | 1.8 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_in | 5.4 | last meaningful line 1.7 h ago (897/897 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | postcts_gate_TT | 2.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-2524992 | dsdv_slice_lepe_mu_C__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t31-2668342 | ot_s81sl_leaf__t31 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t46-1274544 | ot_s81sl_leaf__t46 | 3_3_place_gp | 1.1 | overflow best 0.338 last 0.3732 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t47-1280098 | ot_s81sl_leaf__t47 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 1.1 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-746958-0-check | ot-rb-746958-0-check | check | 1.4 | last meaningful line 0.1 h ago (118766/118766 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-1862273-20007 | 1862273 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2540532-8912 | 2540532 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2798796-22004 | 2798796 | run | 0.3 | last meaningful line 0.3 h ago (20/20 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2859422-12192 | 2859422 | base | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2865908-21694 | 2865908 | chk | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2964841-19147 | 2964841 | chk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2983036-18040 | 2983036 | run | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2988191-1054 | 2988191 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3000079-24582 | 3000079 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3010852-646 | 3010852 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3070061-17625 | 3070061 | base | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2358427 | ot_s81sl_leaf__t14 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1138/1138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2350017 | ot_s81sl_leaf__t28 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1072/1072 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2039414 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.3 | overflow best 0.5958 last 0.5958 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2443270 | ot_s81sl_leaf__t73 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1036/1036 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1255066 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 0.7 | last meaningful line 0.3 h ago (100/100 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 97.8 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy | kvfix_kv3_phy | rr | 0.1 | last meaningful line 0.1 h ago (11/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | kvfix_kv3_phy-ot8 | kvfix_kv3_phy-ot8 | rr | 0.3 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 1.4 | last meaningful line 0.2 h ago (1616/1616 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_3243353_ff_71321 | so_3243353_ff_71321 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3243353_tt_71321 | so_3243353_tt_71321 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1920263-10045 | 1920263 | base | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1969734-20259 | 1969734 | base | 0.2 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2054103-29582 | 2054103 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2058574-22683 | 2058574 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2216150-10998 | 2216150 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 9.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 3.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 23.2 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3635400 | svc_hi_dsdv_svc_rs__t6 | net_load | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 196.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-3732323-ins | s2eco-sle_su_l1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2504912-16223 | 2504912 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-2530551-ins | s2eco-dp_col_h10_r1__t1 | adopt_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-router-drt1231-pv61 | router-drt1231-pv61 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2751179 | ot_s81sl_leaf__t42 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-431221 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 3.6 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 30.2 | last meaningful line 2.0 h ago (149/150 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 36.4 | drt_violations best 813 last 5406 rows 34 | before-window best 818, window best 813 | PROGRESS: drt_violations: falling inside the active iteration (5406 -> 5211) |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 7.5 | last meaningful line 7.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 7.2 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 6.7 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
