# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 127, 'NO-DATA': 38, 'KEEP': 13, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 20.1 | drt_violations best 1842 last 1842 rows 13 | before-window best 4210, window best 1842 | R5 iteration 10 report: 1892 of | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 2.7 | grt rounds 3 overflow 5:8734 -> 10:1801 -> 15:697 | GRT-LABEL: DESIGN-FAIL: overflow 1801 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1013850 | kv3_pc | generate_abstract | 2.8 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-649224 | ot_s81sl_leaf__t3 | 5_1_grt | 0.4 | last meaningful line 0.2 h ago (389/1396 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 11.8 | last meaningful line 3.5 h ago (1561/2578 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 67.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1076866-17048 | 1076866 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-119385-2121 | 119385 | route | 0.6 | last meaningful line 0.0 h ago (434/434 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-333514-2637 | 333514 | route | 0.6 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3714123-25053 | 3714123 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3716951-23001 | 3716951 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3733552-599 | 3733552 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-51511-10702 | 51511 | route | 0.7 | last meaningful line 0.0 h ago (434/434 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 16.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_1026896_short_88b61ed2e2 | so_1026896_short_88b61ed2e2 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 4_1_cts | 7.9 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl086d85ba-41994 | sle_su_l0 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.8 | last meaningful line 4.5 h ago (418/1439 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.1 | last meaningful line 2.5 h ago (70/70 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 20.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3545376-0-check | ot-rb-3545376-0-check | check | 0.4 | last meaningful line 0.0 h ago (10427/10427 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-20097-17850 | 20097 | route | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | parent_only.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | parent | 0.7 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3575465-21357 | 3575465 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3798355-18413 | 3798355 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3802141-16274 | 3802141 | route | 0.3 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-4063802-4945 | 4063802 | base.drc | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4179638-19980 | 4179638 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-2414666 | s2eco-dp_kv3_pv_v1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v4e-3518930-ins | s2eco-dp_kv3_pv_v4e-3518930-ins | s2close_sk | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 0.5 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 0.1 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 0.4 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_2165960_short_d5ff5524ea | so_2165960_short_d5ff5524ea | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_4037741_ff_80543 | so_4037741_ff_80543 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_4037741_tt_80543 | so_4037741_tt_80543 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_4161538_ff_28127 | so_4161538_ff_28127 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4161538_tt_28127 | so_4161538_tt_28127 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_75170_ff_55206 | so_75170_ff_55206 | sta | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_75170_tt_55206 | so_75170_tt_55206 | sta | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 4.5 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (429/430 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-kit-948366 | kit | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8779/8779 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kit-963935 | kit | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (8779/8779 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 13.4 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-2791723 | slw_su_l0 | abstract_exact | 4.1 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-684544 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | hungry_chebyshev | hungry_chebyshev | netinfo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 19.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | otrun_grt | 2.4 | last meaningful line 0.7 h ago (2516/2517 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | 5_1_grt | 2.4 | last meaningful line 1.3 h ago (1857/2864 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1664841-22571 | 1664841 | run | 1.0 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1978456-24253 | 1978456 | route | 0.6 | last meaningful line 0.2 h ago (402/402 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1987006-15159 | 1987006 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-2183225-12705 | 2183225 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2281668-29881 | 2281668 | base.drc | 0.1 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-485277-8504 | 485277 | route | 2.0 | last meaningful line 0.1 h ago (402/402 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-1551218 | s2eco-dp_kv3_pv_v3n | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-sle_su_l1__cl5ea486db-341124 | s2eco-sle_su_l1 | route | 2.1 | last meaningful line 0.2 h ago (490/490 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | seamrev_01632750a7 | seamrev_01632750a7 | check | 1.5 | last meaningful line 1.3 h ago (129/129 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | seamrev_0c1ef400a0 | seamrev_0c1ef400a0 | check | 0.6 | last meaningful line 0.5 h ago (119/119 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_3a88c78102 | seamrev_3a88c78102 | check | 1.5 | last meaningful line 1.3 h ago (132/132 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | seamrev_6a2d6df4d4 | seamrev_6a2d6df4d4 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_c6b4e01463 | seamrev_c6b4e01463 | check | 1.4 | last meaningful line 1.3 h ago (129/129 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | seamrev_c7c57c05e1 | seamrev_c7c57c05e1 | check | 0.7 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_c823190812 | seamrev_c823190812 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_ed33695e9b | seamrev_ed33695e9b | check | 0.1 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1104881 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 4.1 | last meaningful line 0.2 h ago (258/258 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-2056597 | kv3_hub_Eo | 2_1_floorplan | 0.5 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1451526 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-2434929 | kv3_sys_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (2365/2365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3875162 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 0.6 | repair_Violations best 6875 last 6875 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | otrun_grt | 0.5 | last meaningful line 0.1 h ago (1795/1795 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | ot-rb-3864408-0-check | ot-rb-3864408-0-check | check | 1.4 | last meaningful line 0.1 h ago (21423/21423 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2813860-4557 | 2813860 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2910878-22383 | 2910878 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | pipe_runs_t1_2 | pipe_runs_t1_2 | drt | 3.8 | last meaningful line 0.2 h ago (783/783 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | seamrev_033000a8d6 | seamrev_033000a8d6 | check | 0.5 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_038555a6da | seamrev_038555a6da | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | seamrev_14e4ea8279 | seamrev_14e4ea8279 | check | 0.6 | last meaningful line 0.5 h ago (123/123 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_16fd380d38 | seamrev_16fd380d38 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_4ef192f477 | seamrev_4ef192f477 | check | 0.6 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_84fec1983f | seamrev_84fec1983f | check | 0.6 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_a97d3eaec6 | seamrev_a97d3eaec6 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | seamrev_b43cccbe9b | seamrev_b43cccbe9b | check | 0.4 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_cb23bd1e82 | seamrev_cb23bd1e82 | check | 0.4 | last meaningful line 0.3 h ago (121/121 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-P-T6-M11 | closure-svc-lo-m11-P-T6-M11 | 4_1_cts | 3.0 | last meaningful line 3.0 h ago (17725/17725 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__eng-818822 | phy_bridge__eng | 5_2_route | 0.7 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.6 | repair_Viol best 4069 last 4069 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-160142 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 1.1 | repair_Viol best 4457 last 4457 rows 1306 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 5.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-109969-22507 | 109969 | route | 1.2 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1582126-21336 | 1582126 | route | 0.4 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-203073-16100 | 203073 | route | 1.1 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2164844-24301 | 2164844 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-4142242-9087 | 4142242 | route | 1.3 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-668808-11437 | 668808 | base.drc | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-740149-4740 | 740149 | base.drc | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-784260-1485 | 784260 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-827183-30471 | 827183 | base.drc | 0.7 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_0142682e74 | seamrev_0142682e74 | check | 0.9 | last meaningful line 0.8 h ago (127/127 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | seamrev_06c125380a | seamrev_06c125380a | check | 0.9 | last meaningful line 0.9 h ago (92/92 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | seamrev_0aba5032ad | seamrev_0aba5032ad | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_29aba44b4f | seamrev_29aba44b4f | check | 1.1 | last meaningful line 1.0 h ago (127/127 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_30e9dc6763 | seamrev_30e9dc6763 | regrid2 | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | seamrev_377d9d619a | seamrev_377d9d619a | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | seamrev_3e5dd990ef | seamrev_3e5dd990ef | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_48946b19df | seamrev_48946b19df | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | seamrev_4c52486649 | seamrev_4c52486649 | regrid2 | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_65c1f24a21 | seamrev_65c1f24a21 | regrid2 | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | seamrev_7e37f0fe86 | seamrev_7e37f0fe86 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | seamrev_8b4396e14a | seamrev_8b4396e14a | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_9caf2f47c9 | seamrev_9caf2f47c9 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_ac02ab23c3 | seamrev_ac02ab23c3 | check | 1.1 | last meaningful line 1.0 h ago (129/129 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_b37a5a5cdb | seamrev_b37a5a5cdb | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_be21332a54 | seamrev_be21332a54 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | seamrev_c9e9fa8fdf | seamrev_c9e9fa8fdf | check | 1.1 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_d80c7f001d | seamrev_d80c7f001d | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_e3556e0995 | seamrev_e3556e0995 | check | 0.2 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_ea1dbe1368 | seamrev_ea1dbe1368 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_ee3143dfd9 | seamrev_ee3143dfd9 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (222/222 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | selrange | 2.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 3.9 | last meaningful line 0.3 h ago (368/372 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 4.0 | drt_violations best 4948 last 4948 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.5 | repair_Viol best 4027 last 4027 rows 1096 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-4128933 | svc_hi_dsdv_svc_rs__t3 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (392/392 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3881783 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.4 | repair_Viol best 4040 last 4040 rows 721 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3328535 | svc_lo_dsdv_svc_rs__t3 | port_bind | 0.6 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 3.1 | last meaningful line 1.9 h ago (1890/1891 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-114020-27199 | 114020 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2429838-924 | 2429838 | route | 1.1 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2448143-19311 | 2448143 | route | 1.0 | last meaningful line 0.1 h ago (400/400 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3693866-27006 | 3693866 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-4012678-9283 | 4012678 | drc_truth | 0.3 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | s81columns1221_p8A_eco | s81columns1221_p8A_eco | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_3c694e315d | seamrev_3c694e315d | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_498756e3db | seamrev_498756e3db | check | 0.4 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_4c993bd911 | seamrev_4c993bd911 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_8ac82d72af | seamrev_8ac82d72af | check | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_e42abd3d36 | seamrev_e42abd3d36 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_3583530_short_b353a1f9b2 | so_3583530_short_b353a1f9b2 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3805022_short_af0042796a | so_3805022_short_af0042796a | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.8 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.8 |  | NO-DATA: empty log |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2325676 | slw_su_l0 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2272041 | slw_su_l0 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (789/806 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 20.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2990190-31382 | 2990190 | macros_only_21 | 1.0 | last meaningful line 0.0 h ago (527/527 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3570336-23215 | 3570336 | base.drc | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 29.3 |  | NO-DATA: no log found |  |
| intel3 | seamrev_7d5b161cde | seamrev_7d5b161cde | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_4105457_ff_25340 | so_4105457_ff_25340 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | so_4105457_tt_25340 | so_4105457_tt_25340 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2001280-11044 | 2001280 | macros_only.clip | 1.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561-ins | s2eco-dp_col_h9_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1467781 | s2eco-dp_col_h9_r2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-pass2-col_h9_r0_p5__t1__pvc93af856 | s2eco-pass2-col_h9_r0_p5__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3909661_ff_71112 | so_3909661_ff_71112 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3909661_tt_71112 | so_3909661_tt_71112 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-pass3-col_h9_r1__t1__cl49d7a23e__pva2370bfd | s2eco-pass3-col_h9_r1__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2817516 | s2eco-dp_col_h9_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2165602-16548 | 2165602 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2165603-16738 | 2165603 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-49470 | s2eco-dp_col_h10_r0_p4__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2739558 | s2eco-dp_col_h9_r0_p4__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | generate_abstract | 9.8 | last meaningful line 0.7 h ago (15/15 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 2.1 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 21.1 | drt_violations best 754 last 1359 rows 19 | before-window best 776, window best 754 | PROGRESS: drt_violations improved 2.8 % in window |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 79.4 | last meaningful line 4.0 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
