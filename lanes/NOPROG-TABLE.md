# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 20:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 67, 'NO-DATA': 30, 'KEEP': 42, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 25.7 | overflow best 0.217 last 0.4784 rows 4911 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 25.8 | overflow best 0.2268 last 0.4214 rows 3696 | before-window best 0.2268, window best 0.3752 | NO-PROGRESS: overflow best 0.3752 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 42.8 | last meaningful line 21.3 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.3 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 50.3 | last meaningful line 20.1 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 13.4 | last meaningful line 13.3 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_1_grt | 0.9 | grt rounds 2 overflow 5:11814 -> 10:7273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | macro_ride | 1.0 | last meaningful line 0.2 h ago (666/666 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (550/550 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.75 last 0.75 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 3_3_place_gp | 1.0 | overflow best 0.2006 last 0.2006 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (319/1341 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-rs__t3-3511010 | rs__t3 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (303/1314 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1671962-23463 | 1671962 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 1.0 | last meaningful line 0.1 h ago (95/96 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_1402761_short_fb1910d630 | so_1402761_short_fb1910d630 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1607931_short_b292c0e790 | so_1607931_short_b292c0e790 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_1926294_short_2bb0d3530d | so_1926294_short_2bb0d3530d | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1362035 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (53/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 0.8 | last meaningful line 0.2 h ago (394/395 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-909279 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.1 | overflow best 0.1948 last 0.1948 rows 185 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | klegacy-ot_s81sl_xrt1_rfjtall-2012239 | ot_s81sl_xrt1_rfjtall | 1_synth | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1518492-2357 | 1518492 | drt | 0.6 | last meaningful line 0.2 h ago (536/536 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1543715-6365 | 1543715 | drt | 0.6 | last meaningful line 0.1 h ago (580/580 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1560256-24660 | 1560256 | drt | 0.6 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1564752-27298 | 1564752 | drt | 0.6 | last meaningful line 0.1 h ago (527/527 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1583937-275 | 1583937 | drt | 0.5 | last meaningful line 0.0 h ago (517/517 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1589510-2551 | 1589510 | drt | 0.5 | last meaningful line 0.1 h ago (521/521 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1595075-13140 | 1595075 | drt | 0.5 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1606961-4913 | 1606961 | drt | 0.5 | last meaningful line 0.1 h ago (531/531 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1615166-10308 | 1615166 | drt | 0.5 | last meaningful line 0.0 h ago (691/691 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1631480-9994 | 1631480 | drt | 0.5 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1638310-26834 | 1638310 | drt | 0.5 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1669129-17345 | 1669129 | drt | 0.5 | last meaningful line 0.1 h ago (637/637 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1741433-14535 | 1741433 | drt | 0.4 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1794960-13572 | 1794960 | drt | 0.3 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1816487-11025 | 1816487 | drt | 0.3 | last meaningful line 0.0 h ago (372/372 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1860638-394 | 1860638 | drt | 0.3 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1913269-25695 | 1913269 | drt | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1774259_ff_50994 | so_1774259_ff_50994 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1774259_tt_50994 | so_1774259_tt_50994 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 3_3_place_gp | 0.6 | overflow best 0.3091 last 0.3091 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1e-1430941 | kv3_pv_v1e | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-165072 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.0 h ago (809/809 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 3_3_place_gp | 1.1 | overflow best 0.4615 last 0.4615 rows 34 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-286445-15644 | 286445 | drt | 0.3 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-344808-8488 | 344808 | drt | 0.2 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-452704-29674 | 452704 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-546094-31136 | 546094 | drt | 0.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-644471-1907 | 644471 | drt | 0.2 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_serdes__t1__clfe1f0815-897200 | s2eco-dp_serdes__t1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_2557618_ff_15606 | so_2557618_ff_15606 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2557618_tt_15606 | so_2557618_tt_15606 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_398747_ff_1073 | so_398747_ff_1073 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | so_398747_tt_1073 | so_398747_tt_1073 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | so_4059436_ff_37448 | so_4059436_ff_37448 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_4059436_tt_37448 | so_4059436_tt_37448 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_469713_ff_35276 | so_469713_ff_35276 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_469713_tt_35276 | so_469713_tt_35276 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 1.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-2146075 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.4 | overflow best 0.6543 last 0.6543 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 2.0 | drt_violations best 66958 last 66958 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-4050066 | rs__t6 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (511/511 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | overflow best 0.4741 last 0.4741 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (690/690 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-2472458-0-digest | ot-rb-2472458-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1780983_ff_79180 | so_1780983_ff_79180 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1780983_tt_79180 | so_1780983_tt_79180 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1781444_ff_51210 | so_1781444_ff_51210 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1781444_tt_51210 | so_1781444_tt_51210 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1781961_ff_3662 | so_1781961_ff_3662 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1781961_tt_3662 | so_1781961_tt_3662 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1783682_ff_14901 | so_1783682_ff_14901 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1783682_tt_14901 | so_1783682_tt_14901 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_2036491_pg_75785 | so_2036491_pg_75785 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2192557_short_a680015b3b | so_2192557_short_a680015b3b | s2close.queue | 0.3 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_2457606_ff_44658 | so_2457606_ff_44658 | sta | 0.2 | last meaningful line 0.0 h ago (1650/1650 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2457606_tt_44658 | so_2457606_tt_44658 | sta | 0.2 | last meaningful line 0.0 h ago (1652/1652 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2472620_ff_65521 | so_2472620_ff_65521 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1650/1650 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2472620_tt_65521 | so_2472620_tt_65521 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1650/1650 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2696616_short_a3f5cc6b8c | so_2696616_short_a3f5cc6b8c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_736900_short_3ed232ce45 | so_736900_short_3ed232ce45 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-1321237 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t3-3072343 | s2eco-dp_serdes__t3 | - | 2.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1001020-210 | 1001020 | parent_only.clip | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1112448-21317 | 1112448 | merged.clip | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1137187-17075 | 1137187 | parent_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1170803-24400 | 1170803 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1191581-2330 | 1191581 | parent_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1217787-9382 | 1217787 | merged.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1230137-4068 | 1230137 | merged.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1255881-21388 | 1255881 | merged.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1265867-9692 | 1265867 | merged.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1331624-29633 | 1331624 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1339243-24320 | 1339243 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-721042-6067 | 721042 | macros_only.clip | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-757229-1160 | 757229 | macros_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-821941-20365 | 821941 | parent_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-854837-31304 | 854837 | macros_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-909628-2922 | 909628 | macros_only.clip | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-959550-13160 | 959550 | macros_only.clip | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-971465-16638 | 971465 | macros_only.clip | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3857810_short_83bc475c5f | so_3857810_short_83bc475c5f | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1985884-24507 | 1985884 | macros_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | parent_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1997060-3341 | 1997060 | macros_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2002905-27480 | 2002905 | parent_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2004969-21995 | 2004969 | parent_only.clip | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | parent_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2029338-16327 | 2029338 | parent_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2031973-24096 | 2031973 | parent_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | deck_pin | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 16.7 | last meaningful line 8.2 h ago (1306/2323 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_1_grt | 0.8 | grt_overflow best 0 last 98 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
