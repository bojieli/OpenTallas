# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 53, 'NO-DATA': 18, 'KEEP': 83, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 31.0 | last meaningful line 20.1 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 32.9 | last meaningful line 20.1 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 30.9 | last meaningful line 20.1 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 32.9 | last meaningful line 20.1 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 36.1 | last meaningful line 20.2 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 15.6 | last meaningful line 15.0 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3band | closurekv-hold-v3band | pre_CLOSUREKV_v3 | 12.1 | last meaningful line 10.8 h ago (534/534 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| epyc8 | closurekv-hold-v3reband-m11 | closurekv-hold-v3reband-m11 | marker_keeper | 9.9 | last meaningful line 9.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 9.9 | last meaningful line 9.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 12.5 | grt rounds 11 overflow 5:52028 -> 6:47238 -> 7:42223 -> 8:40347 -> 9:33542 -> 10:30545 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 2_1_floorplan | 2.0 | last meaningful line 1.7 h ago (1431/1431 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2055369 | kv3_hub_Wi | 4_1_cts | 1.3 | last meaningful line 0.2 h ago (12071/12071 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2056238 | kv3_hub_Wi | 4_1_cts | 1.3 | last meaningful line 0.2 h ago (12048/12048 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-455199 | kv3_pv_v1n | 3_3_place_gp | 1.9 | overflow best 0.3368 last 0.5777 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1209018 | kv3_pv_v4ne | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (52/52 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N_w-994193 | s2eco-dp_hd_lep0N_w | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_894210_short_e931f7ab62 | so_894210_short_e931f7ab62 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | sqh2-hold | sqh2-hold | resign | 0.4 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | cdbpilot2-t10_A-1534337 | cdbpilot2-t10_A | pilot_grt | 2.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-2424519 | dsdv_slice_c1x_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (355/1364 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-2386404 | dsdv_slice_iq_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.8 h ago (359/1370 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-1569994 | kv3_pv_v3 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2112310 | kv3_pv_v3 | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-1578643 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 6.7 | last meaningful line 4.8 h ago (1402/2417 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | ot-rb-3501757-0-check | ot-rb-3501757-0-check | check | 0.4 | last meaningful line 0.0 h ago (21417/21417 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1784013-11347 | 1784013 | run | 1.8 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | sqh2-hold | sqh2-hold | run | 0.4 | last meaningful line 0.2 h ago (234/234 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1561284 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 6.1 | last meaningful line 5.3 h ago (364/1383 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 15.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-176398-0-check | ot-rb-176398-0-check | check | 1.3 | last meaningful line 0.4 h ago (15448/15448 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | ot-rb-177341-0-check | ot-rb-177341-0-check | check | 1.3 | last meaningful line 0.1 h ago (15377/15377 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | ot-rb-276143-0-check | ot-rb-276143-0-check | check | 1.1 | last meaningful line 0.1 h ago (15373/15373 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-4004223-8273 | 4004223 | route | 1.9 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2144219 | s2eco-dp_ot_s81sl_leaf__t25 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t65-3561181 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t66-3400733 | s2eco-dp_ot_s81sl_leaf__t66 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc14 | so_786430_pg_19264 | so_786430_pg_19264 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sqh2-hold | sqh2-hold | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v3-1512332 | kv3_pv_v3 | 5_1_grt | 1.9 | last meaningful line 1.0 h ago (410/1425 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-178545 | kv3_pv_v4n | 5_1_grt | 2.7 | last meaningful line 0.3 h ago (406/1419 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-450438 | kv3_pv_v4n | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (358/1365 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-935835 | s2eco-dp_kv3_pc_v1 | stage2_queue.signoff-census | 4.8 | last meaningful line 4.8 h ago (10/10 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v3e-3002386 | s2eco-dp_kv3_pv_v3e | s2close.queue | 5.9 | last meaningful line 5.8 h ago (12/12 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-3944875 | s2eco-dp_ot_s81sl_leaf__t24 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t34-3030672 | s2eco-dp_ot_s81sl_leaf__t34 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | so_1092714_short_b54cb295e3 | so_1092714_short_b54cb295e3 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-4189049 | dsdv_slice_c1x_C__t1 | 5_1_grt | 12.6 | last meaningful line 0.5 h ago (365/1374 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | postplace_setup | 34.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1089016-0-check | ot-rb-1089016-0-check | check | 0.3 | last meaningful line 0.0 h ago (11287/11287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-909890-0-check | ot-rb-909890-0-check | check | 0.5 | last meaningful line 0.1 h ago (11300/11300 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1045701-17981 | 1045701 | stage2_queue.signoff-census | 0.3 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3047543-14311 | 3047543 | stage2_queue.signoff-census | 3.4 | last meaningful line 3.3 h ago (7/7 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_gunit__t1-961424 | s2eco-dp_gunit__t1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_1037592_short_63b1b95d6f | so_1037592_short_63b1b95d6f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_762879_short_b51de867b8 | so_762879_short_b51de867b8 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5n-1101040 | kv3_pv_v5n | 5_2_route | 9.7 | drt_violations best 124338 last 124338 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | ot-rb-1032297-0-check | ot-rb-1032297-0-check | check | 0.9 | last meaningful line 0.2 h ago (9157/9157 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | ot-rb-875212-0-check | ot-rb-875212-0-check | check | 1.1 | last meaningful line 0.2 h ago (9157/9157 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1234086 | s2eco-dp_ot_s81sl_leaf__t56 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1615428_ff_76458 | so_1615428_ff_76458 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1615428_tt_76458 | so_1615428_tt_76458 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | sqh2-hold | sqh2-hold | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-4033153 | dsdv_slice_c1x_C__t1 | 5_1_grt | 15.8 | last meaningful line 1.8 h ago (365/1380 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2318687 | dsdv_slice_c1x_C__t5 | 5_1_grt | 15.0 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-2261840 | dsdv_slice_c1x_C__t7 | 5_1_grt | 15.0 | last meaningful line 0.5 h ago (385/389 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-4070157 | dsdv_slice_iq_C__t1 | 5_1_grt | 15.8 | last meaningful line 0.3 h ago (370/372 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-3576192 | dsdv_slice_kv512_C__t1 | 5_1_grt | 14.5 | last meaningful line 0.1 h ago (235/235 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-4063940 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 14.4 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-1259894 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 15.4 | last meaningful line 0.5 h ago (368/1375 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 10.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-2414390 | s2eco-dp_kv3_pc_v1 | stage2_queue.signoff-census | 2.0 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-500642 | s2eco-dp_ot_s81sl_leaf__t16 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-1840473 | s2eco-dp_ot_s81sl_leaf__t17 | stage2_queue.signoff-census | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | sqh2-hold | sqh2-hold | mem_sample | 0.4 | last meaningful line 0.0 h ago (2015/2015 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1819962-5879 | 1819962 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 93.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-1875550-31779 | 1875550 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1875551-13388 | 1875551 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p3__t1__cl31d0dc4b-1340602 | s2eco-dp_col_h9_r0_p3__t1 | - | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-4076376 | s2eco-dp_col_h9_r0_p4__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1678308 | s2eco-dp_col_h9_r0_p5__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv6398a5b7-684935 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-943008 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-858314 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv15cef3f7-230976 | s2eco-dp_col_h9_r1__t1 | - | 8.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv637e5d47-2680113 | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv06a1adf6-3984425 | s2eco-dp_col_h9_r2__t1 | - | 8.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv467913cc-1879041 | s2eco-dp_col_h9_r2__t1 | - | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv7a260fc0-55170 | s2eco-dp_col_h9_r2__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv9e92407b-776578 | s2eco-dp_col_h9_r2__t1 | - | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvd60e699f-1898813 | s2eco-dp_col_h9_r2__t1 | - | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvf390b1f5-1570951 | s2eco-dp_col_h9_r2__t1 | - | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1418260_short_bca78c9d8b | so_1418260_short_bca78c9d8b | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_144804_short_31b2c58f4f | so_144804_short_31b2c58f4f | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3854388 | dsdv_slice_c1x_C__t4 | selrange | 1.5 |  | KEEP: t4_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t4 live-plan bas |  |
| epyc8 | otc-1219987-10841 | 1219987 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-3659458 | s2eco-dp_col_h10_r0_p1__t1 | - | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-501747 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-4152240 | s2eco-dp_col_h9_r0_p3__t1 | - | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv152ea348-1714517 | s2eco-dp_col_h9_r1__t1 | - | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4108910d-3294670 | s2eco-dp_col_h9_r1__t1 | - | 9.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv461b5256-1711925 | s2eco-dp_col_h9_r1__t1 | - | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49f0ba38-4106986 | s2eco-dp_col_h9_r1__t1 | - | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv58f6356d-1712531 | s2eco-dp_col_h9_r1__t1 | - | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv6c1e320a-1714980 | s2eco-dp_col_h9_r1__t1 | - | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1714872 | s2eco-dp_col_h9_r1__t1 | - | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvadb6c679-1715246 | s2eco-dp_col_h9_r1__t1 | - | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-1717607 | s2eco-dp_col_h9_r2__t1 | - | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv1aac64f0-1720960 | s2eco-dp_col_h9_r2__t1 | - | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pve171243a-1721651 | s2eco-dp_col_h9_r2__t1 | - | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1013844_short_c25a83e0d1 | so_1013844_short_c25a83e0d1 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1410429_ff_6148 | so_1410429_ff_6148 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1410429_tt_6148 | so_1410429_tt_6148 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_873162_short_e2dc502416 | so_873162_short_e2dc502416 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_917379_short_def9240988 | so_917379_short_def9240988 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-581680 | dsdv_slice_c1x_C__t3 | selrange | 1.5 |  | KEEP: t3_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t3 live-plan bas |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pv07945c1e-2128113 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-1555519 | s2eco-dp_col_h10_r0_p4__t1 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-3050866 | s2eco-dp_col_h10_r1__t1 | - | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__cl8b686b3e-1353709 | s2eco-dp_col_h10_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__clac068e56-1336612 | s2eco-dp_col_h10_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-1628363 | s2eco-dp_col_h9_r0_p3__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-1844489 | s2eco-dp_col_h9_r0_p3__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p5__t1__pvbca8d846-1617457 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-1353403 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv2f96c04f-922221 | s2eco-dp_col_h9_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv534ef85e-1994974 | s2eco-dp_col_h9_r1__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-554523 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1551721_pg_23241 | so_1551721_pg_23241 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3410904-4298 | 3410904 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1410946 | s2eco-dp_col_h10_r1__t1 | - | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2558240 | s2eco-dp_col_h10_r1__t1 | - | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-3411658 | s2eco-dp_col_h10_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-3815773 | s2eco-dp_col_h9_r0_p1__t1 | - | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3395908 | s2eco-dp_col_h9_r0_p2__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3949814 | s2eco-dp_col_h9_r0_p2__t1 | - | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-3409113 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe-1836667 | s2eco-dp_col_h9_r1__t1 | - | 8.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pve273b259-3583 | s2eco-dp_col_h9_r1__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-1889018 | s2eco-dp_col_h9_r1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-623481 | s2eco-dp_col_h9_r2__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-3865471 | s2eco-dp_col_h9_r2__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-3864543 | s2eco-dp_col_h9_r2__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 8.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-3817209 | s2eco-dp_col_h9_r2__t1 | - | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-183641 | s2eco-dp_col_h9_r2__t1 | - | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3408483 | s2eco-dp_col_h9_r2__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-1109369 | s2eco-dp_col_h9_r2__t1 | - | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-1888122 | s2eco-dp_col_h9_r2__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3934720 | s2eco-dp_col_h9_r2__t1 | - | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 18.4 | drt_violations best 1796 last 2730 rows 23 | before-window best 2093, window best 1796 | PROGRESS: drt_violations improved 14.2 % in window |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-3409093 | s2eco-dp_ot_s81sl_leaf__t2 | stage2_queue.signoff-census | 7.0 | last meaningful line 7.0 h ago (7/7 lines) | PROGRESS: computing (6.34 cores), quiet 7 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1234227 | s2eco-dp_kv3_pv_v3n | s2close.queue | 9.5 | last meaningful line 9.5 h ago (6/6 lines) | PROGRESS: computing (3.66 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-1240516 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 9.5 | last meaningful line 9.3 h ago (6/6 lines) | PROGRESS: computing (5.22 cores), quiet 9.29 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-3981949 | dsdv_slice_c1x_C__t10 | 4_1_cts | 14.4 | last meaningful line 0.2 h ago (7145/7145 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-2207720 | dsdv_slice_c1x_C__t8 | 4_1_cts | 15.0 | last meaningful line 0.0 h ago (8447/8447 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2374900 | dsdv_slice_c3x_C__t1 | 4_1_cts | 15.0 | last meaningful line 0.1 h ago (9444/9444 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3788608 | dsdv_slice_iq_C__t1 | 5_2_route | 12.6 | last meaningful line 4.5 h ago (430/431 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-3832727 | s2eco-dp_ot_s81sl_leaf__t5 | stage2_queue.signoff-census | 6.9 | last meaningful line 6.8 h ago (7/7 lines) | PROGRESS: computing (5.51 cores), quiet 6.77 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
