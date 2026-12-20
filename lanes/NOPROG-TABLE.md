# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 10:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'NO-DATA': 32, 'YOUNG': 55, 'KEEP': 62, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 44.2 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 46.2 | last meaningful line 20.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 44.1 | last meaningful line 20.2 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 46.2 | last meaningful line 20.3 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | otc-3900599-8163 | 3900599 | run | 12.5 | last meaningful line 12.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1286626-3862 | 1286626 | run | 12.7 | last meaningful line 12.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 12.7 | last meaningful line 12.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 12.7 | last meaningful line 12.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 23.2 | last meaningful line 21.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 25.7 | grt rounds 16 overflow 10:30545 -> 11:29032 -> 12:31465 -> 13:29561 -> 14:29237 -> 15:28484 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-2860763 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.7675 last 0.7675 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3168159 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3987304 | dsdv_slice_iq_C__t1 | 4_1_cts | 7.0 | last meaningful line 0.0 h ago (9410/9410 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-415931 | dsdv_slice_iq_C__t1 | 5_1_grt | 8.4 | last meaningful line 0.3 h ago (368/1375 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v8-3469025 | kv3_hgi_v8 | 5_2_route | 3.8 | drt_violations best 14255 last 14255 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 3_5_place_dp | 15.3 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2055369 | kv3_hub_Wi | abstract_exact | 14.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2056238 | kv3_hub_Wi | stage1 | 14.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-739585 | kv3_pv_v1n | 5_1_grt | 10.7 | last meaningful line 0.1 h ago (282/282 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1209018 | kv3_pv_v4ne | abstract_exact | 13.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 15.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1036585-0-digest | ot-rb-1036585-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2316906-21402 | 2316906 | 3_5_place_dp | 0.4 | last meaningful line 0.2 h ago (138/138 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2660769-27648 | 2660769 | abstract_exact | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3091517-23325 | 3091517 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3428009-21560 | 3428009 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3573022-4727 | 3573022 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-797029-27888 | 797029 | s2close.queue | 5.1 | last meaningful line 5.0 h ago (8/8 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v6-2865340 | s2eco-dp_kv3_hgi_v6 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2968772_short_80cc3f68b5 | so_2968772_short_80cc3f68b5 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (212/212 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1865659 | dsdv_slice_c1x_C__t1 | abstract_exact | 7.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3547865 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 2.2 | drt_violations best 34698 last 34698 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v7-711352 | kv3_hgi_v7 | 3_3_place_gp | 1.2 | overflow best 0.098 last 0.098 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3-4097115 | kv3_pv_v3 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1997669 | ot_s81sl_leaf__t72 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (9105/9105 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-3886211 | ot_s81sl_leaf__t72 | 5_1_grt | 1.9 | last meaningful line 0.3 h ago (389/1404 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1615017 | ot_s81sl_leaf__t8 | 5_2_route | 3.9 | drt_violations best 107514 last 107514 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2746357 | ot_s81sl_leaf__t8 | 5_2_route | 2.9 | drt_violations best 110447 last 110447 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 4.6 | last meaningful line 1.3 h ago (120/120 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2061140 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 3.5 | last meaningful line 1.0 h ago (103/103 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1032634-8730 | 1032634 | deck_pin | 1.0 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1689725-13710 | 1689725 | check | 0.5 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2406600-5440 | 2406600 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-404842-1225 | 404842 | route | 1.4 | last meaningful line 0.2 h ago (421/421 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-776188 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-663023 | dsdv_slice_c1x_C__t4 | selrange | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3871999 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 1.7 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3484101 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.2 | last meaningful line 0.3 h ago (107/107 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | klegacy-ot_s81sl_ve_m_vpins-312353 | ot_s81sl_ve_m_vpins | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (1595/1689 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 29.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 1.8 | last meaningful line 0.8 h ago (205/205 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-894447-17905 | 894447 | scan | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 4.2 | last meaningful line 0.2 h ago (413/413 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | - | 28.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1303810 | s2eco-dp_kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2405249 | s2eco-dp_kv3_pc_v1 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-3222877 | s2eco-dp_ot_s81sl_leaf__t2 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2173354 | s2eco-dp_ot_s81sl_leaf__t24 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc8 | codex-svclo-t6-m11 | codex-svclo-t6-m11 | grt | 1.9 | last meaningful line 0.5 h ago (52/53 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 1.6 | last meaningful line 1.4 h ago (38/39 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3933174 | svc_hi_dsdv_svc_rs__t5_att | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (1090/1090 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 13.0 | last meaningful line 3.2 h ago (1409/2418 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | ot-rb-162917-0-check | ot-rb-162917-0-check | check | 0.5 | last meaningful line 0.1 h ago (11447/11447 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1-3334912 | s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-1985421 | s2eco-dp_ot_s81sl_leaf__t26 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | codex-svchi-dplall1 | codex-svchi-dplall1 | stats | 0.4 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | codex-svchi-dplall6 | codex-svchi-dplall6 | stats | 0.4 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2148448 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.8 | overflow best 0.703 last 0.8308 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-2146548 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 1.8 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3105606 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.6 | overflow best 0.3902 last 0.3902 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | ot-rb-3460289-0-check | ot-rb-3460289-0-check | check | 0.2 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2793733-5538 | 2793733 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3565425-26510 | 3565425 | stage2_queue.signoff-census | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3617585-12906 | 3617585 | check | 0.0 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v5n-546480 | s2eco-dp_kv3_pv_v5n | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | sleepy_albattani | sleepy_albattani | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2757621_ff_69907 | so_2757621_ff_69907 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2757621_tt_69907 | so_2757621_tt_69907 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3435245_ff_97236 | so_3435245_ff_97236 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3435245_tt_97236 | so_3435245_tt_97236 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3637090_short_c7f6245cea | so_3637090_short_c7f6245cea | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | suspicious_bartik | suspicious_bartik | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3859835-12419 | 3859835 | s2close.queue | 2.3 | last meaningful line 2.3 h ago (61/61 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 23.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3852373 | s2eco-dp_kv3_pc_v1 | - | 7.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-1395416 | s2eco-dp_ot_s81sl_leaf__t17 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2437316 | s2eco-dp_ot_s81sl_leaf__t5 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-2781385 | s2eco-dp_ot_s81sl_leaf__t61 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-667693 | col_h10_r0_p1__t1 | 3_5_place_dp | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-1189068 | col_h10_r0_p1__t1 | 4_1_cts | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-1417623 | col_h10_r0_p1__t1 | 3_5_place_dp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-938377 | col_h10_r0_p1__t1 | 4_1_cts | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-313011-9181 | 313011 | merged_12 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-313296-20809 | 313296 | merged_0 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-340608-4918 | 340608 | merged_13 | 1.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-362554-27568 | 362554 | merged_12 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 106.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-3176668-25088 | 3176668 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-2067641 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-111048 | s2eco-dp_col_h10_r2__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-1565115 | s2eco-dp_col_h10_r2__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-212037 | s2eco-dp_col_h9_r0_p4__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-511199 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv6398a5b7-2607906 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv7808008f-3412096 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv9da72aa7-3343751 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-3784993 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-3275218 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-3888872 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvea45abf3-3273585 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv36da905c-993618 | s2eco-dp_col_h9_r1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv467913cc-201742 | s2eco-dp_col_h9_r2__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv9e92407b-1310014 | s2eco-dp_col_h9_r2__t1 | - | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2879761_ff_17111 | so_2879761_ff_17111 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2879761_tt_17111 | so_2879761_tt_17111 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3129156_ff_21872 | so_3129156_ff_21872 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3129156_tt_21872 | so_3129156_tt_21872 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2658439-20704 | 2658439 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2977286 | s2eco-dp_col_h10_r0_p1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pv07945c1e-2928962 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2503789 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3022200-2042 | 3022200 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3287219-1003 | 3287219 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3776815-17131 | 3776815 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1410946 | s2eco-dp_col_h10_r1__t1 | - | 21.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2023868 | s2eco-dp_col_h10_r1__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-2516617 | s2eco-dp_col_h9_r0_p6__t1 | - | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 16.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe-2057084 | s2eco-dp_col_h9_r1__t1 | - | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pve273b259-4069494 | s2eco-dp_col_h9_r1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-83354 | s2eco-dp_col_h9_r1__t1 | - | 1.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-232933 | s2eco-dp_col_h9_r1__t1 | - | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2385720 | s2eco-dp_col_h9_r2__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-32669 | s2eco-dp_col_h9_r2__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-2925254 | s2eco-dp_col_h9_r2__t1 | - | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-3817209 | s2eco-dp_col_h9_r2__t1 | - | 20.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-183641 | s2eco-dp_col_h9_r2__t1 | - | 19.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3418957 | s2eco-dp_col_h9_r2__t1 | - | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-956851 | s2eco-dp_col_h9_r2__t1 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-3980398 | s2eco-dp_col_h9_r2__t1 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-501060 | s2eco-dp_col_h9_r2__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2061429_short_b79e8957e3 | so_2061429_short_b79e8957e3 | scan | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 14.4 | last meaningful line 0.1 h ago (172/172 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-412904 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.8 | last meaningful line 7.2 h ago (1398/2417 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3657065-5098 | 3657065 | full | 8.8 | last meaningful line 8.0 h ago (651/651 lines) | PROGRESS: computing (1 cores), quiet 8 h < 12 h: silence is not a stall while the CPU work |  |
| epyc9 | klegacy-ot_s81sl_xrt1_rf1-2994444 | ot_s81sl_xrt1_rf1 | 5_1_grt | 0.7 | repair_TNS best 0 last 0 rows 194 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | klegacy-ot_s81sl_xrt1_rf1-2994444-lec | ot_s81sl_xrt1_rf1 | 5_1_grt | 0.6 | repair_TNS best 0 last 0 rows 194 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | klegacy-ot_s81sl_xrt3_rf1-2994961 | ot_s81sl_xrt3_rf1 | 5_1_grt | 0.7 | repair_TNS best 0 last 0 rows 144 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-1307977 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 8.8 | last meaningful line 8.8 h ago (14/14 lines) | PROGRESS: computing (2.75 cores), quiet 8.76 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
