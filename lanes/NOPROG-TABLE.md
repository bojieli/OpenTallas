# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 9, 'YOUNG': 121, 'NO-DATA': 39, 'EXCLUDED': 1, 'PROGRESS': 13}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 9.1 | last meaningful line 8.0 h ago (56/442 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 51.4 | last meaningful line 7.0 h ago (1296/2346 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc10 | dpkit-hd_lep0N-2179758 | hd_lep0N | 5_1_grt | 9.1 | grt rounds 1 overflow 5:79583 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-592062-26532 | 592062 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:49460 -> 10:21005 | GRT-LABEL: DESIGN-FAIL: overflow 21005 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | 5_1_grt | 6.3 | grt rounds 2 overflow 5:4739 -> 10:3458 | GRT-LABEL: DESIGN-FAIL: overflow 3458 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:47610 -> 10:37483 | GRT-LABEL: DESIGN-FAIL: overflow 37483 at round 10 > 1000 |  |
| epyc7 | otc-2975613-956 | 2975613 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:61919 -> 10:46101 | GRT-LABEL: DESIGN-FAIL: overflow 46101 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_1_grt | 4.7 | grt rounds 2 overflow 5:6453 -> 10:2766 | GRT-LABEL: DESIGN-FAIL: overflow 2766 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_1_grt | 6.2 | grt rounds 2 overflow 5:45684 -> 10:43946 | GRT-LABEL: DESIGN-FAIL: overflow 43946 at round 10 > 1000 |  |
| epyc9 | otc-70156-20775 | 70156 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:61196 -> 10:38114 | GRT-LABEL: DESIGN-FAIL: overflow 38114 at round 10 > 1000 |  |
| intel2 | otc-564514-32006 | 564514 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:43945 -> 10:30881 | GRT-LABEL: DESIGN-FAIL: overflow 30881 at round 10 > 1000 |  |
| epyc10 | dpkit-KIT-2965096 | KIT | 4_2_tapbal_grt | 4.1 | last meaningful line 2.3 h ago (70/107 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-KIT-2965452 | KIT | tt_setup_repair | 4.1 | repair_TNS best 12206.9 last 12206.9 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2482191 | cbn_q11 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (1780/1780 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kit-1438547 | kit | tt_setup_repair_grt | 5.1 | repair_Remaining best 257326 last 257326 rows 57 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-route-2839725 | route | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (9663/9663 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | eco2-base-303701 | eco2-base | - | 6.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3079227 | eco2-base | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-3970169 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco1-3534946 | eco2-eco1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | eco2-eco49-3569777 | eco2-eco49 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | ecoshort-odb_f13fab10ae67 | ecoshort-odb_f13fab10ae67 | odb_s81_head__hd_tile__ax_94fed6ec70 | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ecoshort-odb_s81_head__hd_tile__ax_94fed6ec70 | ecoshort-odb_s81_head__hd_tile__ax_94fed6ec70 | odb_s81_head__hd_tile__ax_94fed6ec70 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-3965330-0-digest | ot-rb-3965330-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1229742-3961 | 1229742 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (5970/5970 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1229922-29194 | 1229922 | postcts_gate_FF | 2.6 | last meaningful line 1.8 h ago (40/40 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-1916987-11335 | 1916987 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2037306-21724 | 2037306 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2250845-14366 | 2250845 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_1_grt | 4.2 | repair_Remaining best 108862 last 108862 rows 188 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | otc-3421337-22117 | 3421337 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (5970/5970 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3436761-9490 | 3436761 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-4137904-7479 | 4137904 | place-clock-m2 | 0.1 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | postcts_gate_TT | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2557053_pg_41380 | so_2557053_pg_41380 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-3893770 | cbf_q00_s2 | 5_1_grt | 9.1 | last meaningful line 0.5 h ago (274/1280 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1039853 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.3 | last meaningful line 0.3 h ago (72/95 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ctl-274823 | ctl | 3_3_place_gp | 4.3 | overflow best 0.532 last 0.6144 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-cut-275349 | cut | 3_3_place_gp | 4.3 | overflow best 0.238 last 0.238 rows 68 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-33508 | dsdv_slice_lepe_nh_mus_LP__t1 | abstract_exact | 8.8 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_LP__t2-24029 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (1311/2653 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-1192786 | ot_s81sl_leaf__t12 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t12-723902 | ot_s81sl_leaf__t12 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | hat_gate_after_TT | 8.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | 5_1_grt | 9.3 | last meaningful line 0.1 h ago (1870/1870 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | postcts_gate_FF | 9.8 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1097432-15231 | 1097432 | parent_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-1210456-10400 | 1210456 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 0.1 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1249252-17943 | 1249252 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1283620-28202 | 1283620 | detail-retry | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-138005-25829 | 138005 | retry-route | 1.1 | last meaningful line 1.0 h ago (399/399 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_1_grt | 4.4 | grt_hold_TNS best 4243.81 last 4243.81 rows 8 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-306220-9559 | 306220 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3098135-13734 | 3098135 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3140035-16687 | 3140035 | route | 2.3 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-3482898-28687 | 3482898 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-579639-8268 | 579639 | drt | 0.7 | last meaningful line 0.1 h ago (282/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-781096-26304 | 781096 | audit-launch | 0.5 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-818754-28110 | 818754 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-3578441 | col_h9_r0_p5__t1 | 5_1_grt | 10.1 | last meaningful line 1.0 h ago (1287/2318 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8394 last 0.8526 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 3_3_place_gp | 4.4 | overflow best 0.7302 last 0.8651 rows 42 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-native5p-978382 | native5p | 5_1_grt | 1.8 | last meaningful line -0.0 h ago (1648/1648 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1454500 | ot_s81_bftile__t1 | 5_2_route | 1.6 | drt_violations best 846 last 846 rows 3 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2053164 | ot_s81sl_leaf__t24 | postcts_gate_FF | 9.1 | last meaningful line -0.0 h ago (45843/45843 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3833579 | ot_s81sl_leaf__t24 | 5_2_route | 10.0 | last meaningful line 0.3 h ago (279/280 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3834127 | ot_s81sl_leaf__t24 | 5_2_route | 10.0 | last meaningful line 0.3 h ago (277/278 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-4014489 | ot_s81sl_leaf__t74 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (7191/7191 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-4011503 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.7 | overflow best 0.6382 last 0.6382 rows 29 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | kvpch-mdrc-1803127 | kvpch-mdrc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | kvpch-ss2-1803547 | kvpch-ss2 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1537549-17421 | 1537549 | drt-resume | 0.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1539320-27994 | 1539320 | inc | 0.2 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1547838-1282 | 1547838 | fresh | 0.2 | last meaningful line 0.2 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1620847-32297 | 1620847 | detail-launch | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1756553-5796 | 1756553 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2214154-15584 | 2214154 | route | 4.4 | last meaningful line 4.3 h ago (58/94 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-2602978-26451 | 2602978 | 5_2_route | 1.3 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2603192-27560 | 2603192 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2832238-16760 | 2832238 | gen_lint_yosys | 1.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-3074216-31178 | 3074216 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3285154-30301 | 3285154 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3811063-31298 | 3811063 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-41540-417 | 41540 | detail-launch | 2.1 | last meaningful line 0.3 h ago (649/649 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-472289-1257 | 472289 | session | 0.6 | last meaningful line 0.5 h ago (2570/2570 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-488832-17543 | 488832 | fresh | 0.6 | last meaningful line 0.5 h ago (143/143 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-544613-10690 | 544613 | detail-launch | 2.0 | last meaningful line 0.2 h ago (590/590 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | so_2314834_pg_14987 | so_2314834_pg_14987 | signoff | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-79159 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.6 | repair_TNS best 78063.8 last 78063.8 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-38016 | col_h9_r0_p5__t1 | 5_1_grt | 10.6 | last meaningful line 2.8 h ago (1285/2324 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036 | col_h9_r0_p5__t1 | 5_1_grt | 10.6 | last meaningful line 0.0 h ago (3694/3726 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1077478 | col_h9_r2__t1 | 5_2_route | 10.1 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3355255 | col_h9_r2__t1 | tt_setup_repair | 2.5 | repair_TNS best 43950.4 last 43950.4 rows 135 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 3.1 | last meaningful line 1.5 h ago (135/135 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-4140345 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair_grt | 0.2 | repair_Remaining best 227061 last 227061 rows 188 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1638016 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.4 | overflow best 0.3061 last 0.5081 rows 263 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-2882490 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.6 | overflow best 0.1996 last 0.1996 rows 42 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3411962 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.5 | overflow best 0.2099 last 0.2099 rows 41 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-675428 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 4.3 | last meaningful line 0.1 h ago (1323/1323 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-18473-31600 | 18473 | drt | 3.8 | last meaningful line 0.1 h ago (297/297 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-253387-29272 | 253387 | deck_pin | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-289908-20354 | 289908 | metal | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3611472-20479 | 3611472 | detail-launch | 0.5 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 8.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-4136590-21751 | 4136590 | probe | 0.2 | last meaningful line 0.0 h ago (53/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4137392-21520 | 4137392 | probe | 0.2 | last meaningful line 0.0 h ago (46/50 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-911743-10900 | 911743 | signal-grt | 3.4 | last meaningful line 0.8 h ago (93/94 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | codex-ap-core-rcx-r2 | codex-ap-core-rcx-r2 | crossings.TT | 0.0 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | codex-ap-final-drc-1205 | codex-ap-final-drc | launch | 0.2 | last meaningful line 0.2 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-3316450 | KIT | pregrt_ff_hold | 4.2 | repair_TNS best 48027.7 last 48027.7 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-356308 | col_h9_r0_p3__t1 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (1304/1305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-979191 | col_h9_r0_p4__t1 | 5_1_grt | 10.7 | repair_Remaining best 110924 last 110924 rows 130 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-990683 | col_h9_r0_p5__t1 | 5_1_grt | 10.7 | last meaningful line 3.2 h ago (1287/2333 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3240764 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 4.2 | repair_Violations best 6668 last 6668 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3264011 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.2 | overflow best 0.5736 last 0.5736 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3273548 | dsdv_slice_c1x_C__t3 | selrange | 1.8 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3463753 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 4.1 | overflow best 0.6857 last 0.6857 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (9483/9483 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-fast_route-3155014 | fast_route | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (9516/9516 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-759172 | hd_lep0N | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (871/871 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8325/8325 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2771044 | kv3_hg_v1p2 | tt_setup_repair | 4.5 | repair_Violations best 5827 last 5876 rows 92 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | tt_setup_repair | 5.8 | repair_TNS best 16731.5 last 16731.5 rows 180 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763825 | ot_s81sl_leaf__t74 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3137035 | ot_s81sl_leaf__t74 | tt_setup_repair | 4.3 | repair_Viol best 205 last 205 rows 56 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-636907 | ot_s81sl_leaf__t74 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (7408/7408 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-726002 | ot_s81sl_leaf__t74 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (8216/8216 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1270023 | ot_s81sl_leaf__t75 | 5_1_grt | 10.4 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-race_route-292860 | race_route | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (9384/9384 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (9548/9548 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-2624708 | serdes__t13 | tt_setup_measure | 4.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2357909 | sle_ctl | 3_3_place_gp | 2.4 | overflow best 0.0988 last 0.0988 rows 91 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1127803 | sle_hc0 | 5_2_route | 10.6 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1468874 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-2613917 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.2 | overflow best 0.3712 last 0.3712 rows 37 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-3924744 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-base-1566342 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1461573-17493 | 1461573 | post_2102 | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-1463537-16704 | 1463537 | independent-stream-launch | 0.2 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1467954-31627 | 1467954 | post_2102 | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-1469131-31996 | 1469131 | independent-stream-launch | 0.2 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1676866-20014 | 1676866 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1695626-10836 | 1695626 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1742184-9764 | 1742184 | tt_setup_repair | 0.0 | repair_Viol best 205 last 205 rows 54 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | otc-1757431-3694 | 1757431 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-265183-24248 | 265183 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-347784-22171 | 347784 | detail-launch | 0.9 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3879128-29760 | 3879128 | detail-launch | 1.4 | last meaningful line 0.1 h ago (311/311 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_1537799_pg_73501 | so_1537799_pg_73501 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_HEAD-NDR_lit1000_plan | tiles_HEAD-NDR_lit1000_plan | plan | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_HEAD-NDR_w120_plan | tiles_HEAD-NDR_w120_plan | plan | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-coll_ft__cla4a25d77-2789549 | coll_ft | 5_2_route | 1.9 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1221495-31269 | 1221495 | - | 3.5 |  | NO-DATA: no log found |  |
| intel2 | otc-1546657-8565 | 1546657 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1644977-5741 | 1644977 | 5_2_route | 3.3 | last meaningful line 0.3 h ago (1300/1301 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 2.6 | last meaningful line 0.2 h ago (202/202 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | otc-234442-16076 | 234442 | route | 0.4 | last meaningful line 0.0 h ago (1517/1517 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-307457-11664 | 307457 | edit | 0.3 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-665319-7204 | 665319 | detail | 0.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-837951-18727 | 837951 | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | so_3966284_ff_50695 | so_3966284_ff_50695 | signoff | 0.8 |  | NO-DATA: empty log |  |
| intel2 | so_3966284_tt_50695 | so_3966284_tt_50695 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 18.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-dsdv_slice_lepe_mu_LP__t2-162775 | dsdv_slice_lepe_mu_LP__t2 | hold_twoscene | 8.7 | repair_TNS best 0 last 0 rows 419 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | tt_setup_repair | 6.2 | repair_TNS best 0 last 0 rows 1031 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2343859 | sle_st_a_v2 | 5_2_route | 10.3 | drt_violations best 345 last 409 rows 23 | before-window best 2676, window best 345 | PROGRESS: drt_violations improved 87.1 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-3037258 | sle_st_a_v2 | 5_2_route | 9.7 | drt_violations best 258 last 288 rows 24 | before-window best 16750, window best 258 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc13 | otc-1312857-20296 | 1312857 | hold2-grt | 0.0 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 8.4 | drt_violations best 414112 last 414112 rows 3 | before-window best 698685, window best 414112 | PROGRESS: drt_violations improved 40.7 % in window |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-24752 | col_h10_r0_p4__t1 | 5_1_grt | 10.6 | last meaningful line 5.8 h ago (1287/2329 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3328445 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | otc-223752-1105 | 223752 | job | 0.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | otc-3748425-16395 | 3748425 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 73 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | otc-4137616-32111 | 4137616 | job | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | hat_gate_after_FF | 10.3 | last meaningful line 0.3 h ago (38/38 lines) | PROGRESS: log still growing |  |
