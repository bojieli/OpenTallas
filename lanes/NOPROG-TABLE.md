# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 4, 'YOUNG': 58, 'NO-DATA': 33, 'KEEP': 18, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 39.5 | overflow best 0.217 last 0.4963 rows 6555 | before-window best 0.217, window best 0.3757 | NO-PROGRESS: overflow best 0.3757 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 39.6 | overflow best 0.2268 last 0.493 rows 5013 | before-window best 0.2268, window best 0.3881 | NO-PROGRESS: overflow best 0.3881 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 14.6 | last meaningful line 14.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 9.6 | overflow best 0.2951 last 0.4542 rows 716 | before-window best 0.3003, window best 0.2951 | NO-PROGRESS: overflow best 0.2951 vs 0.3003 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.2 | last meaningful line 12.8 h ago (100/100 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-SVC-HI-RELAUNCH dec |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-25252 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:31539 -> 10:22421 | GRT-LABEL: DESIGN-FAIL: overflow 22421 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v3e-2912600 | kv3_pv_v3e | 5_1_grt | 4.2 | grt rounds 1 overflow 5:112302 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pv_v4ne-2884129 | kv3_pv_v4ne | 5_1_grt | 4.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3707841 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:28919 -> 10:21185 | GRT-LABEL: DESIGN-FAIL: overflow 21185 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3006766 | cbf_q00 | 5_2_route | 4.1 | drt_violations best 106903 last 106903 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3292176 | cbf_q01 | 5_2_route | 3.9 | drt_violations best 60681 last 60681 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-3301109 | coll_core | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 5_2_route | 13.4 | drt_violations best 117127 last 117127 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-1235775 | kv3_pv_v5 | 5_2_route | 6.6 | drt_violations best 98697 last 98697 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3093302 | sle_su_c | 4_1_cts | 4.1 | last meaningful line 0.2 h ago (9507/9507 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 4_1_cts | 3.9 | last meaningful line 0.3 h ago (8905/8905 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1616546 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 11.8 | last meaningful line 0.0 h ago (12209/12209 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 12.5 | last meaningful line 2.5 h ago (352/1358 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-842062 | s2eco-dp_kv3_hub_Wo | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl23f6a148-2466977 | s2eco-dp_kv3_pc_v1 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.0 | last meaningful line 4.0 h ago (249/257 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-3544422 | dsdv_slice_c3x_C__t1 | 5_1_grt | 7.5 | last meaningful line 1.0 h ago (372/1378 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_C__t1-3427765 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.6 | last meaningful line 2.5 h ago (372/1382 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-1381942-7779 | 1381942 | shorts | 1.9 |  | NO-DATA: empty log |  |
| epyc13 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-3015202 | s2eco-dp_kv3_pc | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2800394 | dsdv_slice_c1x_C__t1 | 5_1_grt | 3.6 | last meaningful line 1.3 h ago (287/1295 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-29810 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 1.0 h ago (128/128 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1411402 | dsdv_slice_c1x_C__t6 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (3596/3596 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3192941 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.1 | last meaningful line 2.5 h ago (339/1349 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_2_place_iop | 5.6 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4057553 | kv3_hub_Wi | 4_1_cts | 1.9 | last meaningful line 0.3 h ago (12181/12181 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1163453 | kv3_pv_v1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6804/6804 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | abstract_exact | 14.3 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-1637636 | kv3_pv_v12 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6623/6623 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-605927 | kv3_pv_v1n | 3_3_place_gp | 3.1 | overflow best 0.0987 last 0.0987 rows 40 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-978884 | kv3_pv_v2e | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (316/1325 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-1629198 | kv3_pv_v2ne | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6301/6301 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-1097614 | kv3_pv_v3 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (9633/9634 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2124960 | kv3_pv_v3e | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3ne-1998506 | kv3_pv_v3ne | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4-441122 | kv3_pv_v4 | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (284/1297 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5n-302846 | kv3_pv_v5n | 5_2_route | 4.7 | last meaningful line 0.3 h ago (396/397 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (8106/8106 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-2229138 | kv3_pv_v7 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-1694469 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.5 h ago (281/281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-1838536 | ot_s81sl_leaf__t72 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (201/201 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1933394 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 9.1 | last meaningful line -0.0 h ago (11620/11620 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1027843 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 9.4 | last meaningful line 1.0 h ago (1335/2342 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-3576408 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 9.9 | last meaningful line 1.5 h ago (1327/2336 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3580917-6906 | 3580917 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-668619 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 4.1 | overflow best 0.2976 last 0.3577 rows 220 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 4.8 | last meaningful line 2.5 h ago (257/264 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3352096 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.2 | last meaningful line 1.8 h ago (341/1349 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-glue-3168437 | glue | generate_abstract | 5.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2187165 | slw_st_a_v2 | postcts_gate_FF | 3.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2265352 | slw_st_a_v2 | abstract_exact_cuts | 2.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__cl9f076a5c-2266443 | slw_st_a_v2 | 5_2_route | 2.9 | drt_violations best 10337 last 10337 rows 2 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1097730 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 3.8 | last meaningful line 1.8 h ago (1449/2453 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-1481409-8795 | 1481409 | abstract_exact_cuts | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2908301-3502 | 2908301 | s2close.queue | 2.4 | last meaningful line 2.3 h ago (12/12 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3005747 | s2eco-dp_kv3_pc_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv-3576545 | s2eco-dp_kv3_pv | - | 9.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v5e-988009 | s2eco-dp_kv3_pv_v5e | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_1154446_short_af942f010d | so_1154446_short_af942f010d | generate_abstract | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1367644_ff_74554 | so_1367644_ff_74554 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1367644_tt_74554 | so_1367644_tt_74554 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1817268_ff_40292 | so_1817268_ff_40292 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_1817268_tt_40292 | so_1817268_tt_40292 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_837125_ff_76880 | so_837125_ff_76880 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_837125_tt_76880 | so_837125_tt_76880 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3305129-0-digest | ot-rb-3305129-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2896305-8331 | 2896305 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3528985-3629 | 3528985 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N_w-700693 | s2eco-dp_hd_lep0N_w | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2159952 | s2eco-dp_kv3_pc_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8f64f1de3-2401714 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-2444459 | s2eco-dp_kv3_pv_v8 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v8-4187086 | s2eco-dp_kv3_pv_v8 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3074295 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3635687 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-2342738 | s2eco-dp_ot_s81sl_leaf__t6 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-675121 | s2eco-dp_slw_stm_v1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1501469_ff_61406 | so_1501469_ff_61406 | s2close.queue | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | so_1501469_tt_61406 | so_1501469_tt_61406 | s2close.queue | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | so_2557661_ff_99628 | so_2557661_ff_99628 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_2557661_tt_99628 | so_2557661_tt_99628 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_2601301_ff_86927 | so_2601301_ff_86927 | sta | 0.7 | last meaningful line 0.1 h ago (105534/105534 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_2601301_tt_86927 | so_2601301_tt_86927 | sta | 0.7 | last meaningful line 0.1 h ago (107292/107292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_3233824_ff_26980 | so_3233824_ff_26980 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3233824_tt_26980 | so_3233824_tt_26980 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3705956_ff_53740 | so_3705956_ff_53740 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2032/2032 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3705956_tt_53740 | so_3705956_tt_53740 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2032/2032 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2508059_ff_43131 | so_2508059_ff_43131 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_2508059_tt_43131 | so_2508059_tt_43131 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3950116 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 7.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 7.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 13.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 7.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2446454 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.5 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 10.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 9.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 10.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 11.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 13.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 13.8 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 5_2_route | 14.2 | drt_violations best 116331 last 116331 rows 1 | before-window best 116331, window best 116331 | PROGRESS: drt_violations: active iteration at 47230 < best completed total 116331 (in-iter |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 4_1_cts | 12.3 | last meaningful line 0.2 h ago (165/165 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 4_1_cts | 12.2 | last meaningful line 0.1 h ago (163/163 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 5_1_grt | 12.5 | last meaningful line 6.5 h ago (1516/2526 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 5_1_grt | 12.4 | last meaningful line 6.5 h ago (1514/2524 lines) | PROGRESS: computing (0.96 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 14.8 | last meaningful line 0.3 h ago (1553/1553 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-765028 | kv3_pv_v4n | 5_1_grt | 1.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 14.7 | last meaningful line 0.0 h ago (826/826 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 4_1_cts | 13.7 | last meaningful line 0.4 h ago (127/127 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
