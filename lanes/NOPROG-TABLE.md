# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 4, 'YOUNG': 76, 'NO-DATA': 20, 'KEEP': 25, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 36.0 | overflow best 0.217 last 0.5371 rows 6095 | before-window best 0.217, window best 0.3793 | NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 36.1 | overflow best 0.2268 last 0.4533 rows 4632 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 23.6 | last meaningful line 20.1 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v4n-1579792 | kv3_pv_v4n | 5_1_grt | 3.0 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pv_v4n-3704366 | kv3_pv_v4n | 5_1_grt | 4.1 | grt rounds 1 overflow 5:71830 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3485910 | dsdv_slice_c1x_C__t4 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:32097 -> 10:20370 | GRT-LABEL: DESIGN-FAIL: overflow 20370 at round 10 > 1000 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-2956324 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:63616 -> 10:24905 | GRT-LABEL: DESIGN-FAIL: overflow 24905 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6581/6581 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl870de686-3050307 | cbf_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5818/5818 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3292176 | cbf_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5457/5457 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3301109 | coll_core | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 11.3 | last meaningful line 1.3 h ago (375/1382 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-25252 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 10.7 | last meaningful line 0.5 h ago (452/453 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 9.9 | last meaningful line 0.5 h ago (444/445 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2889409 | kv3_pv_v3e | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8046/8046 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2912600 | kv3_pv_v3e | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7915/7915 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1576704 | kv3_pv_v4ne | 5_1_grt | 3.0 | last meaningful line 0.8 h ago (294/1309 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2884129 | kv3_pv_v4ne | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_2_route | 3.1 | last meaningful line 0.3 h ago (394/395 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-3023840 | sle_st_a_v2 | 5_2_route | 2.3 | drt_violations best 60227 last 60227 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3093302 | sle_su_c | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 8.3 | last meaningful line 4.5 h ago (87/87 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 9.0 | last meaningful line 0.0 h ago (11504/11504 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 8.8 | last meaningful line 0.5 h ago (154/154 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 8.7 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 9.0 | last meaningful line 3.0 h ago (1516/2522 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 8.9 | last meaningful line 3.0 h ago (1514/2521 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | otc-868595-3996 | 868595 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | so_3339102_ff_26348 | so_3339102_ff_26348 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3339102_tt_26348 | so_3339102_tt_26348 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (249/251 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 4_1_cts | 4.0 | last meaningful line 1.3 h ago (8391/8391 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (10984/10984 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6-3587616 | kv3_pv_v6 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3631002 | ot_s81sl_leaf__t7 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3652805 | ot_s81sl_leaf__t7 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2417227 | ot_s81sl_leaf__t72 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2421878 | ot_s81sl_leaf__t72 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3632732 | ot_s81sl_leaf__t8 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-2825543 | s2eco-dp_hd_lep0N_w | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_3511396_ff_78317 | so_3511396_ff_78317 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3511396_tt_78317 | so_3511396_tt_78317 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-357928 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (340/341 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2800394 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 0.6 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3192941 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (83/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 2_1_floorplan | 2.1 | last meaningful line 1.5 h ago (1423/1423 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3198772 | kv3_hub_Wi | 3_4_place_resized | 3.2 | last meaningful line 0.1 h ago (688/688 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | stage1 | 10.8 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-3269078 | kv3_pv_v1e | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (358/1371 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-602552 | kv3_pv_v2ne | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.6 | last meaningful line 3.0 h ago (97/97 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.4 | last meaningful line 5.0 h ago (83/83 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.1 | overflow best 0.2951 last 0.2995 rows 327 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 1.3 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3352096 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-glue-3168437 | glue | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (6150/6150 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.2 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-670648 | slw_st_a_v2 | stage1 | 2.8 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 6.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1362754 | s2eco-dp_kv3_pv_v6ne | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-3045967 | s2eco-dp_ot_s81sl_leaf__t36 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2906283 | s2eco-dp_slw_su_c | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_l1__cla2a78701-897578 | s2eco-dp_slw_su_l1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2888757_ff_63878 | so_2888757_ff_63878 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | so_2888757_tt_63878 | so_2888757_tt_63878 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3674877_pg_63521 | so_3674877_pg_63521 | pg_check | 0.2 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 11.2 | last meaningful line 0.8 h ago (375/1381 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3707841 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (222/222 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 10.2 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | abstract_exact | 11.0 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1628353-5242 | 1628353 | abstract_exact | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2049062-6148 | 2049062 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3006881 | s2eco-dp_kv3_pc | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 6.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 10.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-4162697 | s2eco-dp_ot_s81sl_leaf__t6 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (1/1 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1755514 | s2eco-dp_sle_fw_v3 | route | 0.2 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-1758962 | s2eco-dp_sle_stm_v2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1501469_ff_61406 | so_1501469_ff_61406 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_1501469_tt_61406 | so_1501469_tt_61406 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2021879_ff_77785 | so_2021879_ff_77785 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2510/2510 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2021879_tt_77785 | so_2021879_tt_77785 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2510/2510 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2022588_ff_42791 | so_2022588_ff_42791 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1927/1927 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2022588_tt_42791 | so_2022588_tt_42791 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (1927/1927 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3659057_short_71cd4f2935 | so_3659057_short_71cd4f2935 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_810540_ff_58016 | so_810540_ff_58016 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_810540_tt_58016 | so_810540_tt_58016 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3496164 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_2036180_short_1205b60274 | so_2036180_short_1205b60274 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-62584 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 3.4 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 3_5_place_dp | 3.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 4.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 10.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | silly_noyce | silly_noyce | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3481983 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 3.4 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-926683 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 0.9 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 3.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 5.0 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | angry_maxwell | angry_maxwell | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 6.5 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 6.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 6.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 7.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | otc-2927818-1239 | 2927818 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 10.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc8 | priceless_lovelace | priceless_lovelace | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 10.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 11.3 | last meaningful line 0.3 h ago (1313/1313 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 11.1 | last meaningful line 11.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.02 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 11.5 | last meaningful line 5.8 h ago (1516/2525 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.7 | last meaningful line 9.3 h ago (100/100 lines) | PROGRESS: computing (1.03 cores), quiet 9.26 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
