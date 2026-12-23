# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 86, 'NO-DATA': 45, 'KEEP': 6, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 13.5 | drt_violations best 1737 last 1737 rows 23 | before-window best 1879, window best 1737 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 88.9 | last meaningful line 13.5 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 17.4 | grt rounds 16 overflow 10:11109 -> 11:10413 -> 12:9761 -> 13:9369 -> 14:8995 -> 15:8645 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc10 | affectionate_hermann | affectionate_hermann | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2779743 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.3 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-664733 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (400/400 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 76.9 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-672872-0-check | ot-rb-672872-0-check | check | 0.2 | last meaningful line 0.0 h ago (6038/6038 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-948119-0-check | ot-rb-948119-0-check | check | 0.0 | last meaningful line 0.0 h ago (6027/6027 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-320009-16660 | 320009 | base.drc | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3297894-12763 | 3297894 | route | 1.2 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3331226-6938 | 3331226 | route | 1.1 | last meaningful line 0.2 h ago (413/413 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-337448-8601 | 337448 | base.drc | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-864944-29182 | 864944 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-947526-16169 | 947526 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-957837-30063 | 957837 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-96251-14198 | 96251 | base.drc | 0.6 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_5177c0fd0c | seamrev_5177c0fd0c | check | 0.5 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | seamrev_6550294fbe | seamrev_6550294fbe | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | seamrev_6cbd28aace | seamrev_6cbd28aace | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_7193131f88 | seamrev_7193131f88 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_470234_ff_73212 | so_470234_ff_73212 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_470234_tt_73212 | so_470234_tt_73212 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_808222_ff_6382 | so_808222_ff_6382 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_808222_tt_6382 | so_808222_tt_6382 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 29.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1763689-0-check | ot-rb-1763689-0-check | check | 1.3 | last meaningful line 0.1 h ago (217038/217038 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-2842776 | s2eco-slw_su_l0 | route | 0.4 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_2953565_ff_58396 | so_2953565_ff_58396 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2953565_tt_58396 | so_2953565_tt_58396 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-4176019 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-4977 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kit-3638469 | kit | 3_3_place_gp | 0.8 | overflow best 0.1826 last 0.1826 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.3 | repair_Viol best 4031 last 4031 rows 977 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 29.0 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grtw-pvso_t2_rs | m11hi-nr34-grtw-pvso_t2_rs | 5_1_grt | 1.5 | last meaningful line 1.0 h ago (1507/2516 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 3.4 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-3248421-24527 | 3248421 | route | 1.3 | last meaningful line 0.1 h ago (477/477 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-35883-19873 | 35883 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4148374-20340 | 4148374 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4153191-695 | 4153191 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-4157446-5730 | 4157446 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4179392-5076 | 4179392 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4181168-4037 | 4181168 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4181819-13487 | 4181819 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4183753-29444 | 4183753 | route | 0.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3975029_ff_17068 | so_3975029_ff_17068 | sta | 0.3 | last meaningful line 0.0 h ago (42441/42441 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3975029_tt_17068 | so_3975029_tt_17068 | sta | 0.3 | last meaningful line 0.0 h ago (42455/42455 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_3983211_pg_15278 | so_3983211_pg_15278 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-4044434 | kv3_hub_Eo | 3_3_place_gp | 1.3 | overflow best 0.0993 last 0.5682 rows 376 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 6.1 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | abstract_exact_cuts | 2.4 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1254199 | kv3_sys_c | 3_3_place_gp | 0.8 | overflow best 0.5677 last 0.5677 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 7.2 | last meaningful line 5.2 h ago (1512/2519 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc7 | otc-2434990-18007 | 2434990 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2454413-32197 | 2454413 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3688125-15456 | 3688125 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3711406-5671 | 3711406 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3804616-3067 | 3804616 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3812292-26939 | 3812292 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1909113 | s2eco-dp_kv3_io_ft_v1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | s81columns1221_p6C_eco | s81columns1221_p6C_eco | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_076a9b4536 | seamrev_076a9b4536 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_7da87ebe26 | seamrev_7da87ebe26 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_f84f7c1f2b | seamrev_f84f7c1f2b | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_fe1307febc | seamrev_fe1307febc | check | 0.3 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2361177_short_e311fa16d1 | so_2361177_short_e311fa16d1 | abstract_exact_cuts | 0.3 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 14.5 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | abstract_exact | 15.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1236543 | hd_lep0N | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (349/353 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-1560072 | ot_s81sl_leaf__t3 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1862193 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_4_place_resized | 1.4 | repair_Remaining best 229123 last 229123 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.7 | overflow best 0.7271 last 0.7271 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-893200 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | overflow best 0.713 last 0.713 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2409501 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-893845 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.7 | overflow best 0.1911 last 0.1911 rows 44 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | m11hi-nr34-grtw-pvso_t1 | m11hi-nr34-grtw-pvso_t1 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (1869/1885 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | ot-rb-2422140-0-check | ot-rb-2422140-0-check | check | 1.1 | last meaningful line 0.1 h ago (3402/3402 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | ot-rb-867629-0-check | ot-rb-867629-0-check | check | 1.7 | last meaningful line 0.1 h ago (21207/21207 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1074777-8038 | 1074777 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075417-7558 | 1075417 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075742-12421 | 1075742 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-1922060-21625 | 1922060 | abstract_exact | 1.3 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2392797-20132 | 2392797 | base.drc | 1.2 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2628359-20163 | 2628359 | route | 1.0 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2710696-24347 | 2710696 | route | 0.9 | last meaningful line 0.1 h ago (413/413 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2996804-12894 | 2996804 | route | 0.8 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3446881-23606 | 3446881 | route | 0.4 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3908716-21854 | 3908716 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-942654-5161 | 942654 | route | 1.7 | last meaningful line 0.1 h ago (450/450 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | seamrev_191c76340b | seamrev_191c76340b | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_30916b7a35 | seamrev_30916b7a35 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_aa9b724fc8 | seamrev_aa9b724fc8 | check | 0.2 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2315901_pg_15727 | so_2315901_pg_15727 | abstract_exact | 0.8 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-phy_bridge__8_12-3590859 | phy_bridge__8_12 | 3_3_place_gp | 0.2 | overflow best 0.1278 last 0.2262 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | otc-3874284-1452 | 3874284 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3874649-12725 | 3874649 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3874915-14988 | 3874915 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3884054-26242 | 3884054 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3986733-5277 | 3986733 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3987894-8776 | 3987894 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3988160-32430 | 3988160 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3988426-29286 | 3988426 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | closure-svc-lo-qgrt-Q-M-T5-35 | closure-svc-lo-qgrt-Q-M-T5 | - | 1.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 11.3 | last meaningful line 2.0 h ago (366/1391 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3235311 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.3 | repair_Viol best 4029 last 4029 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3290294 | svc_hi_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kqc-f5-2919553 | f5 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 29.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3393899-0-check | ot-rb-3393899-0-check | check | 0.2 | last meaningful line 0.0 h ago (10425/10425 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 1.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1484720-29594 | 1484720 | - | 1.7 |  | NO-DATA: no log found |  |
| intel3 | otc-2610159-24950 | 2610159 | route | 0.8 | last meaningful line 0.2 h ago (437/437 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2653635-32120 | 2653635 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-2952814-19939 | 2952814 | base.drc | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2952931-26591 | 2952931 | base.drc | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3098681-13904 | 3098681 | base.drc | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3132181-29866 | 3132181 | route | 0.4 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3234939-15359 | 3234939 | base.drc | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3312769-18026 | 3312769 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-3402023-9937 | 3402023 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3414583-27768 | 3414583 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-3419184-20809 | 3419184 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3456746-31477 | 3456746 | route | 0.2 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3574117-28628 | 3574117 | base.drc | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3667685-19793 | 3667685 | run | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3705910-12443 | 3705910 | base.drc | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3738382-16403 | 3738382 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3602696_short_98ab6a16c0 | so_3602696_short_98ab6a16c0 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3607523_short_98ab6a16c0 | so_3607523_short_98ab6a16c0 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1711683-6338 | 1711683 | merged_49 | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1715897-31095 | 1715897 | merged_8 | 1.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc9 | prd-s2eco-p4pass2 | s2eco-p4pass2 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-3527682-ins | s2eco-dp_col_h10_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_3716717_ff_47675 | so_3716717_ff_47675 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_3716717_tt_47675 | so_3716717_tt_47675 | sta | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 5_1_grt | 1.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.9 | last meaningful line 1.8 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | 5_1_grt | 11.6 | last meaningful line 7.4 h ago (1836/2855 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.0 | last meaningful line 7.3 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 7.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 38.8 | last meaningful line 6.0 h ago (20/20 lines) | PROGRESS: log still growing |  |
