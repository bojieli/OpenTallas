# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 66, 'NO-DATA': 29, 'KEEP': 23, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 38.0 | overflow best 0.217 last 0.431 rows 6377 | before-window best 0.217, window best 0.3797 | NO-PROGRESS: overflow best 0.3797 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 38.1 | overflow best 0.2268 last 0.5293 rows 4853 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 13.1 | last meaningful line 13.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 25.6 | last meaningful line 20.2 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v3e-2912600 | kv3_pv_v3e | 5_1_grt | 2.7 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3485910 | dsdv_slice_c1x_C__t4 | 5_1_grt | 6.1 | grt rounds 1 overflow 5:27566 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-2956324 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.2 | grt rounds 1 overflow 5:46133 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2800394 | dsdv_slice_c1x_C__t1 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:46329 -> 10:42908 | GRT-LABEL: DESIGN-FAIL: overflow 42908 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 5_2_route | 2.6 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3292176 | cbf_q01 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3301109 | coll_core | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (11923/11923 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-25252 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.6 | last meaningful line 1.5 h ago (342/1350 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 12.7 | drt_violations best 116331 last 116331 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 11.9 | drt_violations best 117127 last 117127 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2889409 | kv3_pv_v3e | 5_1_grt | 2.7 | last meaningful line 1.3 h ago (341/1360 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2884129 | kv3_pv_v4ne | 5_1_grt | 2.7 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_2_route | 5.1 | drt_violations best 98697 last 98697 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-3023840 | sle_st_a_v2 | abstract_exact | 4.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3093302 | sle_su_c | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (9339/9339 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (8831/8831 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.0 | last meaningful line 1.0 h ago (352/1356 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 10.8 | last meaningful line 0.5 h ago (159/159 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 10.7 | last meaningful line 0.5 h ago (158/158 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 11.0 | last meaningful line 5.0 h ago (1516/2524 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 10.9 | last meaningful line 5.0 h ago (1514/2523 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | otc-2467036-7651 | 2467036 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | ap-ageom-anchor_dsdv_slice_lepw_mu_C__t1-dump-1825392 | ap-ageom-anchor_dsdv_slice_lepw_mu_C__t1-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.5 | last meaningful line 2.5 h ago (249/255 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (8425/8426 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 6.1 | last meaningful line 1.0 h ago (372/1378 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-1045827 | ot_s81sl_leaf__t7 | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (320/1333 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-610180 | ot_s81sl_leaf__t72 | 3_3_place_gp | 1.0 | overflow best 0.201 last 0.201 rows 321 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | otc-1364940-4377 | 1364940 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1379762-30655 | 1379762 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1381942-7779 | 1381942 | deck_pin | 0.4 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-210668 | s2eco-dp_kv3_pc | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-29810 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 2.6 | last meaningful line 0.1 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3192941 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.6 | last meaningful line 1.0 h ago (339/1345 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 2_4_floorplan_pdn | 4.1 | last meaningful line 0.8 h ago (285/285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4057553 | kv3_hub_Wi | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-100170 | kv3_pv_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | abstract_exact | 12.8 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-673991 | kv3_pv_v12 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-605927 | kv3_pv_v1n | 3_1_place_gp_skip_io | 1.6 | overflow best 0.6176 last 0.6754 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-339489 | kv3_pv_v2ne | 3_5_place_dp | 1.7 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-3247357 | kv3_pv_v3 | postplace_setup | 1.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-426584 | kv3_pv_v3e | 3_4_place_resized | 1.6 | last meaningful line 0.2 h ago (389/389 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3ne-447300 | kv3_pv_v3ne | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4-441122 | kv3_pv_v4 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-765028 | kv3_pv_v4n | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_2_route | 3.2 | last meaningful line 0.1 h ago (384/385 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-600776 | kv3_pv_v6 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-422592 | kv3_pv_v6n | 3_4_place_resized | 1.6 | last meaningful line 0.2 h ago (388/388 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-628502 | kv3_pv_v7 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.6 | last meaningful line 5.0 h ago (97/97 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 7.9 | last meaningful line 0.0 h ago (9026/9026 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 8.4 | last meaningful line 0.2 h ago (1327/1329 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3326763-17363 | 3326763 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-374449-598 | 374449 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 2.6 | overflow best 0.565 last 0.565 rows 31 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 3.3 | last meaningful line 1.0 h ago (257/261 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3352096 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (341/343 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-glue-3168437 | glue | 5_2_route | 3.8 | drt_violations best 43825 last 43825 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2187165 | slw_st_a_v2 | 5_1_grt | 1.5 | repair_Remaining best 130216 last 130216 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2265352 | slw_st_a_v2 | 5_2_route | 1.4 | drt_violations best 62042 last 62042 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2266443 | slw_st_a_v2 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (288/1301 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (1449/1450 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1001064-13592 | 1001064 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2908301-3502 | 2908301 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (12/12 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 8.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1362754 | s2eco-dp_kv3_pv_v6ne | - | 5.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-2687274 | s2eco-dp_ot_s81sl_leaf__t36 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2906283 | s2eco-dp_slw_su_c | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3707841 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.6 | last meaningful line 1.8 h ago (341/1349 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-231634 | ot_s81sl_leaf__t47 | 3_3_place_gp | 0.7 | overflow best 0.305 last 0.5159 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | ot-rb-3257795-0-digest | ot-rb-3257795-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N_w-700693 | s2eco-dp_hd_lep0N_w | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 8.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 8.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1755514 | s2eco-dp_sle_fw_v3 | route | 2.2 | last meaningful line 0.1 h ago (485/485 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-1758962 | s2eco-dp_sle_stm_v2 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-675121 | s2eco-dp_slw_stm_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1501469_ff_61406 | so_1501469_ff_61406 | s2close.queue | 2.4 | last meaningful line 2.4 h ago (1/1 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | so_1501469_tt_61406 | so_1501469_tt_61406 | s2close.queue | 2.4 | last meaningful line 2.4 h ago (1/1 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | so_3615251_tt_61079 | so_3615251_tt_61079 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_36880_short_83da8c7d6e | so_36880_short_83da8c7d6e | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_4012081_pg_4405 | so_4012081_pg_4405 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_475760_ff_27666 | so_475760_ff_27666 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_475760_tt_27666 | so_475760_tt_27666 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_57473_ff_86305 | so_57473_ff_86305 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_57473_tt_86305 | so_57473_tt_86305 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_791318_ff_94937 | so_791318_ff_94937 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_791318_tt_94937 | so_791318_tt_94937 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2865756 | s2eco-dp_kv3_hg_v1p6 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3496164 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | serene_lehmann | serene_lehmann | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-62584 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 5.4 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 5.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 6.0 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 12.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | otc-1393985-12731 | 1393985 | macros_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 5.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 7.0 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dazzling_payne | dazzling_payne | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 8.5 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 8.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 8.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 9.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 12.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc8 | vigilant_almeida | vigilant_almeida | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 12.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 10.3 | last meaningful line 0.0 h ago (161/161 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 13.3 | last meaningful line 0.3 h ago (1493/1493 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 8.1 | overflow best 0.2951 last 0.4474 rows 562 | before-window best 0.8656, window best 0.2951 | PROGRESS: overflow improved 65.9 % in window |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 13.2 | last meaningful line 0.0 h ago (681/681 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 12.2 | last meaningful line 0.5 h ago (123/123 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 13.7 | last meaningful line 11.3 h ago (100/100 lines) | PROGRESS: computing (1 cores), quiet 11.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
