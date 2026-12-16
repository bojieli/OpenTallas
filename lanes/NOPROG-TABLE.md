# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 00:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 93, 'NO-DATA': 22, 'KEEP': 34, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 29.7 | overflow best 0.217 last 0.4788 rows 5343 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 29.8 | overflow best 0.2268 last 0.4569 rows 4004 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 46.8 | last meaningful line 21.5 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 17.4 | last meaningful line 17.3 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_1_grt | 4.4 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:21666 -> 10:15475 | GRT-LABEL: DESIGN-FAIL: overflow 15475 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3495579 | cbf_q00 | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl870de686-2085666 | cbf_q00 | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3309110 | coll_core | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1412/1412 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (193/193 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.0 | last meaningful line 1.3 h ago (340/1345 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | 3_4_place_resized | 2.8 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-3884137 | kv3_hg_v3 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 5_2_route | 4.5 | drt_violations best 50682 last 50682 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 5_2_route | 4.8 | last meaningful line 0.3 h ago (356/357 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-4113433 | kv3_pv_v1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (278/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 5_1_grt | 5.0 | last meaningful line 1.0 h ago (365/1380 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-3992816 | kv3_pv_v3e | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-4041018 | kv3_pv_v3e | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3982717 | kv3_pv_v4n | 3_3_place_gp | 2.9 | overflow best 0.0987 last 0.0987 rows 43 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-412554 | kv3_pv_v4n | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-599287 | kv3_pv_v4n | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7205 last 0.7205 rows 21 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2443460 | kv3_pv_v4ne | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3992465 | kv3_pv_v4ne | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-3995977 | kv3_pv_v4ne | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3893290 | kv3_pv_v5 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2629358 | ot_s81sl_leaf__t29 | 3_3_place_gp | 1.6 | overflow best 0.3005 last 0.309 rows 104 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-3850028 | ot_s81sl_leaf__t29 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 4.6 | drt_violations best 48778 last 48778 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | abstract_exact | 4.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3967169 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.4 | last meaningful line 0.8 h ago (281/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-4052206 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.4 | last meaningful line 0.8 h ago (281/281 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-2096017 | sle_ctl | 3_3_place_gp | 1.8 | overflow best 0.0978 last 0.1344 rows 78 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 4.7 | drt_violations best 228151 last 228151 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3108707 | sle_su_c | 3_3_place_gp | 1.5 | overflow best 0.4501 last 0.4501 rows 10 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-1726272 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.4055 last 0.4055 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3234432 | slw_su_l1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.0 | overflow best 0.7296 last 0.731 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.8 | last meaningful line 0.3 h ago (76/76 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 3_3_place_gp | 2.6 | overflow best 0.7274 last 0.7274 rows 20 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 3_3_place_gp | 2.5 | overflow best 0.7934 last 0.7934 rows 3 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | goofy_chebyshev | goofy_chebyshev | run | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1865212-2555 | 1865212 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 5.0 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3588490_short_f9095e2b42 | so_3588490_short_f9095e2b42 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 5.0 | drt_violations best 39954 last 39954 rows 2 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-3672072 | ot_s81sl_leaf__t38 | 3_3_place_gp | 2.6 | overflow best 0.2983 last 0.482 rows 644 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 4.9 | last meaningful line 0.5 h ago (1485/1487 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.1 | last meaningful line 0.3 h ago (101/101 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-3851715 | s2eco-dp_hd_lep0N_w | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | s81bksel_pinfix5 | s81bksel_pinfix5 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 4.8 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1585015 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3818286 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (327/341 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1844831 | kv3_pc | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 5_2_route | 4.6 | drt_violations best 111922 last 111922 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3291177 | ot_s81sl_leaf__t72 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1469/1469 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-2964559 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3057541 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.4 | overflow best 0.7386 last 0.7386 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-1368657 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.9158 last 0.9405 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (656/656 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 1.6 | overflow best 0.1997 last 0.1997 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | otc-2946248-5492 | 2946248 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2946804-10412 | 2946804 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-146542 | cbn_q00 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (291/1306 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_ft__cla4a25d77-3487460 | coll_ft | abstract_exact | 1.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.9 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | abstract_exact | 4.5 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 5_1_grt | 5.1 | last meaningful line 2.3 h ago (1485/2491 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__cla2a78701-4056691 | slw_su_l1 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.8 | last meaningful line 1.3 h ago (72/72 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.1 | last meaningful line 1.5 h ago (88/88 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 4.8 | last meaningful line 4.8 h ago (6/6 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | otc-161330-5418 | 161330 | abstract_exact | 0.5 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-772292-27787 | 772292 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-1061228 | s2eco-dp_kv3_pv | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-364002 | s2eco-dp_kv3_pv_v4 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-236289 | s2eco-dp_kv3_pv_v5e | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_2846804_pg_9685 | so_2846804_pg_9685 | pg_check | 0.8 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 4.9 | drt_violations best 209777 last 209777 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 4.9 | drt_violations best 237350 last 237350 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 3_3_place_gp | 4.0 | overflow best 0.0992 last 0.0992 rows 40 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | abstract_exact | 6.0 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 5.2 | last meaningful line 0.5 h ago (1399/1399 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 4.8 | drt_violations best 231275 last 231275 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.4 | last meaningful line 3.0 h ago (100/100 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1337660-12954 | 1337660 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2477284-4591 | 2477284 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (15/15 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-4189482-26739 | 4189482 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (18/18 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-663250 | s2eco-dp_sle_fw_v3 | route | 0.9 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-2192370 | s2eco-dp_sle_stm_v2 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-802298 | s2eco-dp_slw_sc_v1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-2606773 | s2eco-dp_slw_stm_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | so_340260_ff_90394 | so_340260_ff_90394 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (1750/1750 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_340260_tt_90394 | so_340260_tt_90394 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (1750/1750 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_826314_ff_17759 | so_826314_ff_17759 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1607/1607 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_826314_tt_17759 | so_826314_tt_17759 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1607/1607 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2193229-25839 | 2193229 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 4.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eloquent_thompson | eloquent_thompson | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | awesome_edison | awesome_edison | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1288059 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-815765 | col_h9_r1__t1 | 5_2_route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-952822 | col_h9_r2__t1 | 5_2_route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1288615 | col_h9_r2__t1 | 5_2_route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1288747 | col_h9_r2__t1 | 5_2_route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1915301-27967 | 1915301 | macros_only_22 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | elastic_cori | elastic_cori | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | great_noether | great_noether | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1985884-24507 | 1985884 | parent_only_39 | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | parent_only_34 | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1997060-3341 | 1997060 | parent_only_9 | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2002905-27480 | 2002905 | shorts | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2004969-21995 | 2004969 | shorts | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | parent_only_14 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | merged_4 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | merged_6 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2029338-16327 | 2029338 | parent_only_5 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2031973-24096 | 2031973 | parent_only_6 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | parent_only_10 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | parent_only_27 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | merged_7 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | parent_only_1 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | def | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | merged_5 | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | deck_pin | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | epic_kilby | epic_kilby | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 20.7 | last meaningful line 12.2 h ago (1306/2325 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
