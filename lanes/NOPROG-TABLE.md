# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 70, 'NO-DATA': 25, 'KEEP': 25, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 27.0 | overflow best 0.217 last 0.4619 rows 5121 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 27.1 | overflow best 0.2268 last 0.4138 rows 3824 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 44.1 | last meaningful line 21.3 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.3 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 14.6 | last meaningful line 14.5 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-135271 | dsdv_slice_lepw_mus_C__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 3_3_place_gp | 1.7 | overflow best 0.3367 last 0.3367 rows 28 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.1 h ago (560/560 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | port_bind | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_hg_v3-3884137 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (4269/4269 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-3410120 | kv3_pv_v1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1868 last 0.1868 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2964453 | kv3_pv_v2ne | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (319/329 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 4_1_cts | 2.2 | last meaningful line 0.5 h ago (74/74 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3982717 | kv3_pv_v4n | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2886297 | kv3_pv_v4ne | 3_3_place_gp | 0.9 | overflow best 0.2052 last 0.233 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 1.9 | last meaningful line 0.1 h ago (311/312 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | 5_2_route | 2.1 | drt_violations best 26080 last 26080 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 2.0 | last meaningful line 0.1 h ago (316/317 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (352/352 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 2.3 | last meaningful line 0.2 h ago (119/120 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3800554_short_a602936728 | so_3800554_short_a602936728 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (7299/7299 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 2.3 | last meaningful line 0.3 h ago (408/409 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 2.2 | overflow best 0.6145 last 0.6145 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1560256-24660 | 1560256 | drt | 2.1 | last meaningful line 0.1 h ago (974/974 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1583937-275 | 1583937 | drt | 2.0 | last meaningful line 0.0 h ago (1045/1045 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-1595075-13140 | 1595075 | drt | 2.0 | last meaningful line 0.0 h ago (1029/1029 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-1615166-10308 | 1615166 | drt | 2.0 | last meaningful line 0.1 h ago (823/823 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-1638310-26834 | 1638310 | drt | 2.0 | last meaningful line 0.0 h ago (960/960 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-1741433-14535 | 1741433 | drt | 1.9 | last meaningful line 0.2 h ago (1014/1014 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1816487-11025 | 1816487 | drt | 1.8 | last meaningful line 0.2 h ago (701/701 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1913269-25695 | 1913269 | drt | 1.7 | last meaningful line 0.2 h ago (1015/1015 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-2562593 | s2eco-dp_hd_lep0N_w | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | s81bksel_pinfix | s81bksel_pinfix | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (6759/6759 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2594864-24082 | 2594864 | tcl_trim | 0.3 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2660008-26134 | 2660008 | crop | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | vibrant_hopper | vibrant_hopper | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v1e-2283086 | kv3_pv_v1e | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (275/1282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-366708 | kv3_pv_v3e | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.0 h ago (895/895 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (315/316 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3326431 | ot_s81sl_leaf__t5 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (12359/12359 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.6541 last 0.6541 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2357425 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.6733 last 0.6733 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-261808-21350 | 261808 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-364471-29291 | 364471 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_serdes__t1__clfe1f0815-897200 | s2eco-dp_serdes__t1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.2 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (288/289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.1 h ago (500/500 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 3.2 | drt_violations best 8895 last 8895 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 2.0 | last meaningful line 0.1 h ago (311/312 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.3 h ago (100/100 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-4103492-0-digest | ot-rb-4103492-0-digest | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1780812 | s2wide_1780812 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781044 | s2wide_1781044 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781712 | s2wide_1781712 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_2457572 | s2wide_2457572 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2036491_pg_75785 | so_2036491_pg_75785 | s2close.queue | 1.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | so_370726_ff_38377 | so_370726_ff_38377 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (1683/1683 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_370726_tt_38377 | so_370726_tt_38377 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (1683/1683 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_930042_ff_52246 | so_930042_ff_52246 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_930042_tt_52246 | so_930042_tt_52246 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_931159_ff_32851 | so_931159_ff_32851 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_931159_tt_32851 | so_931159_tt_32851 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_931578_ff_97487 | so_931578_ff_97487 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2196/2196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_931578_tt_97487 | so_931578_tt_97487 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2196/2196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_942569_ff_2693 | so_942569_ff_2693 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_942569_tt_2693 | so_942569_tt_2693 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-374887-14507 | 374887 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-540171-289 | 540171 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-546040-10652 | 546040 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-577444-20763 | 577444 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-1321237 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t3-3072343 | s2eco-dp_serdes__t3 | - | 3.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-204403-7979 | 204403 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3124193-1381 | 3124193 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1985884-24507 | 1985884 | macros_only_30 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | macros_only_3 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1997060-3341 | 1997060 | macros_only_26 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2002905-27480 | 2002905 | macros_only_32 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2004969-21995 | 2004969 | macros_only_35 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | macros_only_20 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | macros_only_26 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | macros_only_3 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2029338-16327 | 2029338 | macros_only_26 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2031973-24096 | 2031973 | macros_only_26 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | macros_only_3 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | macros_only_3 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | macros_only_26 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | macros_only_3 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | deck_pin | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | macros_only_20 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | deck_pin | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | klegacy-ot_s81sl_xrt1_rfjtall-2012239 | ot_s81sl_xrt1_rfjtall | 5_1_grt | 1.6 | repair_TNS best 0 last 0 rows 88 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 18.0 | last meaningful line 9.5 h ago (1306/2323 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
