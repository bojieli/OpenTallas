# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 130, 'NO-DATA': 32, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 12}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 12.1 | last meaningful line 11.0 h ago (56/487 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc7 | otc-2214154-15584 | 2214154 | route | 7.4 | last meaningful line 7.3 h ago (58/103 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORT-ONLY: lane-own kit (CODEX-K decides; never  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | tt_setup_repair | 5.5 | last meaningful line 0.0 h ago (488/488 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -339.66 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:49460 -> 10:21005 | GRT-LABEL: DESIGN-FAIL: overflow 21005 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 9.3 | grt rounds 2 overflow 5:4739 -> 10:3458 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | otc-2195365-11651 | 2195365 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:7036 -> 10:1444 | GRT-LABEL: DESIGN-FAIL: overflow 1444 at round 10 > 1000 |  |
| epyc7 | otc-784045-29263 | 784045 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:7036 -> 10:1444 | GRT-LABEL: DESIGN-FAIL: overflow 1444 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 9.2 | grt rounds 2 overflow 5:45684 -> 10:43946 | GRT-LABEL: DESIGN-FAIL: overflow 43946 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:6417 -> 10:1289 | GRT-LABEL: DESIGN-FAIL: overflow 1289 at round 10 > 1000 |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:61196 -> 10:38114 | GRT-LABEL: DESIGN-FAIL: overflow 38114 at round 10 > 1000 |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:43945 -> 10:30881 | GRT-LABEL: DESIGN-FAIL: overflow 30881 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | pregrt_ff_hold | 7.1 | repair_TNS best 43330.7 last 43330.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | pregrt_ff_hold | 7.1 | repair_TNS best 122821 last 122821 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_2_route | 7.3 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 2.5 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 7.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1b-1307329 | eco2-eco1b | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco5r2-1005881 | eco2-eco5r2 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1229742-3961 | 1229742 | 5_1_grt | 5.6 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1842670-19430 | 1842670 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 1.0 | repair_Remaining best 322144 last 322144 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2502913-22481 | 2502913 | job | 0.5 | last meaningful line 0.0 h ago (569/569 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2503555-21769 | 2503555 | openroad | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 7.2 | last meaningful line 0.1 h ago (1290/1290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3421337-22117 | 3421337 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (287/1294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3436761-9490 | 3436761 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-923629-3152 | 923629 | fresh_final | 2.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 3.0 | last meaningful line 0.3 h ago (1297/1298 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | so_2120627_tt_32882 | so_2120627_tt_32882 | merged_gds_drc | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_5_place_dp | 7.3 | last meaningful line 0.3 h ago (192/192 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_5_place_dp | 7.3 | last meaningful line 0.3 h ago (222/222 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 11.7 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | pregrt_ff_hold | 9.2 | repair_TNS best 15619.3 last 15619.3 rows 426 | YOUNG: current repair table younger than 2 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | 5_2_route | 11.5 | last meaningful line 0.1 h ago (284/284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | postcts_gate_FF | 12.3 | last meaningful line 0.1 h ago (1880/1880 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-3519780 | sle_su_l1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | postcts_gate_FF | 12.8 | last meaningful line 0.3 h ago (1633/1633 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | eco2-base-3199321 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 3.1 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-138005-25829 | 138005 | retry-route | 4.1 | last meaningful line 0.4 h ago (527/527 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-1919075-2618 | 1919075 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1998556-9743 | 1998556 | 5_2_route | 2.1 | drt_violations best 13739 last 13739 rows 3 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2397056-11286 | 2397056 | independent-launch | 1.6 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2423748-27493 | 2423748 | fresh_final | 1.6 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2693619-15414 | 2693619 | 5_2_route | 1.2 | drt_violations best 1781 last 1781 rows 3 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2963076-6985 | 2963076 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-306220-9559 | 306220 | - | 7.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3308264-5922 | 3308264 | fresh_final | 0.3 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3544650-343 | 3544650 | independent-launch | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3555643-9269 | 3555643 | independent-launch | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3592784-24571 | 3592784 | witness_parent | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-579639-8268 | 579639 | drt | 3.7 | last meaningful line 0.2 h ago (351/351 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-818754-28110 | 818754 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_2_route | 13.1 | last meaningful line 0.0 h ago (1153/1153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-780335 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (10149/10149 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 3.6 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | 5_2_route | 4.8 | drt_violations best 42112 last 42112 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_2_route | 12.1 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_2_route | 13.0 | drt_violations best 92447 last 92447 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_2_route | 13.0 | drt_violations best 92939 last 92939 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 11.1 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | tt_setup_repair | 2.9 | repair_Violations best 2599 last 2599 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 4_1_cts | 3.0 | repair_Viol best 4136 last 4136 rows 1182 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 6.7 | overflow best 0.2924 last 0.5457 rows 198 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | eco2-base-3224369 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1183298-17911 | 1183298 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1539320-27994 | 1539320 | inc | 3.2 | last meaningful line 2.5 h ago (230/253 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-1620847-32297 | 1620847 | detail-launch | 3.2 | last meaningful line 1.0 h ago (631/631 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-1756553-5796 | 1756553 | 5_2_route | 3.1 | drt_violations best 881 last 881 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 3.1 | last meaningful line 0.5 h ago (305/306 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-2285270-32610 | 2285270 | 3_5_place_dp | 2.9 | last meaningful line 2.8 h ago (51/51 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-2602978-26451 | 2602978 | 5_2_route | 4.3 | last meaningful line 0.3 h ago (303/304 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | detail-launch | 5.1 | last meaningful line 0.2 h ago (831/831 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | detail-launch | 5.0 | last meaningful line 0.2 h ago (704/704 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | hat_gate_before_FF | 1.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 54.4 | last meaningful line 0.3 h ago (1309/1310 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | 5_1_grt | 13.6 | last meaningful line 0.3 h ago (1181/1181 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 13.6 | last meaningful line 0.2 h ago (1287/2294 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 13.6 | last meaningful line 1.8 h ago (1290/2338 lines) | YOUNG: evidence 2.5 h < 6 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | postcts_gate_TT | 7.2 | last meaningful line -0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 13.1 | drt_violations best 120491 last 120491 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3123572 | col_h9_r2__t1 | 5_1_grt | 1.8 | last meaningful line 1.2 h ago (1353/2394 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 6.1 | last meaningful line 0.1 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-4140345 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 3.2 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.ctl-324818 | r8c9.ctl | 3_5_place_dp | 3.0 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.opt-424117 | r8c9.opt | 3_5_place_dp | 2.9 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (8754/8754 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.5 | last meaningful line 2.5 h ago (50/50 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.4 | last meaningful line 1.0 h ago (49/49 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 6.5 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3560328 | svc_hi_dsdv_svc_rs__t4 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-3023962 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | ecoshort-odb_ci3__hbm__q_spb1 | ecoshort-odb_ci3__hbm__q_spb1 | ci4__qwen_compute__sle_fw_v3 | 0.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1291002-11868 | 1291002 | drt-resume | 2.6 | last meaningful line 0.2 h ago (293/293 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-1341610-20761 | 1341610 | cor_g | 0.5 | last meaningful line 0.3 h ago (155/194 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1676783-28066 | 1676783 | detail_retry | 2.5 | last meaningful line 0.2 h ago (307/307 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-2144935-28760 | 2144935 | v_short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2546329-29541 | 2546329 | drt-resume | 2.0 | last meaningful line 0.3 h ago (289/289 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-3764780-18440 | 3764780 | job | 1.5 | last meaningful line 0.1 h ago (399/399 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 11.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3863055-27113 | 3863055 | detail-launch | 1.4 | last meaningful line 0.1 h ago (317/317 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | pregrt_ff_hold | 7.2 | repair_TNS best 48027.7 last 48027.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 6.5 | last meaningful line 0.5 h ago (1314/1315 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 13.7 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.2 h < 6 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 3.1 | last meaningful line -0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.2 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 7.2 | last meaningful line 1.8 h ago (55/55 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 7.1 | last meaningful line 0.8 h ago (54/54 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1267353 | hd_lep0N | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5158 last 0.5158 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-1130193 | hd_lep0N_h | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 4.5 | last meaningful line 2.5 h ago (56/62 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2334242 | kv3_hg_v1p2 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (7601/7601 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | pregrt_ff_hold | 8.8 | repair_TNS best 21708.7 last 21708.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763825 | ot_s81sl_leaf__t74 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2032718 | ot_s81sl_leaf__t74 | 3_3_place_gp | 2.9 | overflow best 0.1986 last 0.1986 rows 220 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (1886/1918 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | tt_setup_repair | 6.1 | repair_TNS best 747.673 last 747.673 rows 238 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (2369/2375 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 1.7 | last meaningful line 0.3 h ago (16001/16001 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 13.6 | drt_violations best 104253 last 104253 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (9246/9246 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (8857/8857 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.2 | last meaningful line 1.5 h ago (98/98 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-4092474 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.4 | repair_Remaining best 69358 last 69358 rows 322 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 6.8 | last meaningful line 2.3 h ago (87/87 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | ecoshort-odb_ci3__hbm__vsN1 | ecoshort-odb_ci3__hbm__vsN1 | ci4__qwen_compute__sle_fw_v3 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-1405499-31813 | 1405499 | TT | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1420658-19283 | 1420658 | FF | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1430981-17519 | 1430981 | FF | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1440623-9884 | 1440623 | FF | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1466550-31115 | 1466550 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1491658-20179 | 1491658 | TT | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2061143-11545 | 2061143 | detail-launch | 2.8 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-231392-156 | 231392 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2687956-17811 | 2687956 | detail-launch | 2.4 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-2695921-31639 | 2695921 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 3.9 | last meaningful line 0.1 h ago (716/716 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-3980473-14262 | 3980473 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | codex-g3-geometry-2713743 | codex-g3-geometry | direct | 1.5 | last meaningful line 0.8 h ago (209/218 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-3314770 | cbf_q00_s2 | 3_3_place_gp | 1.0 | overflow best 0.1135 last 0.1135 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5398/5398 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5420/5420 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | abstract_exact | 4.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 13.3 | last meaningful line 0.8 h ago (296/297 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 3.0 | last meaningful line 0.8 h ago (297/298 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1655006 | sle_ctl | 3_3_place_gp | 2.4 | overflow best 0.0988 last 0.0988 rows 91 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-slw_hc2__cla3497502__cl16607c7a-1479398 | slw_hc2 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | eco2-base-291400 | eco2-base | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1179181-21324 | 1179181 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (5905/5905 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 6.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 6.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 6.3 | drt_violations best 149537 last 149537 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel2 | otc-2093343-9648 | 2093343 | 3_3_place_gp | 1.9 | overflow best 0.0987 last 0.0987 rows 44 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | otc-2100204-15669 | 2100204 | detail | 2.0 | last meaningful line 0.6 h ago (295/295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | otc-2202396-28893 | 2202396 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 5.6 | last meaningful line 0.3 h ago (263/263 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | otc-2819110-18053 | 2819110 | detail | 1.4 | last meaningful line 0.6 h ago (295/295 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-2819877-17194 | 2819877 | lec | 1.4 | LEC last write 1.4 h ago | YOUNG: evidence 1.4 h < 6 h |  |
| intel2 | otc-2987181-3147 | 2987181 | detail | 1.3 | last meaningful line 0.3 h ago (293/293 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-3119148-30308 | 3119148 | 3_3_place_gp | 1.2 | overflow best 0.0987 last 0.0987 rows 44 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | otc-3234913-5949 | 3234913 | 3_3_place_gp | 1.1 | overflow best 0.6408 last 0.6408 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | otc-665319-7204 | 665319 | detail | 3.1 | last meaningful line 0.4 h ago (301/301 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | route | 6.7 | last meaningful line 0.5 h ago (503/503 lines) | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 21.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | postcts_gate_FF | 2.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-1886385-32533 | 1886385 | flow_retry | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1039853 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 0 last 0 rows 521 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 7.4 | grt_hold_TNS best 6.781 last 6.781 rows 15 | before-window best 37914.6, window best 6.781 | PROGRESS: grt_hold_TNS improved 100.0 % in window |  |
| epyc7 | dpkit-ot_s81_bftile__t1-573202 | ot_s81_bftile__t1 | pregrt_ff_hold | 0.3 | repair_TNS best 0 last 0 rows 33 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 11.4 | drt_violations best 328226 last 328226 rows 4 | before-window best 451611, window best 328226 | PROGRESS: drt_violations improved 27.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2750889 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 0 last 0 rows 918 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1006 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 7.3 | last meaningful line 0.1 h ago (1446/1446 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 6.4 | last meaningful line 0.8 h ago (103/104 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 13.7 | last meaningful line 0.0 h ago (3563/3563 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | hat_gate_before_TT | 7.7 | last meaningful line 0.3 h ago (37/37 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_1_grt | 2.3 | grt_overflow best 0 last 14 rows 2 | PROGRESS: grt_overflow reached 0 |  |
