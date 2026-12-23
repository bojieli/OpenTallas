# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 00:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 81, 'NO-DATA': 38, 'KEEP': 5, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 13.3 | drt_violations best 1737 last 1737 rows 23 | before-window best 1879, window best 1737 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 88.7 | last meaningful line 13.3 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 17.2 | grt rounds 15 overflow 9:13208 -> 10:11109 -> 11:10413 -> 12:9761 -> 13:9369 -> 14:8995 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-1236543 | hd_lep0N | 5_1_grt | 1.3 | grt rounds 2 overflow 5:8964 -> 10:2743 | GRT-LABEL: DESIGN-FAIL: overflow 2743 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2779743 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 76.7 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-43344-1-check_digest | ot-rb-43344-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-200367-28770 | 200367 | base.drc | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-320009-16660 | 320009 | base.drc | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3297894-12763 | 3297894 | route | 0.9 | last meaningful line 0.0 h ago (470/470 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3331226-6938 | 3331226 | route | 0.9 | last meaningful line 0.1 h ago (411/411 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-337448-8601 | 337448 | base.drc | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-4099207-27453 | 4099207 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-4118314-32418 | 4118314 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-468467-31492 | 468467 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-536885-22278 | 536885 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-96251-14198 | 96251 | base.drc | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_35482d0e2e | seamrev_35482d0e2e | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | seamrev_5177c0fd0c | seamrev_5177c0fd0c | check | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_6550294fbe | seamrev_6550294fbe | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_6cbd28aace | seamrev_6cbd28aace | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_470234_ff_73212 | so_470234_ff_73212 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_470234_tt_73212 | so_470234_tt_73212 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | tiles_DIE-S81_tiles_a5e_m3_r03_03_t5_6 | tiles_DIE-S81_tiles_a5e_m3_r03_03_t5_6 | drt | 0.1 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 29.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1763689-0-check | ot-rb-1763689-0-check | check | 1.0 | last meaningful line 0.1 h ago (217034/217034 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-2842776 | s2eco-slw_su_l0 | route | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2953565_ff_58396 | so_2953565_ff_58396 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2953565_tt_58396 | so_2953565_tt_58396 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kit-3638469 | kit | 3_3_place_gp | 0.5 | overflow best 0.4749 last 0.4749 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 28.8 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grtw-pvso_t2_rs | m11hi-nr34-grtw-pvso_t2_rs | 5_1_grt | 1.3 | last meaningful line 0.8 h ago (1507/2514 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | ot-rb-3019447-2-check_digest | ot-rb-3019447-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-3709080-1-check_digest | ot-rb-3709080-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 3.1 | last meaningful line 1.6 h ago (3/3 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-3248421-24527 | 3248421 | route | 1.0 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3905923-13595 | 3905923 | base.drc | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3967104-7149 | 3967104 | dt | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4021131-9777 | 4021131 | dt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_62c3c86603 | seamrev_62c3c86603 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3975029_ff_17068 | so_3975029_ff_17068 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3975029_tt_17068 | so_3975029_tt_17068 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3983211_short_57dd14ec52 | so_3983211_short_57dd14ec52 | stage1 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-4044434 | kv3_hub_Eo | 3_3_place_gp | 1.1 | overflow best 0.1341 last 0.2308 rows 114 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 5.8 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | generate_abstract | 2.2 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1254199 | kv3_sys_c | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 7.0 | last meaningful line 5.0 h ago (1512/2519 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | eloquent_brahmagupta | eloquent_brahmagupta | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2434990-18007 | 2434990 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2454413-32197 | 2454413 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3688125-15456 | 3688125 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3711406-5671 | 3711406 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3801432-32383 | 3801432 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3804616-3067 | 3804616 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3812292-26939 | 3812292 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1909113 | s2eco-dp_kv3_io_ft_v1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | s81columns1221_p6C_eco | s81columns1221_p6C_eco | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_055948b7f7 | seamrev_055948b7f7 | regrid2 | 0.8 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | seamrev_076a9b4536 | seamrev_076a9b4536 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_7da87ebe26 | seamrev_7da87ebe26 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_fe1307febc | seamrev_fe1307febc | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2361177_short_e311fa16d1 | so_2361177_short_e311fa16d1 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 14.3 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | abstract_exact | 15.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-1560072 | ot_s81sl_leaf__t3 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1862193 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.1 | overflow best 0.2774 last 0.2804 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | overflow best 0.863 last 0.863 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-893200 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.4 | overflow best 0.8143 last 0.8143 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2409501 | svc_hi_dsdv_svc_rs__t3_rs | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-893845 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.4 | overflow best 0.2355 last 0.2355 rows 43 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | m11hi-nr34-grtw-pvso_t1 | m11hi-nr34-grtw-pvso_t1 | otrun_grtw | 1.2 | last meaningful line 0.0 h ago (1714/1714 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | ot-rb-2422140-0-check | ot-rb-2422140-0-check | check | 0.9 | last meaningful line 0.1 h ago (3396/3396 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | ot-rb-867629-0-check | ot-rb-867629-0-check | check | 1.5 | last meaningful line 0.2 h ago (21203/21203 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | ot-rb-874989-3-check_gaps | ot-rb-874989-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1074777-8038 | 1074777 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075417-7558 | 1075417 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075742-12421 | 1075742 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079540-30099 | 1079540 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079821-15876 | 1079821 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1555562-16227 | 1555562 | route | 1.3 | last meaningful line 0.0 h ago (1365/1365 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-1922060-21625 | 1922060 | abstract_exact | 1.1 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2392797-20132 | 2392797 | base.drc | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2471584-19218 | 2471584 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2628359-20163 | 2628359 | route | 0.8 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2710696-24347 | 2710696 | route | 0.7 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2996804-12894 | 2996804 | route | 0.5 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3309445-25844 | 3309445 | base.drc | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3431389-8378 | 3431389 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3446881-23606 | 3446881 | route | 0.2 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3625815-2412 | 3625815 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-942654-5161 | 942654 | route | 1.4 | last meaningful line 0.1 h ago (444/444 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | seamrev_30916b7a35 | seamrev_30916b7a35 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_900ce5b488 | seamrev_900ce5b488 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_ad7aa97e63 | seamrev_ad7aa97e63 | check | 0.6 | last meaningful line 0.5 h ago (116/116 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_e0be7effbf | seamrev_e0be7effbf | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2315901_pg_15727 | so_2315901_pg_15727 | abstract_exact | 0.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | closure-svc-lo-qgrt-Q-M-T5-35 | closure-svc-lo-qgrt-Q-M-T5 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 11.0 | last meaningful line 1.8 h ago (366/1389 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3235311 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3290294 | svc_hi_dsdv_svc_rs__t5 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3326877 | svc_hi_dsdv_svc_rs__t5 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kqc-f5-2919553 | f5 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 29.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1444250-4657 | 1444250 | - | 1.5 |  | NO-DATA: no log found |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 1.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1484720-29594 | 1484720 | - | 1.4 |  | NO-DATA: no log found |  |
| intel3 | otc-2610159-24950 | 2610159 | route | 0.5 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2653635-32120 | 2653635 | deck_pin | 0.5 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2952814-19939 | 2952814 | base.drc | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2952931-26591 | 2952931 | base.drc | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3098681-13904 | 3098681 | base.drc | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3132181-29866 | 3132181 | route | 0.2 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3234939-15359 | 3234939 | base.drc | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3299175-14286 | 3299175 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3312769-18026 | 3312769 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3367190-29148 | 3367190 | exact | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1711683-6338 | 1711683 | merged_21 | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1715897-31095 | 1715897 | merged_22 | 1.1 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | otc-4028600-32405 | 4028600 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-p4pass2 | s2eco-p4pass2 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_2751433_short_154534a97e | so_2751433_short_154534a97e | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.6 | last meaningful line 1.5 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 11.3 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.7 | last meaningful line 7.0 h ago (87/87 lines) | PROGRESS: computing (0.97 cores), quiet 7.02 h < 12 h: silence is not a stall while the CP |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 38.6 | last meaningful line 5.7 h ago (20/20 lines) | PROGRESS: log still growing |  |
