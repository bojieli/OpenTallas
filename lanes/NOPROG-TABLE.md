# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 52, 'NO-DATA': 22, 'KEEP': 17, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 25.0 | overflow best 0.217 last 0.4527 rows 4785 | before-window best 0.217, window best 0.3816 | NO-PROGRESS: overflow best 0.3816 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 25.1 | overflow best 0.2268 last 0.4526 rows 3627 | before-window best 0.2268, window best 0.3752 | NO-PROGRESS: overflow best 0.3752 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 42.1 | last meaningful line 21.2 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.2 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 49.5 | last meaningful line 20.1 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 12.6 | last meaningful line 12.5 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-175861 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.3 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 2_1_floorplan | 0.1 | repair_Viol best 8516 last 8516 rows 149 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-547400 | kv3_pv_v2ne | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.814 last 0.814 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4509/4509 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-rs__t3-3511010 | rs__t3 | 3_3_place_gp | 0.8 | overflow best 0.6432 last 0.6432 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-3447445 | s2eco-dp_kv3_hub_Wo | - | 4.3 |  | NO-DATA: no log found |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 0.3 | last meaningful line 0.1 h ago (83/84 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_641827_short_d5cedea3b5 | so_641827_short_d5cedea3b5 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-1362035 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (516/516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 0.3 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-909279 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.6 | overflow best 0.2975 last 0.4941 rows 112 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.2 | repair_Viol best 4036 last 4036 rows 796 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-461978 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 1.1 | last meaningful line 0.3 h ago (110/110 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1444096-20186 | 1444096 | drt | 0.2 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1467996-18751 | 1467996 | drt | 0.1 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1488027-22518 | 1488027 | drt | 0.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1500660-16493 | 1500660 | drt | 0.1 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1518492-2357 | 1518492 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1543715-6365 | 1543715 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1560256-24660 | 1560256 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1564752-27298 | 1564752 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1583937-275 | 1583937 | drt | 0.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1589510-2551 | 1589510 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1595075-13140 | 1595075 | drt | 0.0 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1606961-4913 | 1606961 | drt | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1615166-10308 | 1615166 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | s81bksel_pinfix | s81bksel_pinfix | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-93861 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_30579_short_1e61f4da86 | so_30579_short_1e61f4da86 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_44772_short_0e8e51be34 | so_44772_short_0e8e51be34 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-c1x_t7-743669 | c1x_t7 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-1430941 | kv3_pv_v1e | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8083 last 0.8083 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-312890 | s2eco-dp_kv3_pv | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-3328749 | s2eco-dp_kv3_pv_v12 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1561310 | s2eco-dp_kv3_pv_v4 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_serdes__t1__clfe1f0815-897200 | s2eco-dp_serdes__t1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_398747_ff_1073 | so_398747_ff_1073 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_398747_tt_1073 | so_398747_tt_1073 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3929230 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3929234 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-1387133 | ot_s81sl_leaf__t29 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-1387354 | ot_s81sl_leaf__t29 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 1.2 | drt_violations best 66958 last 66958 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-4050066 | rs__t6 | 3_3_place_gp | 0.8 | overflow best 0.6331 last 0.6331 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 3_3_place_gp | 0.5 | overflow best 0.6331 last 0.6331 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9713 last 0.9766 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | ot-rb-1000554-0-digest | ot-rb-1000554-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1000999_ff_61393 | so_1000999_ff_61393 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1617/1617 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1000999_tt_61393 | so_1000999_tt_61393 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1617/1617 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1325771_ff_36377 | so_1325771_ff_36377 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1325771_tt_36377 | so_1325771_tt_36377 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_736900_ff_54247 | so_736900_ff_54247 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_736900_tt_54247 | so_736900_tt_54247 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-1321237 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t3-3072343 | s2eco-dp_serdes__t3 | - | 1.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-498824-12969 | 498824 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-510078-20675 | 510078 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-647130-31983 | 647130 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-663712-26752 | 663712 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-707969-28627 | 707969 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-721042-6067 | 721042 | core_dsfd_qbank_S | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-730782-18115 | 730782 | extract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-732384-13087 | 732384 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | fervent_meninsky | fervent_meninsky | open | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1384534-14318 | 1384534 | extract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1401078-6851 | 1401078 | extract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 16.0 | last meaningful line 7.5 h ago (1306/2321 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 70.9 | grt_hold_TNS best 15127.1 last 15127.1 rows 117 | before-window best 68023.7, window best 15127.1 | PROGRESS: grt_hold_TNS improved 77.8 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 68.4 | grt_hold_TNS best 239186 last 239186 rows 85 | before-window best 301192, window best 239186 | PROGRESS: grt_hold_TNS improved 20.6 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
