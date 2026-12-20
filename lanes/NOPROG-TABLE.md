# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 02:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'GRT-LABEL': 2, 'YOUNG': 44, 'NO-DATA': 15, 'KEEP': 76, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 36.5 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 38.4 | last meaningful line 20.2 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 36.4 | last meaningful line 20.2 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 38.4 | last meaningful line 20.2 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 41.6 | last meaningful line 20.2 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 21.1 | last meaningful line 20.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 15.4 | last meaningful line 15.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-1240516 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 15.0 | last meaningful line 14.8 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (KV-PV-STRAP decides; ne |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-ot_s81sl_leaf__t72-177187 | ot_s81sl_leaf__t72 | 5_1_grt | 1.3 | grt rounds 2 overflow 5:59351 -> 10:17191 | GRT-LABEL: DESIGN-FAIL: overflow 17191 at round 10 > 1000 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 18.0 | grt rounds 13 overflow 7:42223 -> 8:40347 -> 9:33542 -> 10:30545 -> 11:29032 -> 12:31465 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-415931 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 0.7 | overflow best 0.7234 last 0.8618 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi_v6-171814 | kv3_hgi_v6 | 5_2_route | 4.6 | drt_violations best 123 last 123 rows 17 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v8-4149077 | kv3_hgi_v8 | postplace_setup | 0.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 3_3_place_gp | 7.5 | overflow best 0.0994 last 0.0994 rows 96 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2055369 | kv3_hub_Wi | 5_2_route | 6.8 | last meaningful line 0.3 h ago (417/418 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2056238 | kv3_hub_Wi | 5_2_route | 6.8 | last meaningful line 0.3 h ago (417/418 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-739585 | kv3_pv_v1n | 4_1_cts | 3.0 | last meaningful line 0.8 h ago (117/117 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2805563 | kv3_pv_v4n | 5_2_route | 1.4 | last meaningful line 0.3 h ago (384/385 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1209018 | kv3_pv_v4ne | 5_2_route | 5.7 | drt_violations best 107750 last 107750 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (82/82 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1761329-4538 | 1761329 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3900599-8163 | 3900599 | parent_only_0 | 4.8 | last meaningful line 0.3 h ago (1978/1978 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-2345098 | s2eco-dp_ot_s81sl_leaf__t7 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-4150249 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.3 h ago (71/71 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-1254609 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.3 | last meaningful line 0.1 h ago (587/587 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1025102 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.5 | overflow best 0.2443 last 0.2443 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3904491 | ot_s81sl_leaf__t8 | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (389/1408 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-412904 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (1252/1252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-869712-11127 | 869712 | run | 4.4 | last meaningful line 4.3 h ago (3/3 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 21.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1286626-3862 | 1286626 | run | 5.0 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | otc-1288898-4136 | 1288898 | run | 5.0 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | otc-1294245-29267 | 1294245 | run | 5.0 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | otc-3657065-5098 | 3657065 | full | 1.1 | last meaningful line 0.3 h ago (651/651 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-sle_su_l1__clc6d66f5b-3951066 | s2eco-sle_su_l1 | route | 0.6 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-520505-0-check | ot-rb-520505-0-check | check | 1.0 | last meaningful line 0.1 h ago (2982/2982 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2173684-30172 | 2173684 | stage2_queue.signoff-census | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-789598 | s2eco-dp_ot_s81sl_leaf__t2 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | so_762347_ff_36481 | so_762347_ff_36481 | stage2_queue.signoff-census | 0.8 | last meaningful line 0.7 h ago (103/103 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_762347_tt_36481 | so_762347_tt_36481 | stage2_queue.signoff-census | 0.8 | last meaningful line 0.7 h ago (103/103 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 5.2 | last meaningful line 3.5 h ago (15254/15254 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-146409-31006 | 146409 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1998950-20683 | 1998950 | stage2_queue.signoff-census | 5.4 | last meaningful line 5.3 h ago (10/10 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_gunit__t1-961424 | s2eco-dp_gunit__t1 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_kv_leaf__t1-2645598 | s2eco-dp_ot_s81sl_kv_leaf__t1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v5n-1101040 | kv3_pv_v5n | abstract_exact | 15.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-235946-21637 | 235946 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-3779870 | s2eco-dp_ot_s81sl_leaf__t56 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1880700_short_5980fcbd60 | so_1880700_short_5980fcbd60 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_188889_ff_97287 | so_188889_ff_97287 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_188889_tt_97287 | so_188889_tt_97287 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-dsdv_slice_iq_C__t1-3788608-711903 | ap-render-dpkit-dsdv_slice_iq_C__t1-3788608 | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ap-render-physloop-cong-ctl-3645752-718750 | ap-render-physloop-cong-ctl-3645752 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-3981949 | dsdv_slice_c1x_C__t10 | 5_1_grt | 19.9 | last meaningful line 1.5 h ago (364/1373 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2318687 | dsdv_slice_c1x_C__t5 | 5_1_grt | 20.5 | last meaningful line 4.3 h ago (366/1385 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-2207720 | dsdv_slice_c1x_C__t8 | 5_1_grt | 20.5 | last meaningful line 3.8 h ago (371/1390 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2374900 | dsdv_slice_c3x_C__t1 | 5_1_grt | 20.5 | last meaningful line 3.5 h ago (367/1380 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-3576192 | dsdv_slice_kv512_C__t1 | 5_1_grt | 20.0 | last meaningful line 4.3 h ago (373/1388 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-4063940 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 19.9 | last meaningful line 4.0 h ago (368/1383 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | otc-1407601-5139 | 1407601 | stage2_queue.signoff-census | 1.1 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 15.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3852373 | s2eco-dp_kv3_pc_v1 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-1307977 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 1.1 | last meaningful line 1.0 h ago (14/14 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 99.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-3151059-24561 | 3151059 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-1739687 | s2eco-dp_col_h10_r2__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-1841638 | s2eco-dp_col_h10_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2073628 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p3__t1__cl31d0dc4b-4061030 | s2eco-dp_col_h9_r0_p3__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-1180533 | s2eco-dp_col_h9_r0_p4__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-4076376 | s2eco-dp_col_h9_r0_p4__t1 | - | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-2039896 | s2eco-dp_col_h9_r0_p5__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv6398a5b7-524870 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv9da72aa7-660432 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-371900 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-544753 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-952508 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvea45abf3-250018 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2468511 | s2eco-dp_col_h9_r1__t1 | - | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv36da905c-1183007 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv47efee8f-2353414 | s2eco-dp_col_h9_r1__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-709096 | s2eco-dp_col_h9_r1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-715726 | s2eco-dp_col_h9_r2__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv467913cc-201742 | s2eco-dp_col_h9_r2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv9e92407b-1310014 | s2eco-dp_col_h9_r2__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvf390b1f5-24655 | s2eco-dp_col_h9_r2__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3205799 | dsdv_slice_c1x_C__t4 | sdc_lint | 1.0 |  | KEEP: t4_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t4 live-plan bas |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3854388 | dsdv_slice_c1x_C__t4 | 5_1_grt | 7.0 |  | KEEP: t4_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t4 live-plan bas |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-3659458 | s2eco-dp_col_h10_r0_p1__t1 | - | 13.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd8c0565f-2271259 | s2eco-dp_col_h10_r0_p4__t1 | - | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-3370797 | s2eco-dp_col_h10_r2__t1 | s2close.queue | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3616688 | s2eco-dp_col_h9_r0_p3__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4108910d-1361023 | s2eco-dp_col_h9_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1364740 | s2eco-dp_col_h9_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1546728 | s2eco-dp_col_h9_r1__t1 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc22584f3-1219238 | s2eco-dp_col_h9_r1__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_4192627_ff_99710 | so_4192627_ff_99710 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_4192627_tt_99710 | so_4192627_tt_99710 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3740674 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.0 |  | KEEP: t3_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t3 live-plan bas |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-581680 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.0 |  | KEEP: t3_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t3 live-plan bas |  |
| epyc9 | otc-56142-11404 | 56142 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pv07945c1e-3770029 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-3133377 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2523330 | s2eco-dp_col_h10_r1__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__cl8b686b3e-3747117 | s2eco-dp_col_h10_r2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__clac068e56-2839897 | s2eco-dp_col_h10_r2__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3653349 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-3895386 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv2f96c04f-922221 | s2eco-dp_col_h9_r1__t1 | - | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-554523 | s2eco-dp_col_h9_r1__t1 | - | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-4171239 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_4167981_pg_37212 | so_4167981_pg_37212 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-501573-14176 | 501573 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1410946 | s2eco-dp_col_h10_r1__t1 | - | 14.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2111720 | s2eco-dp_col_h10_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-3815773 | s2eco-dp_col_h9_r0_p1__t1 | - | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3395908 | s2eco-dp_col_h9_r0_p2__t1 | - | 13.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3949814 | s2eco-dp_col_h9_r0_p2__t1 | - | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-2516617 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-1889018 | s2eco-dp_col_h9_r1__t1 | - | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-232933 | s2eco-dp_col_h9_r1__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-623481 | s2eco-dp_col_h9_r2__t1 | - | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-3865471 | s2eco-dp_col_h9_r2__t1 | - | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-2925254 | s2eco-dp_col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-3817209 | s2eco-dp_col_h9_r2__t1 | - | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-183641 | s2eco-dp_col_h9_r2__t1 | - | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3408483 | s2eco-dp_col_h9_r2__t1 | - | 13.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-1109369 | s2eco-dp_col_h9_r2__t1 | - | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-1888122 | s2eco-dp_col_h9_r2__t1 | - | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_94239_tt_61971 | so_94239_tt_61971 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-1784013-11347 | 1784013 | run | 7.3 | last meaningful line 7.3 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v3e-3002386 | s2eco-dp_kv3_pv_v3e | s2close.queue | 11.4 | last meaningful line 11.3 h ago (12/12 lines) | PROGRESS: computing (5.3 cores), quiet 11.26 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | otc-3047543-14311 | 3047543 | stage2_queue.signoff-census | 8.9 | last meaningful line 8.8 h ago (7/7 lines) | PROGRESS: computing (0.99 cores), quiet 8.77 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
