# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 23:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 74, 'NO-DATA': 31, 'KEEP': 5, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 12.3 | drt_violations best 1771 last 1771 rows 22 | before-window best 2036, window best 1771 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 87.7 | last meaningful line 12.3 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 16.2 | grt rounds 14 overflow 8:16701 -> 9:13208 -> 10:11109 -> 11:10413 -> 12:9761 -> 13:9369 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2779743 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 3_3_place_gp | 0.5 | overflow best 0.6656 last 0.6656 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-1638615 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | 5_2_route | 0.5 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kqc-ot_qwen_tile_romleaf_a0k7s-2589698 | ot_qwen_tile_romleaf_a0k7s | 6_1_fill | 0.2 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 75.7 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1583566-0-check | ot-rb-1583566-0-check | check | 0.6 | last meaningful line 0.1 h ago (11302/11302 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1612506-2812 | 1612506 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-2133429-17009 | 2133429 | base.drc | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2620323-24825 | 2620323 | ot | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2741069-25105 | 2741069 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2886980-29911 | 2886980 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2927632-30176 | 2927632 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 24.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_9565ebe464 | seamrev_9565ebe464 | check | 0.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_9d7104bb31 | seamrev_9d7104bb31 | check | 0.3 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_c4d7cc0571 | seamrev_c4d7cc0571 | check | 0.4 | last meaningful line 0.3 h ago (121/121 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_d4435844f8 | seamrev_d4435844f8 | cut_odb | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_edc3b03bc5 | seamrev_edc3b03bc5 | check | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | seamrev_f0855935e8 | seamrev_f0855935e8 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2880454_ff_22438 | so_2880454_ff_22438 | sta | 0.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2880454_tt_22438 | so_2880454_tt_22438 | sta | 0.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 28.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1763689-0-check | ot-rb-1763689-0-check | check | 0.0 | last meaningful line 0.0 h ago (215700/215700 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1559514-31807 | 1559514 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1587226-31780 | 1587226 | base.drc | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1592903-10826 | 1592903 | landing | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1775589-3286 | 1775589 | landing | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-934833 | s2eco-slw_su_l0 | route | 0.6 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-934987 | s2eco-slw_su_l0 | route | 0.6 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_3_fillcell | 12.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 27.8 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grtw-pvso_t2_rs | m11hi-nr34-grtw-pvso_t2_rs | otrun_grtw | 0.3 | last meaningful line 0.0 h ago (1328/1328 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | ot-rb-3019447-0-check | ot-rb-3019447-0-check | check | 0.3 | last meaningful line 0.1 h ago (21201/21201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 2.1 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2898953-12439 | 2898953 | route | 0.5 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2955906-11763 | 2955906 | base.drc | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3157178-2833 | 3157178 | short | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3201301-27124 | 3201301 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3220022-8533 | 3220022 | route | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3234816-31916 | 3234816 | route | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3248421-24527 | 3248421 | route | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3265749-7411 | 3265749 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3268234-17378 | 3268234 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-sle_su_l1__cl5ea486db-2822671 | s2eco-sle_su_l1 | route | 0.6 | last meaningful line 0.1 h ago (429/429 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_cd47b09a0e | seamrev_cd47b09a0e | check | 0.3 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_d5e4fc5b04 | seamrev_d5e4fc5b04 | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3077190_pg_10649 | so_3077190_pg_10649 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3093619_ff_27990 | so_3093619_ff_27990 | sta | 0.2 | last meaningful line 0.0 h ago (1585/1585 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3093619_tt_27990 | so_3093619_tt_27990 | sta | 0.2 | last meaningful line 0.0 h ago (2302/2302 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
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
| epyc8 | focused_bhabha | focused_bhabha | - | 13.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 6_report | 14.3 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1236543 | hd_lep0N | 3_3_place_gp | 0.3 | overflow best 0.561 last 0.6212 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-1560072 | ot_s81sl_leaf__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9437 last 0.9541 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1907461 | slw_fw_v1 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1862193 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1507/1507 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-893200 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.4 | repair_Viol best 4038 last 4038 rows 1230 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-893845 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw-pvso_t1 | m11hi-nr34-grtw-pvso_t1 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1657/1657 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-867629-0-check | ot-rb-867629-0-check | check | 0.5 | last meaningful line 0.1 h ago (21197/21197 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | ot-rb-874989-0-check | ot-rb-874989-0-check | check | 0.5 | last meaningful line 0.1 h ago (4831/4831 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | ot-rb-877685-0-check | ot-rb-877685-0-check | check | 0.5 | last meaningful line 0.0 h ago (6455/6455 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1074777-8038 | 1074777 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075417-7558 | 1075417 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075742-12421 | 1075742 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079540-30099 | 1079540 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079821-15876 | 1079821 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1180874-3678 | 1180874 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1555562-16227 | 1555562 | route | 0.3 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1565149-31681 | 1565149 | route | 0.3 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1881630-15490 | 1881630 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1922060-21625 | 1922060 | 6_report | 0.1 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1944748-10315 | 1944748 | base.drc | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2027831-4308 | 2027831 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-942654-5161 | 942654 | route | 0.4 | last meaningful line 0.1 h ago (390/390 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_339b02dcf8 | seamrev_339b02dcf8 | check | 0.3 | last meaningful line 0.2 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_46ad017e40 | seamrev_46ad017e40 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_5a660d3904 | seamrev_5a660d3904 | check | 0.3 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_a55c9bdf3b | seamrev_a55c9bdf3b | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_c62bfe2925 | seamrev_c62bfe2925 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_c693dee3fe | seamrev_c693dee3fe | check | 0.3 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_1253696_short_db3e142513 | so_1253696_short_db3e142513 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | trk-check-1963197 | trk-check | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | closure-svc-lo-qgrt-Q-M-T5-35 | closure-svc-lo-qgrt-Q-M-T5 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 10.0 | last meaningful line 0.8 h ago (366/1379 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 28.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1444250-4657 | 1444250 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1484720-29594 | 1484720 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1711683-6338 | 1711683 | parent | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1715897-31095 | 1715897 | parent | 0.1 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | otc-3595419-28249 | 3595419 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3604817-22993 | 3604817 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-p4pass2 | s2eco-p4pass2 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 21.6 | last meaningful line 0.5 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 10.1 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.7 | last meaningful line 6.0 h ago (87/87 lines) | PROGRESS: computing (0.98 cores), quiet 6.02 h < 12 h: silence is not a stall while the CP |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 37.6 | last meaningful line 4.7 h ago (20/20 lines) | PROGRESS: log still growing |  |
