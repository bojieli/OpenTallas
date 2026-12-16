# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 5, 'YOUNG': 80, 'NO-DATA': 29, 'KEEP': 22, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 37.5 | overflow best 0.217 last 0.4469 rows 6307 | before-window best 0.217, window best 0.3793 | NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 37.6 | overflow best 0.2268 last 0.391 rows 4800 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 12.6 | last meaningful line 12.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 25.1 | last meaningful line 20.2 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3485910 | dsdv_slice_c1x_C__t4 | 5_1_grt | 5.6 | grt rounds 1 overflow 5:27566 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-2956324 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.7 | grt rounds 3 overflow 5:63616 -> 10:24905 -> 15:10855 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-357928 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:32890 -> 10:23972 | GRT-LABEL: DESIGN-FAIL: overflow 23972 at round 10 > 1000 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2800394 | dsdv_slice_c1x_C__t1 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:46329 -> 10:42908 | GRT-LABEL: DESIGN-FAIL: overflow 42908 at round 10 > 1000 |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:23382 -> 10:13429 | GRT-LABEL: DESIGN-FAIL: overflow 13429 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (267/1286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3292176 | cbf_q01 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3301109 | coll_core | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (11828/11828 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-25252 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.1 | last meaningful line 1.0 h ago (342/1348 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 12.2 | drt_violations best 116331 last 116331 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 11.4 | last meaningful line 0.5 h ago (452/453 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2889409 | kv3_pv_v3e | 5_1_grt | 2.2 | last meaningful line 0.8 h ago (341/1356 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2912600 | kv3_pv_v3e | 5_1_grt | 2.2 | last meaningful line 1.3 h ago (42/42 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2884129 | kv3_pv_v4ne | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_2_route | 4.6 | drt_violations best 98697 last 98697 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-3023840 | sle_st_a_v2 | 6_report | 3.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3093302 | sle_su_c | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9278/9278 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8801/8801 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 10.5 | last meaningful line 0.5 h ago (352/354 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 10.3 | last meaningful line 0.5 h ago (158/158 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 10.2 | last meaningful line 0.5 h ago (157/157 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 10.5 | last meaningful line 4.5 h ago (1516/2524 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 10.4 | last meaningful line 4.5 h ago (1514/2522 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | ot-rb-3339102-0-digest | ot-rb-3339102-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | ap-ageom-dsdv_slice_c1x_C__t7_sweep-dump-1286201 | ap-ageom-dsdv_slice_c1x_C__t7_sweep-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.0 | last meaningful line 2.0 h ago (249/254 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 4_1_cts | 5.5 | last meaningful line 2.7 h ago (8391/8391 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 5.6 | last meaningful line 0.5 h ago (372/1376 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-889756 | ot_s81sl_leaf__t29 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-1045827 | ot_s81sl_leaf__t7 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-610180 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.5 | overflow best 0.2998 last 0.5689 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | otc-1238149-24269 | 1238149 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1238367-5043 | 1238367 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1239368-7231 | 1239368 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-210668 | s2eco-dp_kv3_pc | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 2.1 | overflow best 0.2032 last 0.2032 rows 104 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3192941 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (339/1343 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 2_4_floorplan_pdn | 3.6 | last meaningful line 0.3 h ago (285/285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-100170 | kv3_pv_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (385/385 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | abstract_exact | 12.3 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-673991 | kv3_pv_v12 | 3_3_place_gp | 1.1 | overflow best 0.102 last 0.102 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-605927 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-150891 | kv3_pv_v2e | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (438/438 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-339489 | kv3_pv_v2ne | 3_3_place_gp | 1.2 | overflow best 0.0992 last 0.0992 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3-3247357 | kv3_pv_v3 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-426584 | kv3_pv_v3e | 3_3_place_gp | 1.1 | overflow best 0.0987 last 0.0987 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3ne-447300 | kv3_pv_v3ne | 3_3_place_gp | 1.1 | overflow best 0.0992 last 0.0992 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4-332368 | kv3_pv_v4 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-419819 | kv3_pv_v4n | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_2_route | 2.7 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-600776 | kv3_pv_v6 | 3_3_place_gp | 1.1 | overflow best 0.0992 last 0.0992 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-422592 | kv3_pv_v6n | 3_3_place_gp | 1.1 | overflow best 0.1834 last 0.1834 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7-628502 | kv3_pv_v7 | 3_3_place_gp | 1.1 | overflow best 0.5045 last 0.5045 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.1 | last meaningful line 4.5 h ago (97/97 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 7.4 | last meaningful line 1.3 h ago (8989/8989 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 7.9 | last meaningful line 0.1 h ago (1187/1187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.6 | overflow best 0.2951 last 0.3769 rows 505 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-1622266-12353 | 1622266 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 2_1_floorplan | 2.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (257/260 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3352096 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (220/220 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-glue-3168437 | glue | 5_2_route | 3.3 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2187165 | slw_st_a_v2 | pregrt_ff_hold | 1.0 | repair_TNS best 5928.6 last 5928.6 rows 23 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2265352 | slw_st_a_v2 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2266443 | slw_st_a_v2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8008/8008 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2631030-26149 | 2631030 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-2856516-27320 | 2856516 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2908301-3502 | 2908301 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 7.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1362754 | s2eco-dp_kv3_pv_v6ne | - | 4.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t36-2687274 | s2eco-dp_ot_s81sl_leaf__t36 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2906283 | s2eco-dp_slw_su_c | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2888757_short_c4f5c83a8d | so_2888757_short_c4f5c83a8d | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3674877_pg_63521 | so_3674877_pg_63521 | pg_check | 1.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3707841 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.1 | last meaningful line 1.3 h ago (341/1348 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 11.7 | last meaningful line 0.3 h ago (122/122 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-231634 | ot_s81sl_leaf__t47 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1445/1445 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | abstract_exact | 12.5 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | ot-rb-50640-0-digest | ot-rb-50640-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-222416-6879 | 222416 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-276920-13757 | 276920 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3006881 | s2eco-dp_kv3_pc | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 7.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 8.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1755514 | s2eco-dp_sle_fw_v3 | route | 1.7 | last meaningful line 0.1 h ago (434/434 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-1758962 | s2eco-dp_sle_stm_v2 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781712 | s2wide_1781712 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1501469_ff_61406 | so_1501469_ff_61406 | abstract_exact | 1.9 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | so_1501469_tt_61406 | so_1501469_tt_61406 | abstract_exact | 1.9 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | so_15863_short_96729bdc8e | so_15863_short_96729bdc8e | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3257795_ff_5493 | so_3257795_ff_5493 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_3257795_tt_5493 | so_3257795_tt_5493 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_3615251_ff_61079 | so_3615251_ff_61079 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_3615251_tt_61079 | so_3615251_tt_61079 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_36880_ff_70348 | so_36880_ff_70348 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1962/1962 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_36880_tt_70348 | so_36880_tt_70348 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1962/1962 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_391401_ff_86187 | so_391401_ff_86187 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2580/2580 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_391401_tt_86187 | so_391401_tt_86187 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2580/2580 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_4012081_pg_4405 | so_4012081_pg_4405 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_475760_ff_27666 | so_475760_ff_27666 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_475760_tt_27666 | so_475760_tt_27666 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_57473_ff_86305 | so_57473_ff_86305 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_57473_tt_86305 | so_57473_tt_86305 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_810540_short_e432c6fa7d | so_810540_short_e432c6fa7d | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ap-ageom-dsdv_slice_c3x_C__t1_sweep-dump-3457867 | ap-ageom-dsdv_slice_c3x_C__t1_sweep-dump | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2865756 | s2eco-dp_kv3_hg_v1p6 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3496164 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-62584 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 4.9 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 5.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 5.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 11.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 5.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 8.0 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 7.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 8.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 9.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | otc-3326763-17363 | 3326763 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | silly_hellman | silly_hellman | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 11.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc8 | happy_davinci | happy_davinci | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 11.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 9.8 | last meaningful line 6.0 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 12.8 | last meaningful line 0.0 h ago (1487/1487 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 12.7 | last meaningful line 0.0 h ago (623/623 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 1.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 13.2 | last meaningful line 10.8 h ago (100/100 lines) | PROGRESS: computing (1 cores), quiet 10.76 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
