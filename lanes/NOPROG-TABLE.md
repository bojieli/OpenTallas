# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 79, 'NO-DATA': 22, 'KEEP': 18, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 31.0 | overflow best 0.217 last 0.4429 rows 5479 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 31.1 | overflow best 0.2268 last 0.448 rows 4117 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 6.3 | drt_violations best 19954 last 19954 rows 6 | before-window best 132994, window best 19954 | R5 iteration 5 report: 1991 | DRT-BOX-STALL: iteration 5 report: 19915 of 19954 markers inside one 100 um box at x200 y1450 ( | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 48.1 | last meaningful line 21.6 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.6 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 18.6 | last meaningful line 18.5 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_1_grt | 5.7 | grt rounds 1 overflow 5:15554 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_1_grt | 4.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-coll_core-3309110 | coll_core | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.2 | last meaningful line 0.8 h ago (10213/10213 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 6.3 | last meaningful line 1.0 h ago (341/1346 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 6.3 | last meaningful line 2.5 h ago (340/1348 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-3884137 | kv3_hg_v3 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (420/422 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 5_2_route | 5.8 | drt_violations best 50682 last 50682 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 5_2_route | 6.1 | drt_violations best 73930 last 73930 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-4113433 | kv3_pv_v1 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (278/1285 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-3992816 | kv3_pv_v3e | 3_1_place_gp_skip_io | 1.3 | overflow best 0.718 last 0.718 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3e-4041018 | kv3_pv_v3e | 3_1_place_gp_skip_io | 1.3 | overflow best 0.717 last 0.717 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3982717 | kv3_pv_v4n | 3_3_place_gp | 4.2 | overflow best 0.0987 last 0.0987 rows 43 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-412554 | kv3_pv_v4n | 3_3_place_gp | 2.5 | overflow best 0.099 last 0.099 rows 43 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-599287 | kv3_pv_v4n | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2443460 | kv3_pv_v4ne | 3_3_place_gp | 2.1 | overflow best 0.2165 last 0.2165 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3992465 | kv3_pv_v4ne | 3_1_place_gp_skip_io | 1.3 | overflow best 0.686 last 0.6873 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3995977 | kv3_pv_v4ne | 5_1_grt | 2.6 | last meaningful line 1.0 h ago (282/1289 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3893290 | kv3_pv_v5 | 3_3_place_gp | 1.3 | overflow best 0.2073 last 0.2073 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-425785 | ot_s81sl_leaf__t29 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 5.9 | drt_violations best 48778 last 48778 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 6.0 | drt_violations best 21241 last 21241 rows 2 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 3.3 | last meaningful line 0.1 h ago (607/607 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 4.0 | last meaningful line 1.5 h ago (76/76 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 3_4_place_resized | 3.8 | last meaningful line 0.2 h ago (903/903 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 3_3_place_gp | 3.7 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 3_5_place_dp | 3.9 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 3_5_place_dp | 3.9 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-763922-10808 | 763922 | abstract_exact | 0.8 | last meaningful line 0.7 h ago (10/10 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-3672072 | ot_s81sl_leaf__t38 | 3_3_place_gp | 3.8 | overflow best 0.2892 last 0.2892 rows 1176 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 6.2 | last meaningful line 1.8 h ago (1485/2491 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.3 | last meaningful line 1.5 h ago (101/101 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-1863803 | s2eco-dp_hd_lep0N_w | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446543 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1126527 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1585015 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (7234/7234 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3818286 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.6 | last meaningful line 1.2 h ago (342/1348 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1844831 | kv3_pc | 5_2_route | 2.3 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 5_2_route | 5.8 | drt_violations best 111922 last 111922 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3291177 | ot_s81sl_leaf__t72 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-2964559 | ot_s81sl_leaf__t8 | 3_4_place_resized | 1.7 | last meaningful line 0.1 h ago (376/376 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.9 | overflow best 0.6589 last 0.6589 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-1368657 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.5 | overflow best 0.2101 last 0.2295 rows 43 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.1 | repair_Viol best 2995 last 2995 rows 324 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.9539 last 0.9539 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9137 last 0.9142 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.7234 last 0.7234 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (76/76 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3910673-4102 | 3910673 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3924442-26582 | 3924442 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.2 | last meaningful line 0.1 h ago (1276/1276 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 5_1_grt | 6.4 | last meaningful line 3.5 h ago (1485/2492 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__cla2a78701-4056691 | slw_su_l1 | 5_2_route | 2.0 | drt_violations best 5357 last 5357 rows 3 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.1 | last meaningful line 2.5 h ago (72/72 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.3 | last meaningful line 2.8 h ago (88/88 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 6.1 | last meaningful line 6.0 h ago (6/6 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | otc-2245667-32643 | 2245667 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_coll_ft__cla4a25d77-1548373 | s2eco-dp_coll_ft | s2close.queue | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-1061228 | s2eco-dp_kv3_pv | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-364002 | s2eco-dp_kv3_pv_v4 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-236289 | s2eco-dp_kv3_pv_v5e | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2405321_ff_33364 | so_2405321_ff_33364 | signoff_stage2_20261216_082911 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_2405321_tt_33364 | so_2405321_tt_33364 | signoff_stage2_20261216_082911 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_2846804_short_7c6fe22dd5 | so_2846804_short_7c6fe22dd5 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.2 | last meaningful line 0.2 h ago (10235/10235 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 6.2 | drt_violations best 209777 last 209777 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 6.2 | drt_violations best 237350 last 237350 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 3_5_place_dp | 5.2 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | abstract_exact | 7.2 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 6.5 | last meaningful line 0.8 h ago (1516/1518 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 6.0 | drt_violations best 231275 last 231275 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.7 | last meaningful line 4.3 h ago (100/100 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.3 | last meaningful line 0.8 h ago (101/101 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2001997-15121 | 2001997 | abstract_exact | 1.2 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-4189482-26739 | 4189482 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (18/18 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 5.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-663250 | s2eco-dp_sle_fw_v3 | route | 2.1 | last meaningful line 0.2 h ago (422/422 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-2192370 | s2eco-dp_sle_stm_v2 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-802298 | s2eco-dp_slw_sc_v1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-2606773 | s2eco-dp_slw_stm_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | so_240511_ff_83536 | so_240511_ff_83536 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1785/1785 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_240511_tt_83536 | so_240511_tt_83536 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1785/1785 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_428771_ff_8615 | so_428771_ff_8615 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1648/1648 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_428771_tt_8615 | so_428771_tt_8615 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1648/1648 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 6.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-2192314 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | inspiring_hofstadter | inspiring_hofstadter | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | distracted_diffie | distracted_diffie | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1288059 | col_h9_r0_p2__t1 | 5_1_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-815765 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-952822 | col_h9_r2__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1288615 | col_h9_r2__t1 | 5_2_route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1288747 | col_h9_r2__t1 | 5_2_route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1915301-27967 | 1915301 | parent_only_12 | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3658264-706 | 3658264 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3721304-6314 | 3721304 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3735835-25673 | 3735835 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3868858-9221 | 3868858 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 6.3 | last meaningful line 0.1 h ago (462/462 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 6.1 | last meaningful line 6.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
