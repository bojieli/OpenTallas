# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 22:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 136, 'NO-DATA': 14, 'KEEP': 3, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 88.4 | last meaningful line 29.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 12.2 | last meaningful line 12.0 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (DECK-CENSUS decides; ne |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2342790 | dsdv_slice_c1x_C__t3 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3547980 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 8.97379e+06 last 8.97379e+06 rows 951 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-2625229 | dsdv_slice_lepw_mus_C__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t38-2750465 | ot_s81sl_leaf__t38 | 3_3_place_gp | 0.5 | overflow best 0.3011 last 0.5645 rows 55 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2751179 | ot_s81sl_leaf__t42 | 3_5_place_dp | 0.5 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-2711240 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.5 | overflow best 0.3088 last 0.3088 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t58-3212426 | ot_s81sl_leaf__t58 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | rr | 1.2 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 0.8 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3629032-8202 | 3629032 | clk | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3629033-30838 | 3629033 | clk | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3641357-7515 | 3641357 | base | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3641358-18180 | 3641358 | base | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_3132371_short_ff32ff4c92 | so_3132371_short_ff32ff4c92 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3132914_short_c7d0ac34f7 | so_3132914_short_c7d0ac34f7 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3400523_ff_43191 | so_3400523_ff_43191 | sta | 0.1 | last meaningful line 0.0 h ago (42316/42316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3400523_tt_43191 | so_3400523_tt_43191 | sta | 0.1 | last meaningful line -0.0 h ago (42412/42412 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3446744_ff_68947 | so_3446744_ff_68947 | sta | 0.1 | last meaningful line 0.0 h ago (1149/1149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3446744_tt_68947 | so_3446744_tt_68947 | sta | 0.1 | last meaningful line 0.0 h ago (1236/1236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3524009_ff_3421 | so_3524009_ff_3421 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3524009_tt_3421 | so_3524009_tt_3421 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3542242_ff_79803 | so_3542242_ff_79803 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3542242_tt_79803 | so_3542242_tt_79803 | sta | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg-1727341 | kv3_hg | 3_3_place_gp | 1.9 | overflow best 0.2172 last 0.2597 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1__r889141819-2725878 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (584/584 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r88f4bfb40-2817898 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (579/579 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r8dffc461a-2817509 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (578/578 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2701761 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (581/581 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 3_1_place_gp_skip_io | 1.8 | overflow best 0.1284 last 0.1284 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r838481cd7-2809791 | kv3_hg_v1p3__r838481cd7 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (580/580 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.9238 last 0.9238 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (585/585 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9143 last 0.9143 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-2191438 | kv3_hg_v3 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.3107 last 0.3107 rows 44 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 18.2 | last meaningful line 4.3 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | m8w | 9.9 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 195.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-135064-1735 | 135064 | deck | 3.0 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-184304-32386 | 184304 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-233182-10069 | 233182 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-27129-11770 | 27129 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3814847-20478 | 3814847 | rr | 0.7 | last meaningful line 0.0 h ago (925/925 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3841053-32552 | 3841053 | rr | 0.7 | last meaningful line 0.1 h ago (545/545 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-497403-22291 | 497403 | core | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-499726-21855 | 499726 | dump_FF_min | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-499727-18646 | 499727 | dump_FF_min | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-51156-18239 | 51156 | rr | 0.4 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-581276-32381 | 581276 | cf | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-587316-16676 | 587316 | rr | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-588354-18187 | 588354 | cf | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 0.8 | last meaningful line 0.0 h ago (2333/2333 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1817567 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7262 last 0.7262 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2069526 | dsdv_slice_c1x_C__t4 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (433/433 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t29-4103574 | ot_s81sl_leaf__t29 | pregrt_ff_hold | 1.7 | repair_TNS best 105089 last 105089 rows 1100 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (615/615 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 195.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1518887-17648 | 1518887 | clk | 0.6 | last meaningful line 0.0 h ago (942/942 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 0.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1852612-9499 | 1852612 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1972983-13164 | 1972983 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1975552-11930 | 1975552 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1985096-1905 | 1985096 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1995009-19975 | 1995009 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1997004-24785 | 1997004 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2001139-26047 | 2001139 | shorts | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2009645-9244 | 2009645 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2014804-26727 | 2014804 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2021541-25878 | 2021541 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2024612-335 | 2024612 | shorts | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2156836-27623 | 2156836 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2186273-16782 | 2186273 | shorts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2249791-14193 | 2249791 | apply | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2253558-19574 | 2253558 | obs | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2278680-13986 | 2278680 | shorts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2279356-27885 | 2279356 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2285662-23027 | 2285662 | pads | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2291827-7483 | 2291827 | vc | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | chk_new | 2.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | chk_in | 2.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2063455_short_c075babafa | so_2063455_short_c075babafa | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2128299_pg_56105 | so_2128299_pg_56105 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2221947_ff_10384 | so_2221947_ff_10384 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2221947_tt_10384 | so_2221947_tt_10384 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2260829_ff_4350 | so_2260829_ff_4350 | sta | 0.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2260829_tt_4350 | so_2260829_tt_4350 | sta | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | pg_new | 4.7 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | m8w | 7.5 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-432479 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.3 | overflow best 0.4434 last 0.9366 rows 176 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-3543235 | kv3_hg | 3_3_place_gp | 1.5 | overflow best 0.2172 last 0.2172 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-181963 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-3915408 | kv3_hg_v3 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 6_report | 20.2 | last meaningful line 0.1 h ago (195/195 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-237366 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.9 | last meaningful line 0.5 h ago (113/113 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2744146 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (51455/51455 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | ot-rb-2928070-1-check_digest | ot-rb-2928070-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3435735-17913 | 3435735 | macros_only_1 | 1.5 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3436991-13014 | 3436991 | macros_only_1 | 1.5 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | pedantic_beaver | pedantic_beaver | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1729523_pg_39475 | so_1729523_pg_39475 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_in | 5.1 | last meaningful line 1.5 h ago (897/897 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (3080/3134 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-2524992 | dsdv_slice_lepe_mu_C__t1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (103/103 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2724404 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t31-2668342 | ot_s81sl_leaf__t31 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1078/1078 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t46-1274544 | ot_s81sl_leaf__t46 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t47-1280098 | ot_s81sl_leaf__t47 | 3_3_place_gp | 0.9 | overflow best 0.5616 last 0.5616 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 0.8 | last meaningful line 0.0 h ago (402/402 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-746958-0-check | ot-rb-746958-0-check | check | 1.2 | last meaningful line 0.1 h ago (118762/118762 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1862273-20007 | 1862273 | deck | 0.6 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2540532-8912 | 2540532 | top | 0.2 | last meaningful line 0.2 h ago (13/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2716181-3953 | 2716181 | patch | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2798796-22004 | 2798796 | run | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2829736-21362 | 2829736 | dump_FF_min | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2422159_short_f17e610461 | so_2422159_short_f17e610461 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2422792_short_ba18037fb9 | so_2422792_short_ba18037fb9 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2460796_short_705ab55898 | so_2460796_short_705ab55898 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2537757_short_5cc4e0df2b | so_2537757_short_5cc4e0df2b | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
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
| intel2 | otc-1835957-20001 | 1835957 | dump_FF_min | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1835958-30385 | 1835958 | dump_FF_min | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 8.7 |  | NO-DATA: no log found |  |
| intel2 | so_1229055_short_81c3c653fc | so_1229055_short_81c3c653fc | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_1322867_short_6b7ea6d39a | so_1322867_short_6b7ea6d39a | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_1339067_short_cf7e74ebb6 | so_1339067_short_cf7e74ebb6 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.9 | last meaningful line 0.2 h ago (121/121 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 22.9 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-1510997 | svc_hi_dsdv_svc_rs__t6 | net_load | 1.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 195.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 5.5 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | so_3353101_ff_5984 | so_3353101_ff_5984 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | so_3353101_tt_5984 | so_3353101_tt_5984 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-router-drt1231-pv61 | router-drt1231-pv61 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-431221 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 3.3 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 30.0 | last meaningful line 1.8 h ago (149/150 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 36.1 | drt_violations best 813 last 5406 rows 34 | before-window best 820, window best 813 | PROGRESS: drt_violations: falling inside the active iteration (5406 -> 5211) |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 7.3 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 6.9 | last meaningful line 6.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 6.5 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 6.5 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
