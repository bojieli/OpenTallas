# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'NO-DATA': 29, 'YOUNG': 64, 'KEEP': 59, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 46.0 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 47.9 | last meaningful line 20.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 45.9 | last meaningful line 20.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 47.9 | last meaningful line 20.3 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-1286626-3862 | 1286626 | run | 14.5 | last meaningful line 14.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 14.5 | last meaningful line 14.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 14.5 | last meaningful line 14.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 30.6 | last meaningful line 27.0 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 27.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 24.9 | last meaningful line 21.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 21.6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 27.5 | grt rounds 16 overflow 10:30545 -> 11:29032 -> 12:31465 -> 13:29561 -> 14:29237 -> 15:28484 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-2860763 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 3.5 | last meaningful line 0.8 h ago (49/49 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3168159 | dsdv_slice_iq_C__t1 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3987304 | dsdv_slice_iq_C__t1 | 5_1_grt | 8.8 | last meaningful line 0.5 h ago (368/1377 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-415931 | dsdv_slice_iq_C__t1 | 5_1_grt | 10.2 | last meaningful line 2.0 h ago (368/1387 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v8-3469025 | kv3_hgi_v8 | 6_report | 5.6 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 3_5_place_dp | 17.0 | last meaningful line 1.8 h ago (165/165 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-739585 | kv3_pv_v1n | 5_1_grt | 12.5 | last meaningful line 1.3 h ago (411/1422 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 16.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2316906-21402 | 2316906 | 3_5_place_dp | 2.2 | last meaningful line 1.8 h ago (138/138 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-484043-32279 | 484043 | clock_census | 0.1 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-813040-15753 | 813040 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-790821 | s2eco-dp_ot_s81sl_leaf__t7 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_1895826_ff_77973 | so_1895826_ff_77973 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_1895826_tt_77973 | so_1895826_tt_77973 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_2958567_ff_29436 | so_2958567_ff_29436 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_2958567_tt_29436 | so_2958567_tt_29436 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_3339285_ff_75562 | so_3339285_ff_75562 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3339285_tt_75562 | so_3339285_tt_75562 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_4028299_ff_50383 | so_4028299_ff_50383 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (3/3 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | so_4028299_tt_50383 | so_4028299_tt_50383 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (3/3 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-2388608 | bk_sel__t2 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (361/363 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (393/394 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1865659 | dsdv_slice_c1x_C__t1 | abstract_exact | 9.2 | last meaningful line 0.7 h ago (7/7 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3547865 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_3_fillcell | 3.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-4097115 | kv3_pv_v3 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (408/1417 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-168802 | ot_s81sl_leaf__t72 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (385/385 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1615017 | ot_s81sl_leaf__t8 | 5_2_route | 5.6 | drt_violations best 107514 last 107514 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2746357 | ot_s81sl_leaf__t8 | 5_2_route | 4.6 | drt_violations best 110447 last 110447 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2061140 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.2 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-308964-23061 | 308964 | dispatch | 0.5 | last meaningful line 0.5 h ago (69/69 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-404842-1225 | 404842 | route | 3.1 | last meaningful line 0.1 h ago (487/487 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-453553-24767 | 453553 | geo | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-776188 | dsdv_slice_c1x_C__t3 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-663023 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (5471/5471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3871999 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (436/438 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2007407 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (12619/12619 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 30.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1620850-27161 | 1620850 | check | 0.8 | last meaningful line 0.1 h ago (11796/11796 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1923741-22243 | 1923741 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1953770-23631 | 1953770 | check | 0.4 | last meaningful line 0.0 h ago (11790/11790 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2210660-26938 | 2210660 | watch-gen | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 3.6 | last meaningful line 0.2 h ago (256/256 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 6.0 | last meaningful line 1.2 h ago (416/417 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-749660-32651 | 749660 | s2close.queue | 0.5 | last meaningful line 0.1 h ago (95/95 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1303810 | s2eco-dp_kv3_pc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2405249 | s2eco-dp_kv3_pc_v1 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-3222877 | s2eco-dp_ot_s81sl_leaf__t2 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | codex-svclo-t6-m11 | codex-svclo-t6-m11 | grt | 3.6 | last meaningful line 1.2 h ago (56/57 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 3.4 | last meaningful line 3.2 h ago (38/39 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-coll_ftm-3658940 | coll_ftm | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (263/278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_turn_a-3657446 | hd_turn_a | 5_2_route | 0.2 | drt_violations best 731 last 731 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_io_ft-3675019 | kv3_io_ft | 5_1_grt | 0.1 | last meaningful line 0.1 h ago (263/278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1722931 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 14.7 | last meaningful line 5.0 h ago (1409/2420 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2837004 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.7 | repair_Viol best 4031 last 4031 rows 953 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | ot-rb-2349602-0-check | ot-rb-2349602-0-check | check | 1.0 | last meaningful line 0.0 h ago (11526/11526 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1715139-22712 | 1715139 | route | 1.1 | last meaningful line 0.1 h ago (262/262 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3820915-18901 | 3820915 | checkflat1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-459987-3960 | 459987 | route | 1.3 | last meaningful line 0.1 h ago (392/392 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1-3667240 | s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3591586_ff_16492 | so_3591586_ff_16492 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3591586_tt_16492 | so_3591586_tt_16492 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | codex-svchi-dpl22 | codex-svchi-dpl22 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2148448 | dsdv_slice_c1x_C__t6 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (8867/8867 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-2146548 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (9191/9191 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3105606 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 2.3 | last meaningful line 1.3 h ago (71/71 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3847568 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | infallible_chatelet | infallible_chatelet | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | klegacy-ot_s81sl_xrt1_rf1-2994444 | ot_s81sl_xrt1_rf1 | generate_abstract | 2.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | klegacy-ot_s81sl_xrt3_rf1-2994961 | ot_s81sl_xrt3_rf1 | 5_2_route | 2.4 | drt_violations best 2732 last 2732 rows 3 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | otc-1666817-14994 | 1666817 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2729396-7216 | 2729396 | cktrial | 0.1 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2767820-25368 | 2767820 | run | 0.0 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-2792932 | s2eco-dp_kv3_pv_v3ne | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v5n-546480 | s2eco-dp_kv3_pv_v5n | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3565267 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | romantic_edison | romantic_edison | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | sleepy_albattani | sleepy_albattani | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 25.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-1801809 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3859663 | s2eco-dp_ot_s81sl_leaf__t15 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-167006 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2437316 | s2eco-dp_ot_s81sl_leaf__t5 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-132756 | s2eco-dp_ot_s81sl_leaf__t61 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-667693 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-1189068 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-1417623 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-938377 | col_h10_r0_p1__t1 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-802278-25193 | 802278 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-927297-11859 | 927297 | def | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 108.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-2067641 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-4186479 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-111048 | s2eco-dp_col_h10_r2__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-4032377 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-212037 | s2eco-dp_col_h9_r0_p4__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-511199 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv6398a5b7-2607906 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-126368 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-3784993 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-1298792 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-3888872 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvea45abf3-3273585 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv36da905c-993618 | s2eco-dp_col_h9_r1__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-3826296 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv467913cc-201742 | s2eco-dp_col_h9_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1204797_ff_91979 | so_1204797_ff_91979 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1204797_tt_91979 | so_1204797_tt_91979 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_849955_short_b3f21f6dbb | so_849955_short_b3f21f6dbb | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_930751_short_175a84dba2 | so_930751_short_175a84dba2 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2977286 | s2eco-dp_col_h10_r0_p1__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2635434 | s2eco-dp_col_h9_r0_p3__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-2595957 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2614058_ff_11544 | so_2614058_ff_11544 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2614058_tt_11544 | so_2614058_tt_11544 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1526851-2157 | 1526851 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3022200-2042 | 3022200 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3660296-8258 | 3660296 | s2close.queue | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3776815-17131 | 3776815 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1855345 | s2eco-dp_col_h10_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2023868 | s2eco-dp_col_h10_r1__t1 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 13.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-2516617 | s2eco-dp_col_h9_r0_p6__t1 | - | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 18.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe-2057084 | s2eco-dp_col_h9_r1__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-3286919 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-83354 | s2eco-dp_col_h9_r1__t1 | - | 3.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-232933 | s2eco-dp_col_h9_r1__t1 | - | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2385720 | s2eco-dp_col_h9_r2__t1 | - | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-32669 | s2eco-dp_col_h9_r2__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-2925254 | s2eco-dp_col_h9_r2__t1 | - | 10.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-3817209 | s2eco-dp_col_h9_r2__t1 | - | 21.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-183641 | s2eco-dp_col_h9_r2__t1 | - | 21.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3418957 | s2eco-dp_col_h9_r2__t1 | - | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-956851 | s2eco-dp_col_h9_r2__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-3980398 | s2eco-dp_col_h9_r2__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 16.2 | last meaningful line 0.0 h ago (12325/12325 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (129/129 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-412904 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 10.5 | last meaningful line 9.0 h ago (1398/2417 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3657065-5098 | 3657065 | full | 10.6 | last meaningful line 9.8 h ago (651/651 lines) | PROGRESS: computing (1 cores), quiet 9.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-slice_station__t12-3673955 | slice_station__t12 | 5_1_grt | 0.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-1307977 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 10.6 | last meaningful line 10.5 h ago (14/14 lines) | PROGRESS: computing (1.18 cores), quiet 10.51 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
