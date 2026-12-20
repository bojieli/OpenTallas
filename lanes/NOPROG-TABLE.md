# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 09:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'NO-DATA': 19, 'YOUNG': 57, 'KEEP': 62, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 42.7 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 44.7 | last meaningful line 20.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 42.6 | last meaningful line 20.2 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 44.6 | last meaningful line 20.3 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 27.3 | last meaningful line 26.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 26.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 21.7 | last meaningful line 20.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 24.2 | grt rounds 15 overflow 9:33542 -> 10:30545 -> 11:29032 -> 12:31465 -> 13:29561 -> 14:29237 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-2860763 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3168159 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8751 last 0.8881 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3987304 | dsdv_slice_iq_C__t1 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (9197/9197 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-415931 | dsdv_slice_iq_C__t1 | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (9416/9416 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v8-3469025 | kv3_hgi_v8 | 5_2_route | 2.3 | drt_violations best 112372 last 112372 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 3_5_place_dp | 13.8 | last meaningful line 2.0 h ago (82/82 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2055369 | kv3_hub_Wi | abstract_exact_cuts | 13.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2056238 | kv3_hub_Wi | generate_abstract | 13.1 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2805563 | kv3_pv_v4n | abstract_exact | 7.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1209018 | kv3_pv_v4ne | 6_report | 12.0 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 13.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-1481245-1736 | 1481245 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2608766-12604 | 2608766 | abstract_exact_cuts | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3498953-4621 | 3498953 | result | 0.0 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3500579-30938 | 3500579 | abstract_exact_cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3552941-273 | 3552941 | base.ot_s81_sstn_payload536 | 0.0 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3561920-10144 | 3561920 | base.ot_s81_sstn_payload536 | 0.0 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3569313-13761 | 3569313 | base.ot_s81_sstn_payload536 | 0.0 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-797029-27888 | 797029 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (8/8 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v6-2865340 | s2eco-dp_kv3_hgi_v6 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_3052015_short_535ed8c183 | so_3052015_short_535ed8c183 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1865659 | dsdv_slice_c1x_C__t1 | 6_report | 6.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-4097115 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (569/569 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-3886211 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.4 | overflow best 0.6326 last 0.6326 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1615017 | ot_s81sl_leaf__t8 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (399/400 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2746357 | ot_s81sl_leaf__t8 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (393/394 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 3.1 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2061140 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-214356-11776 | 214356 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4121056-6353 | 4121056 | run | 0.3 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-4165154-27938 | 4165154 | check | 0.2 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | qc337-all13-private-place | qc337-all13-private-place | whole | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3871999 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.2 | repair_Viol best 4031 last 4031 rows 759 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3484101 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (588/588 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 27.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 0.3 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4006342-21145 | 4006342 | scan | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3e-2259048 | kv3_pv_v3e | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (280/280 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 2.7 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2405249 | s2eco-dp_kv3_pc_v1 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-3222877 | s2eco-dp_ot_s81sl_leaf__t2 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2173354 | s2eco-dp_ot_s81sl_leaf__t24 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc7 | so_3549423_short_0b884f725e | so_3549423_short_0b884f725e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | codex-svclo-t6-m11 | codex-svclo-t6-m11 | grt | 0.4 | last meaningful line 0.1 h ago (44/45 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 0.1 | last meaningful line 0.1 h ago (35/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 11.5 | last meaningful line 1.7 h ago (1409/2416 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-2981255-25323 | 2981255 | hd_host_e.drc | 0.3 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3190000-5787 | 3190000 | sta | 0.2 | last meaningful line -0.0 h ago (23095/23095 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3190713-9633 | 3190713 | sta | 0.2 | last meaningful line -0.0 h ago (26491/26491 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3328032-16408 | 3328032 | source | 0.1 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3335482-23274 | 3335482 | stage2_queue.signoff-census | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3338567-18130 | 3338567 | sta | 0.1 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3341550-23419 | 3341550 | sta | 0.1 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3344162-2481 | 3344162 | sta | 0.1 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3383789-10420 | 3383789 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2148448 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-2146548 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-410999 | s2eco-dp_kv3_pv_v3n | - | 5.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v5n-546480 | s2eco-dp_kv3_pv_v5n | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-951867 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1088165 | s2eco-dp_ot_s81sl_leaf__t56 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_683253_short_62a658e89f | so_683253_short_62a658e89f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1396361-5046 | 1396361 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3859835-12419 | 3859835 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (61/61 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 21.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3852373 | s2eco-dp_kv3_pc_v1 | - | 6.3 |  | NO-DATA: no log found |  |
| intel2 | so_3275093_short_5d085c2346 | so_3275093_short_5d085c2346 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_3565908_short_71ec51ae9b | so_3565908_short_71ec51ae9b | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-170101-4098 | 170101 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-174802-3318 | 174802 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-177954-19814 | 177954 | landing | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-199511-30103 | 199511 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 105.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-3150067 | s2eco-dp_col_h10_r0_p4__t1 | - | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-111048 | s2eco-dp_col_h10_r2__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-1565115 | s2eco-dp_col_h10_r2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2073628 | s2eco-dp_col_h9_r0_p2__t1 | - | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p3__t1__cl31d0dc4b-4061030 | s2eco-dp_col_h9_r0_p3__t1 | - | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-212037 | s2eco-dp_col_h9_r0_p4__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-511199 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv6398a5b7-2607906 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv7808008f-3412096 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv9da72aa7-3343751 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-3784993 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-3275218 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-3888872 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvea45abf3-3273585 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv36da905c-993618 | s2eco-dp_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv47efee8f-2353414 | s2eco-dp_col_h9_r1__t1 | - | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-709096 | s2eco-dp_col_h9_r1__t1 | - | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv467913cc-201742 | s2eco-dp_col_h9_r2__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv9e92407b-1310014 | s2eco-dp_col_h9_r2__t1 | - | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_399830_short_a92762c642 | so_399830_short_a92762c642 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_651410_short_fe0ee74f2c | so_651410_short_fe0ee74f2c | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2995604-19531 | 2995604 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2439625 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pv07945c1e-659325 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2019901_short_4ffd76826c | so_2019901_short_4ffd76826c | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2177408_pg_61647 | so_2177408_pg_61647 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1410946 | s2eco-dp_col_h10_r1__t1 | - | 20.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2023868 | s2eco-dp_col_h10_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-3815773 | s2eco-dp_col_h9_r0_p1__t1 | - | 18.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-2516617 | s2eco-dp_col_h9_r0_p6__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe-2057084 | s2eco-dp_col_h9_r1__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pve273b259-4069494 | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-83354 | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-232933 | s2eco-dp_col_h9_r1__t1 | - | 8.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-2385720 | s2eco-dp_col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-32669 | s2eco-dp_col_h9_r2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-2925254 | s2eco-dp_col_h9_r2__t1 | - | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-3817209 | s2eco-dp_col_h9_r2__t1 | - | 18.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-183641 | s2eco-dp_col_h9_r2__t1 | - | 18.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3418957 | s2eco-dp_col_h9_r2__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-956851 | s2eco-dp_col_h9_r2__t1 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-3980398 | s2eco-dp_col_h9_r2__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-501060 | s2eco-dp_col_h9_r2__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1234544_ff_53865 | so_1234544_ff_53865 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1234544_tt_53865 | so_1234544_tt_53865 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_154527_ff_97977 | so_154527_ff_97977 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_154527_tt_97977 | so_154527_tt_97977 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3434107_short_3884a9f574 | so_3434107_short_3884a9f574 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v1n-739585 | kv3_pv_v1n | 4_1_cts | 9.2 | last meaningful line 0.2 h ago (15444/15444 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 12.9 | last meaningful line 0.1 h ago (156/156 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-3900599-8163 | 3900599 | macros_only_0 | 11.0 | last meaningful line 0.0 h ago (190/190 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3547865 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 0.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-412904 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 7.3 | last meaningful line 5.7 h ago (1398/2415 lines) | PROGRESS: log still growing |  |
| epyc14 | klegacy-ot_s81sl_ve_m_vpins-3782981 | ot_s81sl_ve_m_vpins | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | klegacy-ot_s81sl_ve_m_vpins-3782981-lec | ot_s81sl_ve_m_vpins | 4_1_cts | 0.1 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | otc-1286626-3862 | 1286626 | run | 11.2 | last meaningful line 11.1 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 11.08 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-1288898-4136 | 1288898 | run | 11.2 | last meaningful line 11.1 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 11.08 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-1294245-29267 | 1294245 | run | 11.2 | last meaningful line 11.1 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 11.07 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-3657065-5098 | 3657065 | full | 7.3 | last meaningful line 6.5 h ago (651/651 lines) | PROGRESS: computing (1 cores), quiet 6.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc8 | otc-1998950-20683 | 1998950 | stage2_queue.signoff-census | 11.6 | last meaningful line 11.5 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 11.51 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-1307977 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 7.3 | last meaningful line 7.3 h ago (14/14 lines) | PROGRESS: computing (2.48 cores), quiet 7.26 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
