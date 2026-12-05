# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 2, 'GRT-LABEL': 8, 'YOUNG': 140, 'NO-DATA': 39, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 8}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 9.6 | last meaningful line 8.5 h ago (56/443 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | dpkit-route-2839725 | route | tt_setup_repair | 4.6 | last meaningful line 0.0 h ago (73/73 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -1047.12 ps (< -300, gate TT >= -42); job a | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | otc-1229922-29194 | 1229922 | postcts_gate_FF | 3.1 | last meaningful line 2.3 h ago (40/40 lines) | UNSIGNABLE: tt_setup_keep.log latest setup WNS -323.73 ps (< -300, gate TT >= -42); job age  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 51.9 | grt_overflow best 0 last 897 rows 2 | before-window best 0, window best 897 | NO-PROGRESS: grt_overflow best 897 vs 0 before window: < 2 % in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 11.1 | last meaningful line 6.3 h ago (1287/2330 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 9.6 | grt rounds 1 overflow 5:79583 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:49460 -> 10:21005 | GRT-LABEL: DESIGN-FAIL: overflow 21005 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 6.8 | grt rounds 2 overflow 5:4739 -> 10:3458 | GRT-LABEL: DESIGN-FAIL: overflow 3458 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 5.2 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 6.7 | grt rounds 2 overflow 5:45684 -> 10:43946 | GRT-LABEL: DESIGN-FAIL: overflow 43946 at round 10 > 1000 |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:61196 -> 10:38114 | GRT-LABEL: DESIGN-FAIL: overflow 38114 at round 10 > 1000 |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:43945 -> 10:30881 | GRT-LABEL: DESIGN-FAIL: overflow 30881 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 4.6 | last meaningful line 2.8 h ago (70/107 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | pregrt_ff_hold | 4.6 | repair_TNS best 122821 last 122821 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | postcts_gate_TT | 4.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | hat_gate_before_FF | 5.6 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | tt_setup_repair_grt | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 7.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 4.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1-3534946 | eco2-eco1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco49-3569777 | eco2-eco49 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1229742-3961 | 1229742 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (6120/6120 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2250845-14366 | 2250845 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (3710/3710 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | otc-330478-21049 | 330478 | flow2 | 0.2 | repair_TNS best 111749 last 111749 rows 150 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-3421337-22117 | 3421337 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (6120/6120 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3436761-9490 | 3436761 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4137904-7479 | 4137904 | place-clock-m2 | 0.6 | repair_Violations best 22560 last 22560 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | otc-458539-28971 | 458539 | FF | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-475606-8860 | 475606 | flow | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-479083-22685 | 479083 | detail-launch | 0.0 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | postcts_gate_FF | 0.5 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2557053_pg_41380 | so_2557053_pg_41380 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | so_3965330_pg_25469 | so_3965330_pg_25469 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 9.6 | last meaningful line 1.0 h ago (274/1282 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1039853 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 16 last 16 rows 3 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_3_place_gp | 4.8 | overflow best 0.0975 last 0.0975 rows 88 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_3_place_gp | 4.8 | overflow best 0.0991 last 0.0991 rows 89 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | hat_gate_after_FF | 9.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (2700/2700 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | pregrt_ff_hold | 6.7 | repair_TNS best 3609.68 last 3609.68 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (9913/9914 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-723902 | ot_s81sl_leaf__t12 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9913/9914 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | postcts_gate_TT | 9.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 9.8 | last meaningful line 0.1 h ago (1964/1981 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | postcts_gate_TT | 10.3 | last meaningful line 0.2 h ago (788/788 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1097432-15231 | 1097432 | deck_pin | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 0.6 | last meaningful line 0.1 h ago (195/195 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1283620-28202 | 1283620 | detail-retry | 0.6 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-138005-25829 | 138005 | retry-route | 1.6 | last meaningful line 0.5 h ago (400/400 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1394409-26166 | 1394409 | detail-launch | 0.4 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1589706-27892 | 1589706 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 4.9 | grt_hold_TNS best 2415.14 last 2415.14 rows 9 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-306220-9559 | 306220 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 2.8 | last meaningful line 0.2 h ago (255/255 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-579639-8268 | 579639 | drt | 1.2 | last meaningful line 0.3 h ago (286/286 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-781096-26304 | 781096 | interim-pair | 1.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-818754-28110 | 818754 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1617661_ff_59698 | so_1617661_ff_59698 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | so_1617661_tt_59698 | so_1617661_tt_59698 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 10.6 | last meaningful line 1.5 h ago (1287/2325 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 3_4_place_resized | 4.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | tt_setup_repair_grt | 1.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | postcts_gate_TT | 2.3 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1454500 | ot_s81_bftile__t1 | merged_gds_drc | 2.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | 5_2_route | 9.6 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_2_route | 10.5 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_2_route | 10.5 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | 3_3_place_gp | 0.4 | overflow best 0.5504 last 0.5536 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | tt_setup_repair | 4.2 | repair_Viol best 211 last 211 rows 68 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.2 | overflow best 0.3139 last 0.3443 rows 54 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | kvpch-flat-2363873 | kvpch-flat | run | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvpch-ss2-1803547 | kvpch-ss2 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1537549-17421 | 1537549 | drt-resume | 0.7 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1539320-27994 | 1539320 | inc | 0.7 | last meaningful line 0.0 h ago (230/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1547838-1282 | 1547838 | fresh | 0.7 | last meaningful line 0.5 h ago (157/157 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1620847-32297 | 1620847 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (240/241 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1756553-5796 | 1756553 | 5_2_route | 0.6 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 0.6 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 4.9 | last meaningful line 4.8 h ago (58/95 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-2285270-32610 | 2285270 | 3_5_place_dp | 0.4 | last meaningful line 0.3 h ago (51/51 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2312965-21273 | 2312965 | cor_g | 0.4 | last meaningful line 0.3 h ago (155/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2428035-2997 | 2428035 | 3_5_place_dp | 0.4 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2602978-26451 | 2602978 | 5_2_route | 1.8 | last meaningful line 0.7 h ago (289/290 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3535844-2796 | 3535844 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | export-watch | 2.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-472289-1257 | 472289 | session | 1.1 | last meaningful line 1.0 h ago (2570/2570 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-488832-17543 | 488832 | fresh | 1.1 | last meaningful line 1.0 h ago (143/143 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | export-watch | 2.5 |  | NO-DATA: empty log |  |
| epyc7 | so_2314834_pg_14987 | so_2314834_pg_14987 | signoff | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 11.1 | last meaningful line 0.5 h ago (2349/3521 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | hold_after_tt_grt | 11.1 | last meaningful line -0.0 h ago (1/1 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 10.6 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | tt_setup_repair | 3.0 | repair_TNS best 5509.95 last 5509.95 rows 406 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 1_2_yosys | 3.6 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-4140345 | dsdv_slice_lepw_mus_LP__t2 | postcts_gate_TT | 0.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1638016 | ot_s81sl_leaf__t53 | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.ctl-324818 | r8c9.ctl | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-r8c9.opt-424117 | r8c9.opt | 2_1_floorplan | 0.4 | repair_Viol best 8572 last 8572 rows 1204 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.2947 last 0.2947 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.0 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 4.8 | last meaningful line 0.2 h ago (1329/1329 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | otc-1031098-20488 | 1031098 | inc | 0.2 | last meaningful line 0.0 h ago (75/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1291002-11868 | 1291002 | drt-resume | 0.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3611472-20479 | 3611472 | detail-launch | 1.0 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 9.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-4136590-21751 | 4136590 | probe | 0.7 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 3.9 | last meaningful line 0.8 h ago (95/96 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | codex-ap-final-drc-1205 | codex-ap-final-drc | launch | 0.7 | last meaningful line 0.5 h ago (119/119 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | pregrt_ff_hold | 4.7 | repair_TNS best 48027.7 last 48027.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 4.0 | last meaningful line 0.8 h ago (1304/1305 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 11.2 | repair_Remaining best 69924 last 69924 rows 171 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 11.2 | last meaningful line 3.7 h ago (1287/2335 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 4.7 | repair_Violations best 5804 last 5804 rows 40 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.7 | overflow best 0.1982 last 0.3409 rows 64 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | selrange | 2.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.6 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 3.0 | last meaningful line 0.3 h ago (9509/9509 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-fast_route-3155014 | fast_route | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (9749/9749 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (918/918 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 2.0 | last meaningful line 0.2 h ago (56/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2334242 | kv3_hg_v1p2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | tt_setup_repair | 6.3 | repair_TNS best 7314.91 last 7314.91 rows 319 | YOUNG: evidence 6.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763825 | ot_s81sl_leaf__t74 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.222 last 0.222 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2032718 | ot_s81sl_leaf__t74 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7962 last 0.8461 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | pregrt_ff_hold | 4.8 | repair_TNS best 516805 last 516805 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (7542/7542 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | pregrt_ff_hold | 3.7 | repair_TNS best 548516 last 548516 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 10.9 | last meaningful line 0.0 h ago (290/292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 4.0 | last meaningful line 0.5 h ago (9385/9385 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 3.6 | last meaningful line 0.3 h ago (9550/9550 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | 5_1_grt | 5.1 | last meaningful line -0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 11.1 | last meaningful line 0.6 h ago (299/300 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1468874 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 2.7 | repair_Remaining best 328781 last 328781 rows 51 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.3 | last meaningful line 0.1 h ago (77/77 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | ecoshort-odb_qwen_compute__coll_ft__cl78c7b300 | ecoshort-odb_qwen_compute__coll_ft | odb_qwen_compute__coll_ft__cl78c7b300 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1461573-17493 | 1461573 | retry_census_push | 0.7 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1467954-31627 | 1467954 | retry_census_push | 0.7 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1469131-31996 | 1469131 | early-fresh-launch | 0.7 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1695626-10836 | 1695626 | early-fresh-launch | 0.6 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1742184-9764 | 1742184 | pregrt_ff_hold | 0.5 | repair_TNS best 516805 last 516805 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | otc-1860106-26685 | 1860106 | detail-retry | 0.5 | last meaningful line 0.2 h ago (237/237 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1934785-30009 | 1934785 | corrected-route | 0.4 | last meaningful line 0.1 h ago (244/244 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2061143-11545 | 2061143 | detail-launch | 0.3 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2324666-5978 | 2324666 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 1.4 | last meaningful line 0.1 h ago (312/312 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_1537799_pg_73501 | so_1537799_pg_73501 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | tiles_HEAD-NDR_lit1000_t14_21 | tiles_HEAD-NDR_lit1000_t14_21 | drt | 0.3 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_lit1000_t14_22 | tiles_HEAD-NDR_lit1000_t14_22 | drt | 0.3 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_lit1000_t14_23 | tiles_HEAD-NDR_lit1000_t14_23 | drt | 0.3 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_lit1000_t14_24 | tiles_HEAD-NDR_lit1000_t14_24 | drt | 0.3 | last meaningful line 0.0 h ago (649/649 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_w120_t15_21 | tiles_HEAD-NDR_w120_t15_21 | drt | 0.3 | last meaningful line 0.0 h ago (1117/1117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_w120_t15_22 | tiles_HEAD-NDR_w120_t15_22 | drt | 0.2 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_w120_t15_23 | tiles_HEAD-NDR_w120_t15_23 | drt | 0.2 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_w120_t15_24 | tiles_HEAD-NDR_w120_t15_24 | drt | 0.1 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 5_2_route | 2.4 | last meaningful line 0.1 h ago (257/258 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | postcts_gate_TT | 10.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1179181-21324 | 1179181 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 4.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1413132-8718 | 1413132 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1415346-5911 | 1415346 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1448129-16592 | 1448129 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1451762-9914 | 1451762 | check | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1460090-30042 | 1460090 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 3.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 3.8 | last meaningful line 0.2 h ago (1304/1305 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 3.1 | last meaningful line 0.2 h ago (206/206 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | otc-665319-7204 | 665319 | detail | 0.6 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | so_3966284_ff_50695 | so_3966284_ff_50695 | signoff | 1.3 |  | NO-DATA: empty log |  |
| intel2 | so_3966284_tt_50695 | so_3966284_tt_50695 | signoff | 1.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 18.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_1_grt | 0.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 10.8 | drt_violations best 345 last 406 rows 24 | before-window best 1555, window best 345 | PROGRESS: drt_violations improved 77.8 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 10.2 | drt_violations best 258 last 3024 rows 26 | before-window best 2998, window best 258 | PROGRESS: drt_violations improved 91.4 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 8.9 | drt_violations best 414112 last 414112 rows 3 | before-window best 698685, window best 414112 | PROGRESS: drt_violations improved 40.7 % in window |  |
| epyc7 | otc-2293662-15109 | 2293662 | spread-grt | 0.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 11.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | otc-223752-1105 | 223752 | job | 0.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 4.5 | repair_TNS best 0 last 0 rows 330 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | otc-4137616-32111 | 4137616 | job | 0.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
