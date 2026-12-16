# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 88, 'NO-DATA': 26, 'KEEP': 24, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 37.0 | overflow best 0.217 last 0.4018 rows 6233 | before-window best 0.217, window best 0.3793 | NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 37.1 | overflow best 0.2268 last 0.507 rows 4744 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 12.1 | last meaningful line 12.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 24.6 | last meaningful line 20.1 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 12.3 | grt rounds 2 overflow 5:20600 -> 10:11909 | GRT-LABEL: DESIGN-FAIL: overflow 11909 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4n-1579792 | kv3_pv_v4n | 5_1_grt | 4.0 | grt rounds 1 overflow 5:61891 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3485910 | dsdv_slice_c1x_C__t4 | 5_1_grt | 5.1 | grt rounds 3 overflow 5:32097 -> 10:20370 -> 15:18660 | GRT-LABEL: DESIGN-FAIL: overflow 20370 at round 10 > 1000 |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-2956324 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.2 | grt rounds 3 overflow 5:63616 -> 10:24905 -> 15:10855 | GRT-LABEL: DESIGN-FAIL: overflow 24905 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3292176 | cbf_q01 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3301109 | coll_core | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (11764/11764 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-25252 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (342/1347 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 11.7 | drt_violations best 116331 last 116331 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 10.9 | last meaningful line 0.5 h ago (450/451 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2889409 | kv3_pv_v3e | 5_1_grt | 1.7 | last meaningful line 0.3 h ago (341/1348 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-2912600 | kv3_pv_v3e | 5_1_grt | 1.7 | last meaningful line 0.8 h ago (42/42 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2884129 | kv3_pv_v4ne | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_2_route | 4.1 | last meaningful line 0.3 h ago (402/403 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-3023840 | sle_st_a_v2 | 5_2_route | 3.3 | drt_violations best 231 last 231 rows 12 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3093302 | sle_su_c | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (9172/9172 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8702/8702 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 9.3 | last meaningful line 5.5 h ago (87/87 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 10.0 | last meaningful line 0.1 h ago (337/351 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 9.8 | last meaningful line 0.5 h ago (157/157 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 9.7 | last meaningful line 0.3 h ago (156/156 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 10.0 | last meaningful line 4.0 h ago (1516/2523 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 9.9 | last meaningful line 4.0 h ago (1514/2522 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3339102_ff_26348 | so_3339102_ff_26348 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | so_3339102_tt_26348 | so_3339102_tt_26348 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.5 | last meaningful line 1.5 h ago (249/253 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 4_1_cts | 5.0 | last meaningful line 2.2 h ago (8391/8391 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (372/373 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6-3587616 | kv3_pv_v6 | 5_1_grt | 1.1 | last meaningful line 0.2 h ago (357/1372 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t29-12803 | ot_s81sl_leaf__t29 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3631002 | ot_s81sl_leaf__t7 | 5_1_grt | 1.0 | last meaningful line 0.7 h ago (320/1339 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-3652805 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.0 | overflow best 0.6419 last 0.6419 rows 20 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-610180 | ot_s81sl_leaf__t72 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3632732 | ot_s81sl_leaf__t8 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-437239-30305 | 437239 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-210668 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_511926_ff_20087 | so_511926_ff_20087 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_511926_tt_20087 | so_511926_tt_20087 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-357928 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.7 | last meaningful line 1.0 h ago (340/1349 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2800394 | dsdv_slice_c1x_C__t1 | selrange | 1.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.6 | overflow best 0.4922 last 0.4922 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3192941 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (339/340 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 2_1_floorplan | 3.1 | last meaningful line 2.5 h ago (1423/1423 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3198772 | kv3_hub_Wi | 3_5_place_dp | 4.2 | last meaningful line 0.3 h ago (172/172 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-100170 | kv3_pv_v1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | abstract_exact | 11.8 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-673991 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7117 last 0.7117 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-605927 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-150891 | kv3_pv_v2e | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-339489 | kv3_pv_v2ne | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6192 last 0.6192 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3-3247357 | kv3_pv_v3 | 3_3_place_gp | 0.9 | overflow best 0.5151 last 0.5151 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3e-426584 | kv3_pv_v3e | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7673 last 0.7673 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3ne-447300 | kv3_pv_v3ne | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7229 last 0.7229 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v4-332368 | kv3_pv_v4 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-419819 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1395 last 0.1395 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6-600776 | kv3_pv_v6 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.832 last 0.832 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-422592 | kv3_pv_v6n | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7543 last 0.7543 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7-628502 | kv3_pv_v7 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6578 last 0.6578 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 6.6 | last meaningful line 4.0 h ago (97/97 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 6.9 | last meaningful line 0.8 h ago (8989/8989 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 7.1 | overflow best 0.2951 last 0.4776 rows 448 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-1207469-12189 | 1207469 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1622266-12353 | 1622266 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2320995-10608 | 2320995 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3927653-2847 | 3927653 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.5 h ago (145/145 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (257/258 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3352096 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (7214/7214 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-glue-3168437 | glue | 5_2_route | 2.8 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 12.2 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2187165 | slw_st_a_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7983/7983 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2265352 | slw_st_a_v2 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (1339/1396 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2266443 | slw_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7908/7908 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2631030-26149 | 2631030 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2688893-23419 | 2688893 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2811460-29268 | 2811460 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2811461-23667 | 2811461 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 7.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1362754 | s2eco-dp_kv3_pv_v6ne | - | 4.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2906283 | s2eco-dp_slw_su_c | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2888757_short_c4f5c83a8d | so_2888757_short_c4f5c83a8d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3674877_pg_63521 | so_3674877_pg_63521 | pg_check | 1.2 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 12.2 | last meaningful line 1.8 h ago (375/1384 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3707841 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 2.6 | last meaningful line 0.8 h ago (341/1346 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 11.2 | last meaningful line 0.8 h ago (120/120 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | abstract_exact | 12.0 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-3595961-21066 | 3595961 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3604582-12500 | 3604582 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-3006881 | s2eco-dp_kv3_pc | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2467555 | s2eco-dp_kv3_pv_v6e | - | 7.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 7.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 11.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-4162697 | s2eco-dp_ot_s81sl_leaf__t6 | s2close.queue | 3.5 | last meaningful line 3.5 h ago (1/1 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_fw_v3-1755514 | s2eco-dp_sle_fw_v3 | route | 1.2 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-1758962 | s2eco-dp_sle_stm_v2 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781712 | s2wide_1781712 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1501469_ff_61406 | so_1501469_ff_61406 | abstract_exact | 1.4 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_1501469_tt_61406 | so_1501469_tt_61406 | abstract_exact | 1.4 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_3257795_ff_5493 | so_3257795_ff_5493 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3257795_tt_5493 | so_3257795_tt_5493 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3285901_ff_8949 | so_3285901_ff_8949 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2545/2545 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3285901_tt_8949 | so_3285901_tt_8949 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (2545/2545 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3615251_ff_61079 | so_3615251_ff_61079 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3615251_tt_61079 | so_3615251_tt_61079 | s2close.queue | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_810540_ff_58016 | so_810540_ff_58016 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | so_810540_tt_58016 | so_810540_tt_58016 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-2587241-1651 | 2587241 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2587242-17485 | 2587242 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3496164 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-62584 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 4.4 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 3_5_place_dp | 4.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 5.0 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 11.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | distracted_heisenberg | distracted_heisenberg | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-926683 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 1.9 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 4.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 6.0 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | nifty_pasteur | nifty_pasteur | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t5-3268890 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 7.5 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 7.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 7.6 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | ecstatic_payne | ecstatic_payne | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 11.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc8 | pedantic_colden | pedantic_colden | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 11.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-cbf_q00__cl870de686-3050307 | cbf_q00 | 5_1_grt | 1.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 12.3 | last meaningful line 0.3 h ago (1373/1373 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_1_grt | 2.2 | grt_overflow best 0 last 194 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 5_1_grt | 12.5 | last meaningful line 6.8 h ago (1516/2526 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.7 | last meaningful line 10.3 h ago (100/100 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
