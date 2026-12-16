# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 4, 'YOUNG': 78, 'NO-DATA': 29, 'KEEP': 22, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 36.5 | overflow best 0.217 last 0.4396 rows 6164 | before-window best 0.217, window best 0.3793 | NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 36.6 | overflow best 0.2268 last 0.4253 rows 4686 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 24.1 | last meaningful line 20.1 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v4n-1579792 | kv3_pv_v4n | 5_1_grt | 3.5 | grt rounds 1 overflow 5:61891 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pv_v4n-3704366 | kv3_pv_v4n | 5_1_grt | 4.6 | grt rounds 1 overflow 5:71830 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3485910 | dsdv_slice_c1x_C__t4 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:32097 -> 10:20370 | GRT-LABEL: DESIGN-FAIL: overflow 20370 at round 10 > 1000 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-2956324 | dsdv_slice_c1x_C__t6 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:63616 -> 10:24905 | GRT-LABEL: DESIGN-FAIL: overflow 24905 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6680/6680 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl870de686-3050307 | cbf_q00 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5933/5933 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3292176 | cbf_q01 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5651/5651 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3301109 | coll_core | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (11618/11618 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 11.8 | last meaningful line 1.8 h ago (375/1384 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-25252 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (342/343 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 11.2 | drt_violations best 116331 last 116331 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 10.4 | last meaningful line 0.3 h ago (448/449 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2889409 | kv3_pv_v3e | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (224/224 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2912600 | kv3_pv_v3e | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2884129 | kv3_pv_v4ne | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (7312/7312 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_2_route | 3.6 | last meaningful line 0.3 h ago (398/399 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-3023840 | sle_st_a_v2 | 5_2_route | 2.8 | drt_violations best 3645 last 3645 rows 3 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3093302 | sle_su_c | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9010/9011 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8317/8317 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 8.8 | last meaningful line 5.0 h ago (87/87 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 9.5 | last meaningful line 0.0 h ago (11636/11636 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 9.3 | last meaningful line 0.3 h ago (156/156 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 9.2 | last meaningful line 0.5 h ago (154/154 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 9.5 | last meaningful line 3.5 h ago (1516/2523 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 9.4 | last meaningful line 3.5 h ago (1514/2521 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3339102_ff_26348 | so_3339102_ff_26348 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | so_3339102_tt_26348 | so_3339102_tt_26348 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.0 | last meaningful line 1.0 h ago (249/252 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 4_1_cts | 4.5 | last meaningful line 1.8 h ago (8391/8391 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 4.6 | last meaningful line 0.2 h ago (11331/11331 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6-3587616 | kv3_pv_v6 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7575/7575 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-12803 | ot_s81sl_leaf__t29 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3631002 | ot_s81sl_leaf__t7 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (320/1329 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3652805 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.5 | last meaningful line 0.3 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3632732 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.5 | overflow best 0.2951 last 0.2951 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | ot-rb-3511396-0-digest | ot-rb-3511396-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-2825543 | s2eco-dp_hd_lep0N_w | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-357928 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.2 | last meaningful line 0.5 h ago (340/1347 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2800394 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 1_2_yosys | 1.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3192941 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (7398/7398 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 2_1_floorplan | 2.6 | last meaningful line 2.0 h ago (1423/1423 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3198772 | kv3_hub_Wi | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-100170 | kv3_pv_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | stage1 | 11.3 | last meaningful line 0.6 h ago (6/6 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-673991 | kv3_pv_v12 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-605927 | kv3_pv_v1n | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-150891 | kv3_pv_v2e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-339489 | kv3_pv_v2ne | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-602552 | kv3_pv_v2ne | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (363/1376 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-3247357 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-426584 | kv3_pv_v3e | 2_1_floorplan | 0.1 | repair_Viol best 132 last 132 rows 149 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3ne-447300 | kv3_pv_v3ne | 2_1_floorplan | 0.1 | repair_Viol best 132 last 132 rows 87 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4-332368 | kv3_pv_v4 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-419819 | kv3_pv_v4n | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_1_grt | 1.7 | last meaningful line 0.2 h ago (366/1375 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-600776 | kv3_pv_v6 | 2_1_floorplan | 0.1 | repair_Viol best 129 last 129 rows 16 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-422592 | kv3_pv_v6n | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-628502 | kv3_pv_v7 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.1 | last meaningful line 3.5 h ago (97/97 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (8989/8989 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.9 | last meaningful line 5.5 h ago (83/83 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 6.6 | overflow best 0.2951 last 0.4531 rows 390 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-1083343-21160 | 1083343 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-202521-1572 | 202521 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3927653-2847 | 3927653 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 1.8 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3352096 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.2 | last meaningful line 0.3 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-glue-3168437 | glue | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.7 | last meaningful line 0.0 h ago (485/485 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (13311/13311 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2049932-24669 | 2049932 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1362754 | s2eco-dp_kv3_pv_v6ne | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2906283 | s2eco-dp_slw_su_c | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_l1__cla2a78701-897578 | s2eco-dp_slw_su_l1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_1786411_ff_10805 | so_1786411_ff_10805 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_1786411_tt_10805 | so_1786411_tt_10805 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2888757_ff_63878 | so_2888757_ff_63878 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | so_2888757_tt_63878 | so_2888757_tt_63878 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3674877_pg_63521 | so_3674877_pg_63521 | pg_check | 0.7 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 11.7 | last meaningful line 1.3 h ago (375/1383 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3707841 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.1 | last meaningful line 0.3 h ago (341/343 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 10.7 | last meaningful line 0.5 h ago (119/119 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | abstract_exact | 11.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | ot-rb-2494108-0-digest | ot-rb-2494108-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1628353-5242 | 1628353 | abstract_exact | 0.9 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2049062-6148 | 2049062 | abstract_exact | 0.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3006881 | s2eco-dp_kv3_pc | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 6.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 7.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 10.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-4162697 | s2eco-dp_ot_s81sl_leaf__t6 | s2close.queue | 3.0 | last meaningful line 3.0 h ago (1/1 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1755514 | s2eco-dp_sle_fw_v3 | route | 0.7 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-1758962 | s2eco-dp_sle_stm_v2 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781712 | s2wide_1781712 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1501469_ff_61406 | so_1501469_ff_61406 | abstract_exact | 0.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_1501469_tt_61406 | so_1501469_tt_61406 | abstract_exact | 0.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_2022588_short_83da8c7d6e | so_2022588_short_83da8c7d6e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_810540_ff_58016 | so_810540_ff_58016 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | so_810540_tt_58016 | so_810540_tt_58016 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3496164 | s2eco-dp_ot_s81sl_leaf__t75 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_2036180_short_1205b60274 | so_2036180_short_1205b60274 | scan | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-62584 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 3.9 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 3_5_place_dp | 4.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 4.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 10.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-926683 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 1.4 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 4.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 5.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 7.0 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 6.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 7.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 8.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | peaceful_mestorf | peaceful_mestorf | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | admiring_wilson | admiring_wilson | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 10.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 10.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 11.8 | last meaningful line 0.0 h ago (1365/1365 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 11.6 | last meaningful line 11.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 11.52 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 12.0 | last meaningful line 6.3 h ago (1516/2526 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.2 | last meaningful line 9.8 h ago (100/100 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
