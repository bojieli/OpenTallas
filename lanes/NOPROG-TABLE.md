# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 26, 'KEEP': 3, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 12.0 | drt_violations best 1855 last 1855 rows 21 | before-window best 2036, window best 1855 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 87.4 | last meaningful line 12.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 15.9 | grt rounds 13 overflow 7:29425 -> 8:16701 -> 9:13208 -> 10:11109 -> 11:10413 -> 12:9761 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.5301 last 0.5301 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-1638615 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-1638615-lec | ot_qwen_tile_lsl_rawfault_m3_a0k7s | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 75.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1583566-0-check | ot-rb-1583566-0-check | check | 0.3 | last meaningful line 0.1 h ago (11296/11296 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1612506-2812 | 1612506 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-2133429-17009 | 2133429 | base.drc | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2137332-15142 | 2137332 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2509070-20618 | 2509070 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 24.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_0d2cadcadb | seamrev_0d2cadcadb | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_2d5168c4b3 | seamrev_2d5168c4b3 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_96cbc5b575 | seamrev_96cbc5b575 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_9d7104bb31 | seamrev_9d7104bb31 | check | 0.0 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_c4d7cc0571 | seamrev_c4d7cc0571 | check | 0.1 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_edc3b03bc5 | seamrev_edc3b03bc5 | check | 0.3 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 28.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-934833 | s2eco-slw_su_l0 | route | 0.3 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-934987 | s2eco-slw_su_l0 | route | 0.3 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 27.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grtw-pvso_t2_rs | m11hi-nr34-grtw-pvso_t2_rs | otrun_grtw | 0.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-2871903-2-check_gaps | ot-rb-2871903-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-3019447-0-check | ot-rb-3019447-0-check | check | 0.1 | last meaningful line 0.0 h ago (21072/21072 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 1.9 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2829099-8076 | 2829099 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2888368-11700 | 2888368 | route | 0.3 | last meaningful line 0.0 h ago (506/506 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2898953-12439 | 2898953 | route | 0.2 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2914902-3802 | 2914902 | base.drc | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2955906-11763 | 2955906 | base.drc | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2959600-28104 | 2959600 | route | 0.2 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3030139-31444 | 3030139 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3080286-8230 | 3080286 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-sle_su_l1__cl5ea486db-2822671 | s2eco-sle_su_l1 | route | 0.3 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_cd47b09a0e | seamrev_cd47b09a0e | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_d5e4fc5b04 | seamrev_d5e4fc5b04 | check | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | slw_ctssta_B_tt | slw_ctssta_B_tt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_3077190_ff_10649 | so_3077190_ff_10649 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3077190_tt_10649 | so_3077190_tt_10649 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | angry_brahmagupta | angry_brahmagupta | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 4.6 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | 5_2_route | 0.9 | drt_violations best 12737 last 12737 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 5.7 | last meaningful line 3.7 h ago (1512/1516 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-3227696-11767 | 3227696 | route | 0.1 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | s81columns1221_ca911s9b_eco | s81columns1221_ca911s9b_eco | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_2660412ca7 | seamrev_2660412ca7 | check | 0.4 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_650709aa07 | seamrev_650709aa07 | check | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_ba04108653 | seamrev_ba04108653 | check | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_c47c91436f | seamrev_c47c91436f | check | 0.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_c6e687a9a2 | seamrev_c6e687a9a2 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2291759_short_606b4ea524 | so_2291759_short_606b4ea524 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 13.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 6_report | 14.1 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1236543 | hd_lep0N | 3_1_place_gp_skip_io | 0.1 | last meaningful line -0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-1560072 | ot_s81sl_leaf__t3 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.5 | last meaningful line 5.8 h ago (87/87 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.2 | repair_Viol best 4027 last 4027 rows 19 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-893200 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-893845 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.2 | repair_Viol best 4040 last 4040 rows 117 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | ot-rb-551499-1-check_digest | ot-rb-551499-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-867629-0-check | ot-rb-867629-0-check | check | 0.2 | last meaningful line 0.0 h ago (21187/21187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-874989-0-check | ot-rb-874989-0-check | check | 0.2 | last meaningful line 0.0 h ago (4823/4823 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-877685-0-check | ot-rb-877685-0-check | check | 0.2 | last meaningful line 0.0 h ago (6445/6445 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1074777-8038 | 1074777 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075417-7558 | 1075417 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075742-12421 | 1075742 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079540-30099 | 1079540 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079821-15876 | 1079821 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1180874-3678 | 1180874 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1555562-16227 | 1555562 | route | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1565149-31681 | 1565149 | route | 0.0 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1603060-31333 | 1603060 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1614130-11988 | 1614130 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-942654-5161 | 942654 | route | 0.2 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_339b02dcf8 | seamrev_339b02dcf8 | check | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_5a660d3904 | seamrev_5a660d3904 | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_83eca10374 | seamrev_83eca10374 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_c693dee3fe | seamrev_c693dee3fe | check | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_ead842831e | seamrev_ead842831e | check | 0.1 | last meaningful line 0.1 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1012632_short_98ab6a16c0 | so_1012632_short_98ab6a16c0 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1253696_ff_52866 | so_1253696_ff_52866 | sta | 0.1 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1253696_tt_52866 | so_1253696_tt_52866 | sta | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 9.8 | last meaningful line 0.5 h ago (366/1377 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 28.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1444250-4657 | 1444250 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1484720-29594 | 1484720 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3595419-28249 | 3595419 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3604817-22993 | 3604817 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1613176-30817 | 1613176 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 12.5 | drt_violations best 37 last 41 rows 62 | before-window best 197275, window best 37 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 21.4 | last meaningful line 0.3 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 10.1 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 37.3 | last meaningful line 4.5 h ago (20/20 lines) | PROGRESS: log still growing |  |
