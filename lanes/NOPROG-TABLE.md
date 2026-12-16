# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 1, 'YOUNG': 86, 'NO-DATA': 20, 'KEEP': 27, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 30.5 | overflow best 0.217 last 0.469 rows 5424 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 30.6 | overflow best 0.2268 last 0.5031 rows 4071 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 47.6 | last meaningful line 21.5 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 18.1 | last meaningful line 18.0 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_1_grt | 5.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-coll_core-3309110 | coll_core | 3_3_place_gp | 1.2 | overflow best 0.0998 last 0.0998 rows 46 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.8 | last meaningful line 0.3 h ago (10213/10213 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.8 | last meaningful line 0.5 h ago (341/343 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.8 | last meaningful line 2.0 h ago (340/1347 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-3884137 | kv3_hg_v3 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 5_2_route | 5.3 | drt_violations best 50682 last 50682 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 5_2_route | 5.6 | last meaningful line 0.3 h ago (364/365 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-4113433 | kv3_pv_v1 | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (278/1283 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-3992816 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-4041018 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3982717 | kv3_pv_v4n | 3_3_place_gp | 3.7 | overflow best 0.0987 last 0.0987 rows 43 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-412554 | kv3_pv_v4n | 3_3_place_gp | 2.0 | overflow best 0.099 last 0.099 rows 43 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-599287 | kv3_pv_v4n | 3_3_place_gp | 2.0 | overflow best 0.2502 last 0.2502 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2443460 | kv3_pv_v4ne | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3992465 | kv3_pv_v4ne | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3995977 | kv3_pv_v4ne | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (282/1287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3893290 | kv3_pv_v5 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6013 last 0.6013 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-425785 | ot_s81sl_leaf__t29 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 5.4 | drt_violations best 48778 last 48778 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | abstract_exact | 5.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3967169 | ot_s81sl_leaf__t7 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-4052206 | ot_s81sl_leaf__t7 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-2096017 | sle_ctl | 3_5_place_dp | 2.5 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 5.5 | drt_violations best 228151 last 228151 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3108707 | sle_su_c | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v2__cl9f076a5c-689408 | slw_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.5299 last 0.5401 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-1726272 | slw_su_c | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.8 | overflow best 0.2579 last 0.2579 rows 40 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 3.5 | last meaningful line 1.0 h ago (76/76 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 3_3_place_gp | 3.3 | overflow best 0.1986 last 0.1986 rows 44 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 3_3_place_gp | 3.2 | overflow best 0.5753 last 0.5753 rows 32 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-763922-10808 | 763922 | abstract_exact | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 5.8 | last meaningful line 0.1 h ago (413/413 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 5.8 | drt_violations best 22857 last 22857 rows 4 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-3672072 | ot_s81sl_leaf__t38 | 3_3_place_gp | 3.3 | overflow best 0.2983 last 0.4757 rows 957 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 5.7 | last meaningful line 1.3 h ago (1485/2490 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.8 | last meaningful line 1.0 h ago (101/101 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-1863803 | s2eco-dp_hd_lep0N_w | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1986212_short_bec3c91afb | so_1986212_short_bec3c91afb | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 5.6 | last meaningful line 5.5 h ago (5/5 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1126527 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.87 last 0.8763 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1585015 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 1.9 | last meaningful line 0.5 h ago (83/83 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3818286 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.1 | last meaningful line 0.8 h ago (342/1347 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1844831 | kv3_pc | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 5_2_route | 5.3 | drt_violations best 111922 last 111922 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3291177 | ot_s81sl_leaf__t72 | 3_3_place_gp | 1.0 | overflow best 0.3308 last 0.3308 rows 34 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-2964559 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.2 | overflow best 0.3126 last 0.4069 rows 84 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 0.9 | overflow best 0.3296 last 0.3296 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-1368657 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.0 | last meaningful line 0.0 h ago (802/802 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.1 | repair_Viol best 4035 last 4035 rows 1124 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 1.0 | repair_Viol best 4116 last 4116 rows 628 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.9 | repair_Viol best 4037 last 4037 rows 787 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 2_3_floorplan_tapcell | 1.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (76/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.7 | last meaningful line 0.0 h ago (1235/1235 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | s2close.queue | 5.3 | last meaningful line 0.9 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 5_1_grt | 5.9 | last meaningful line 3.0 h ago (1485/2491 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__cla2a78701-4056691 | slw_su_l1 | 5_2_route | 1.5 | drt_violations best 76304 last 76304 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.6 | last meaningful line 2.0 h ago (72/72 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.8 | last meaningful line 2.3 h ago (88/88 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | ot-rb-1145821-0-digest | ot-rb-1145821-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 5.6 | last meaningful line 5.5 h ago (6/6 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_coll_ft__cla4a25d77-1548373 | s2eco-dp_coll_ft | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-1061228 | s2eco-dp_kv3_pv | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-364002 | s2eco-dp_kv3_pv_v4 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-236289 | s2eco-dp_kv3_pv_v5e | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2846804_pg_9685 | so_2846804_pg_9685 | pg_check | 1.5 | last meaningful line 1.0 h ago (36/36 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.7 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 5.7 | drt_violations best 209777 last 209777 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 5.7 | drt_violations best 237350 last 237350 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 3_4_place_resized | 4.7 | last meaningful line 0.3 h ago (625/625 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | abstract_exact | 6.7 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 6.0 | last meaningful line 0.3 h ago (1516/1517 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 5.5 | drt_violations best 231275 last 231275 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.2 | last meaningful line 3.8 h ago (100/100 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.3 h ago (101/101 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2001997-15121 | 2001997 | abstract_exact | 0.7 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4189482-26739 | 4189482 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (18/18 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-663250 | s2eco-dp_sle_fw_v3 | route | 1.6 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-2192370 | s2eco-dp_sle_stm_v2 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-802298 | s2eco-dp_slw_sc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-2606773 | s2eco-dp_slw_stm_v1 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2232105_ff_74879 | so_2232105_ff_74879 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (2298/2298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_2232105_tt_74879 | so_2232105_tt_74879 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (2298/2298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2193229-25839 | 2193229 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (11/11 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 5.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | relaxed_sammet | relaxed_sammet | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | pensive_heisenberg | pensive_heisenberg | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1288059 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-815765 | col_h9_r1__t1 | 5_2_route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-952822 | col_h9_r2__t1 | 5_2_route | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1288615 | col_h9_r2__t1 | 5_2_route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1288747 | col_h9_r2__t1 | 5_2_route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | heuristic_moser | heuristic_moser | col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1915301-27967 | 1915301 | merged_2 | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | deck_pin | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | shorts | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3756770-30887 | 3756770 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
