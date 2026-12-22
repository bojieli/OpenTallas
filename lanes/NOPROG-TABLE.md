# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 02:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'DRT-BOX-STALL': 1, 'YOUNG': 46, 'NO-DATA': 19, 'KEEP': 15, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 12.2 | last meaningful line 12.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 12.2 | last meaningful line 12.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 12.1 h | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 42.1 | drt_violations best 1270 last 5078 rows 39 | before-window best 1270, window best 5078 | R5 iteration 35 report: 7380 of | DRT-BOX-STALL: iteration 35 report: 7380 of 7380 markers inside one 100 um box at x2300 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 7.3 | last meaningful line 7.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 13.2 | last meaningful line 13.0 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 68.8 | last meaningful line 67.0 h ago (3606/3606 lines) | NO-PROGRESS: no new non-iteration log line for 67.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hgi_v8-2517615 | kv3_hgi_v8 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (364/364 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-1823104 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9113 last 0.9176 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3788632 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.2 | last meaningful line 1.3 h ago (85/85 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2331884 | svc_lo_dsdv_svc_rs__t2 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2287239 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 0.3 | repair_Viol best 4116 last 4116 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 55.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1902224-4557 | 1902224 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 27.8 | last meaningful line 2.0 h ago (334/334 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v7-682008 | kv3_hgi_v7 | 5_2_route | 4.2 | drt_violations best 1 last 1 rows 58 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-3372119 | kv3_pv_v1n | 3_3_place_gp | 2.2 | overflow best 0.3442 last 0.5809 rows 52 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3653608 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2265175 | svc_hi_dsdv_svc_rs__t5_att | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 7.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1795683-3485 | 1795683 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 45.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1242312 | s2eco-dp_ot_s81sl_leaf__t8 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 8.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (6309/6309 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (441/442 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.1 h ago (833/833 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2622711 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.6 | overflow best 0.402 last 0.402 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.3 | overflow best 0.2938 last 0.3262 rows 781 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.6 | last meaningful line 1.5 h ago (81/81 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.6 | last meaningful line 1.0 h ago (85/85 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.6 | last meaningful line 0.8 h ago (85/85 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 69.1 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 7.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3876615-28677 | 3876615 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3876673-18072 | 3876673 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3876859-2439 | 3876859 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3877073-2533 | 3877073 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3877194-23210 | 3877194 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3905498-19638 | 3905498 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3999656-8002 | 3999656 | base.drc | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4000848-24926 | 4000848 | route | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4009968-16228 | 4009968 | route | 0.0 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 5.8 | last meaningful line 5.8 h ago (6/6 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3770383 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 2.9 | last meaningful line 2.3 h ago (2509/3528 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | ot-rb-3738362-0-check | ot-rb-3738362-0-check | check | 0.2 | last meaningful line 0.1 h ago (11296/11296 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3754910-0-check | ot-rb-3754910-0-check | check | 0.2 | last meaningful line 0.1 h ago (11296/11296 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-263491-16555 | 263491 | drc_truth | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-263963-24650 | 263963 | route | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3871149-8755 | 3871149 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4051145-16078 | 4051145 | route | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4138917-9898 | 4138917 | drc_truth | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-73455-1046 | 73455 | route | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-81853-14543 | 81853 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 8.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2115804-9860 | 2115804 | base.drc | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2242105-11537 | 2242105 | route | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3380568 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.9 | overflow best 0.1981 last 0.2886 rows 68 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 5.8 | overflow best 0.3056 last 0.438 rows 334 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-1497785 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 0.6 | repair_Viol best 4022 last 4022 rows 1103 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-1535055 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 4034 last 4034 rows 1036 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 5.8 | overflow best 0.2965 last 0.4235 rows 340 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | so_829246_pg_82743 | so_829246_pg_82743 | pg_check | 0.3 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-3015642 | s2eco-dp_ot_s81sl_leaf__t61 | - | 2.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4034534-1322 | 4034534 | merged_33 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4041263-31315 | 4041263 | shorts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-4085584-5593 | 4085584 | shorts | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3081949 | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3845118_ff_62958 | so_3845118_ff_62958 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3845118_tt_62958 | so_3845118_tt_62958 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408-ins | s2eco-dp_col_h10_r0_p1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-1336634 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 8.1 | last meaningful line 0.5 h ago (17/17 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 8.9 | drt_violations best 46083 last 46083 rows 3 | before-window best 226404, window best 46083 | PROGRESS: drt_violations improved 79.6 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
