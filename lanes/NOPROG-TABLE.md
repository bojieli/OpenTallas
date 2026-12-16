# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 1, 'YOUNG': 78, 'NO-DATA': 26, 'KEEP': 34, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 33.5 | overflow best 0.217 last 0.4039 rows 5813 | before-window best 0.217, window best 0.3793 | NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 33.6 | overflow best 0.2268 last 0.4907 rows 4393 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 50.6 | last meaningful line 21.7 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.7 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 21.1 | last meaningful line 20.0 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:35035 -> 10:32096 | GRT-LABEL: DESIGN-FAIL: overflow 32096 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl870de686-1566402 | cbf_q00 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9055 last 0.9347 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbf_q01-1581043 | cbf_q01 | 3_3_place_gp | 0.5 | overflow best 0.5304 last 0.5304 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-glue-1691561 | glue | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 8.2 | last meaningful line 0.3 h ago (438/439 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_1_grt | 7.4 | last meaningful line 0.1 h ago (1604/1619 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | 5_1_grt | 6.6 | last meaningful line 2.0 h ago (420/1439 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | abstract_exact | 8.6 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-1218066 | kv3_pv_v3e | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-3693029 | kv3_pv_v3e | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-4041018 | kv3_pv_v3e | 3_4_place_resized | 3.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-1579792 | kv3_pv_v4n | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (91/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3704366 | kv3_pv_v4n | 5_1_grt | 1.6 | last meaningful line 0.5 h ago (39/39 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3705352 | kv3_pv_v4n | 5_1_grt | 1.6 | last meaningful line 0.3 h ago (290/1297 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1576704 | kv3_pv_v4ne | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2443460 | kv3_pv_v4ne | 3_3_place_gp | 4.6 | overflow best 0.0994 last 0.0994 rows 40 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3811889 | ot_s81sl_leaf__t7 | 5_1_grt | 1.5 | last meaningful line 1.0 h ago (320/1339 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1688554 | sle_ctl | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | abstract_exact | 8.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-1668469 | sle_su_c | 3_1_place_gp_skip_io | 0.4 | overflow best 0.846 last 0.8464 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-1667604 | slw_su_c | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.8 | last meaningful line 2.0 h ago (87/87 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 6.5 | last meaningful line 4.0 h ago (76/76 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 6.3 | last meaningful line 1.0 h ago (149/149 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 6.2 | last meaningful line 0.5 h ago (149/149 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 6.5 | last meaningful line 0.5 h ago (1516/1518 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 6.4 | last meaningful line 0.5 h ago (1514/1516 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | laughing_easley | laughing_easley | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1873570-13606 | 1873570 | stage1 | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2538336-18841 | 2538336 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_1975831_short_0ef20d0d60 | so_1975831_short_0ef20d0d60 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2345465_short_19eeb80f47 | so_2345465_short_19eeb80f47 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | val_armW | val_armW | 3_3_place_gp | 0.3 | last meaningful line 0.2 h ago (550/550 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3358553 | dsdv_slice_c1x_C__t3 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3485910 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.6 | overflow best 0.1947 last 0.1947 rows 240 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 1.5 | overflow best 0.1955 last 0.1955 rows 80 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3373729 | kv3_pc | 5_2_route | 1.7 | last meaningful line 0.0 h ago (340/341 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.7 | last meaningful line 4.3 h ago (1485/2495 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-55952 | s2eco-dp_hd_lep0N_w | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-2956324 | dsdv_slice_c1x_C__t6 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (3407/3407 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-2983810 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3886038 | cbf_q00 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-3848363 | coll_core | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-1585015 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.9 | last meaningful line 1.5 h ago (341/1349 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3198772 | kv3_hub_Wi | 2_1_floorplan | 0.7 | last meaningful line 0.2 h ago (1413/1413 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 6_report | 8.3 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-3177419 | kv3_pv_v1e | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-3393419 | kv3_pv_v2ne | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-3052278 | kv3_pv_v5n | 3_1_place_gp_skip_io | 0.8 | overflow best 0.326 last 0.326 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-327013 | ot_s81sl_leaf__t72 | 5_1_grt | 2.2 | last meaningful line 1.3 h ago (327/1344 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t8-2227072 | ot_s81sl_leaf__t8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (329/1336 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv4242de79-3967262 | sle_st_a_v2 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-2970095 | slw_su_l1 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (272/273 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.1 | last meaningful line 0.5 h ago (97/97 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.4 | last meaningful line 1.5 h ago (94/94 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.9 | last meaningful line 2.5 h ago (83/83 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.6 | overflow best 0.3003 last 0.5451 rows 99 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-1734197-23347 | 1734197 | merged_10 | 1.5 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1785896-17482 | 1785896 | def | 1.5 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 8.7 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-670648 | slw_st_a_v2 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (288/1295 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 7.6 | last meaningful line 5.0 h ago (72/72 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2668545 | s2eco-dp_kv3_pc_v1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-1061228 | s2eco-dp_kv3_pv | - | 4.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-236289 | s2eco-dp_kv3_pv_v5e | - | 5.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1362754 | s2eco-dp_kv3_pv_v6ne | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_l1__cla2a78701-1913527 | s2eco-dp_slw_su_l1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_1406785_ff_69523 | so_1406785_ff_69523 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1406785_tt_69523 | so_1406785_tt_69523 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2866769_short_b99ad471b4 | so_2866769_short_b99ad471b4 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 8.7 | last meaningful line 2.5 h ago (10235/10235 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | abstract_exact | 8.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | abstract_exact | 8.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 7.7 | last meaningful line 1.0 h ago (111/111 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | s2close.queue | 9.7 | last meaningful line 1.3 h ago (12/12 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 9.0 | last meaningful line 3.3 h ago (1516/2523 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 6_report | 8.5 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-3998470-0-digest | ot-rb-3998470-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-4189482-26739 | 4189482 | s2close.queue | 4.3 | last meaningful line 4.3 h ago (18/18 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-4162697 | s2eco-dp_ot_s81sl_leaf__t6 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-663250 | s2eco-dp_sle_fw_v3 | route | 4.6 | last meaningful line 0.0 h ago (866/866 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-2192370 | s2eco-dp_sle_stm_v2 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl4590432d-802298 | s2eco-dp_slw_sc_v1 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-2606773 | s2eco-dp_slw_stm_v1 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 7.3 |  | NO-DATA: no log found |  |
| epyc9 | so_223126_ff_48336 | so_223126_ff_48336 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2405/2405 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_223126_tt_48336 | so_223126_tt_48336 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2405/2405 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3243930_pg_47509 | so_3243930_pg_47509 | abstract_exact | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3590233_pg_519 | so_3590233_pg_519 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3716088_ff_69025 | so_3716088_ff_69025 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_3716088_tt_69025 | so_3716088_tt_69025 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | val_t29 | val_t29 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 8.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-2192314 | s2eco-dp_ot_s81sl_leaf__t75 | - | 3.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-62584 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 0.9 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 1.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 7.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3995450 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4020756 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4054259 | col_h9_r2__t1 | 2_1_floorplan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3481983 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 0.9 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 3_4_place_resized | 1.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446543 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-1288059 | col_h9_r0_p2__t1 | 5_2_route | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 4.0 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 3.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 5.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | otc-1369632-25938 | 1369632 | merged_3 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1445231-8362 | 1445231 | def | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2449178-15016 | 2449178 | macros_only_33 | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2454011-12282 | 2454011 | macros_only_36 | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2458242-6552 | 2458242 | macros_only_26 | 1.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | otc-2494435-6631 | 2494435 | macros_only_26 | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2563853-23140 | 2563853 | macros_only_2 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2571242-24042 | 2571242 | macros_only_27 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-778373-30180 | 778373 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 8.8 | last meaningful line 3.3 h ago (10213/10213 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 8.8 | last meaningful line 0.1 h ago (959/959 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 8.6 | last meaningful line 8.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 5_1_grt | 8.9 | last meaningful line 6.0 h ago (1485/2494 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.2 | last meaningful line 6.8 h ago (100/100 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
