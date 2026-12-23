# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 23:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 77, 'NO-DATA': 29, 'KEEP': 3, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 12.8 | drt_violations best 1771 last 1771 rows 22 | before-window best 1979, window best 1771 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 88.2 | last meaningful line 12.8 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 16.7 | grt rounds 14 overflow 8:16701 -> 9:13208 -> 10:11109 -> 11:10413 -> 12:9761 -> 13:9369 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2779743 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kqc-ot_qwen_tile_lsl_rawfault_m3_a0k7s-1638615 | ot_qwen_tile_lsl_rawfault_m3_a0k7s | sta_FF | 1.0 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 76.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1583566-0-check | ot-rb-1583566-0-check | check | 1.1 | last meaningful line 0.1 h ago (11312/11312 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2133429-17009 | 2133429 | base.drc | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2620323-24825 | 2620323 | ot | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2741069-25105 | 2741069 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3297894-12763 | 3297894 | route | 0.4 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3331226-6938 | 3331226 | route | 0.4 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 25.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-2400504 | s2eco-dp_kv3_pv_v5 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_07b43164cf | seamrev_07b43164cf | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_35482d0e2e | seamrev_35482d0e2e | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_8441bd073c | seamrev_8441bd073c | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_9565ebe464 | seamrev_9565ebe464 | check | 0.6 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | seamrev_dfb2b1952d | seamrev_dfb2b1952d | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_3585705_short_637aa27a7f | so_3585705_short_637aa27a7f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5e_r03_03_t5_6 | tiles_DIE-S81_tiles_a5e_r03_03_t5_6 | drt | 0.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 28.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1763689-0-check | ot-rb-1763689-0-check | check | 0.5 | last meaningful line 0.1 h ago (217026/217026 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2000118-29645 | 2000118 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-3479261 | s2eco-dp_kv3_pve | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | so_2266755_pg_6252 | so_2266755_pg_6252 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2413572_ff_33267 | so_2413572_ff_33267 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2413572_tt_33267 | so_2413572_tt_33267 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2443958_ff_87187 | so_2443958_ff_87187 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2443958_tt_87187 | so_2443958_tt_87187 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 6_report | 13.2 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kit-3638469 | kit | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 28.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grtw-pvso_t2_rs | m11hi-nr34-grtw-pvso_t2_rs | 5_1_grt | 0.8 | last meaningful line 0.3 h ago (1507/1509 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | ot-rb-3019447-0-check | ot-rb-3019447-0-check | check | 0.8 | last meaningful line 0.1 h ago (21211/21211 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 2.6 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-3220022-8533 | 3220022 | route | 0.6 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3248421-24527 | 3248421 | route | 0.5 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | prd-s2eco-sle_su_l0__cl7a55c676-3499274 | s2eco-sle_su_l0 | route | 0.2 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-sle_su_l1__cl5ea486db-2822671 | s2eco-sle_su_l1 | route | 1.1 | last meaningful line 0.0 h ago (493/493 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_su_l0__cl1e5219ea-3498859 | s2eco-slw_su_l0 | route | 0.2 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_859947a75e | seamrev_859947a75e | check | 0.3 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | seamrev_a236373db4 | seamrev_a236373db4 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-4044434 | kv3_hub_Eo | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 5.3 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | 5_2_route | 1.7 | drt_violations best 6 last 6 rows 6 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1254199 | kv3_sys_c | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 6.5 | last meaningful line 4.5 h ago (1512/2519 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | ot-rb-1093291-1-check_digest | ot-rb-1093291-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3688125-15456 | 3688125 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3711406-5671 | 3711406 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3801432-32383 | 3801432 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3804616-3067 | 3804616 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3812292-26939 | 3812292 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | s81columns1221_p6C_eco | s81columns1221_p6C_eco | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_055948b7f7 | seamrev_055948b7f7 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_95dc220a62 | seamrev_95dc220a62 | check | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_e5d9ced394 | seamrev_e5d9ced394 | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_fae5796e3b | seamrev_fae5796e3b | check | 0.2 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2291759_short_606b4ea524 | so_2291759_short_606b4ea524 | scan | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 13.8 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | generate_abstract | 14.8 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1236543 | hd_lep0N | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-1560072 | ot_s81sl_leaf__t3 | 3_3_place_gp | 0.8 | overflow best 0.2969 last 0.3128 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1907461 | slw_fw_v1 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (190/190 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1862193 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9706 last 0.9748 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-893200 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.9569 last 0.9569 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2409501 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.4 | overflow best 0.8083 last 0.8083 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-893845 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.9 | overflow best 0.8258 last 0.8728 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | m11hi-nr34-grtw-pvso_t1 | m11hi-nr34-grtw-pvso_t1 | otrun_grtw | 0.7 | last meaningful line 0.2 h ago (1680/1680 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | ot-rb-2422140-0-check | ot-rb-2422140-0-check | check | 0.4 | last meaningful line 0.1 h ago (3386/3386 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | ot-rb-867629-0-check | ot-rb-867629-0-check | check | 1.0 | last meaningful line 0.4 h ago (21199/21199 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | ot-rb-874989-0-check | ot-rb-874989-0-check | check | 1.0 | last meaningful line 0.2 h ago (4837/4837 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1074777-8038 | 1074777 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075417-7558 | 1075417 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075742-12421 | 1075742 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079540-30099 | 1079540 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079821-15876 | 1079821 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-1555562-16227 | 1555562 | route | 0.8 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1922060-21625 | 1922060 | generate_abstract | 0.6 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1944748-10315 | 1944748 | base.drc | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2199489-24096 | 2199489 | parent_only_5 | 0.5 | last meaningful line -0.0 h ago (1226/1226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2392797-20132 | 2392797 | base.drc | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2471584-19218 | 2471584 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2628359-20163 | 2628359 | route | 0.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2710696-24347 | 2710696 | route | 0.2 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2996804-12894 | 2996804 | route | 0.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-942654-5161 | 942654 | route | 0.9 | last meaningful line 0.1 h ago (400/400 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | seamrev_339b02dcf8 | seamrev_339b02dcf8 | check | 0.8 | last meaningful line 0.7 h ago (128/128 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | seamrev_612ece0b55 | seamrev_612ece0b55 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_85b39c484f | seamrev_85b39c484f | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_900ce5b488 | seamrev_900ce5b488 | check | 0.1 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_ad7aa97e63 | seamrev_ad7aa97e63 | check | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2315901_pg_15727 | so_2315901_pg_15727 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | closure-svc-lo-qgrt-Q-M-T5-35 | closure-svc-lo-qgrt-Q-M-T5 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 10.5 | last meaningful line 1.3 h ago (366/1385 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 28.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1444250-4657 | 1444250 | - | 1.0 |  | NO-DATA: no log found |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1484720-29594 | 1484720 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2542839-6338 | 2542839 | route | 0.1 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2610159-24950 | 2610159 | route | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2504051_short_3cae5d9d05 | so_2504051_short_3cae5d9d05 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1711683-6338 | 1711683 | macros_only.clip | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1715897-31095 | 1715897 | macros_only_0 | 0.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc9 | prd-s2eco-p4pass2 | s2eco-p4pass2 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.1 | last meaningful line 1.0 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 10.8 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.2 | last meaningful line 6.5 h ago (87/87 lines) | PROGRESS: computing (0.95 cores), quiet 6.52 h < 12 h: silence is not a stall while the CP |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 38.1 | last meaningful line 5.2 h ago (20/20 lines) | PROGRESS: log still growing |  |
