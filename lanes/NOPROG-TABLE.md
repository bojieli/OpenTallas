# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 15:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 105, 'NO-DATA': 29, 'KEEP': 10, 'PROGRESS': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 22.1 | drt_violations best 754 last 1048 rows 20 | before-window best 754, window best 1048 | NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 5.0 | drt_violations best 2114 last 2114 rows 11 | R5 iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 21.1 | drt_violations best 1791 last 1791 rows 14 | before-window best 3550, window best 1791 | R5 iteration 10 report: 1892 of | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-56366 | acl | s2close.queue | 1.6 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 12.8 | last meaningful line 4.5 h ago (1561/2580 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 68.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-119385-2121 | 119385 | route | 1.6 | last meaningful line 0.0 h ago (759/759 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2119767-28013 | 2119767 | stage1 | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-333514-2637 | 333514 | route | 1.6 | last meaningful line 0.0 h ago (465/465 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3714123-25053 | 3714123 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3716951-23001 | 3716951 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3733552-599 | 3733552 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 17.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | so_2067960_tt_97233 | so_2067960_tt_97233 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (359/361 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 4_1_cts | 8.9 | last meaningful line 0.3 h ago (15644/15644 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3423/3423 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 5.1 | last meaningful line 3.5 h ago (70/70 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 21.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3545376-1-check | ot-rb-3545376-1-check | check | 0.9 | last meaningful line 0.1 h ago (10432/10432 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1041608-19761 | 1041608 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 1.0 | last meaningful line 0.5 h ago (142/142 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 0.9 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | macros_only_15 | 2.3 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | macros_only_12 | 1.7 | last meaningful line -0.0 h ago (167/167 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-313041-27221 | 313041 | route | 0.8 | last meaningful line 0.3 h ago (136/136 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3802141-16274 | 3802141 | route | 1.3 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-494541-16828 | 494541 | route | 0.7 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-508633-20298 | 508633 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-860561 | s2eco-dp_kv3_pv_v1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 2.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 1.5 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 1.1 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 1.4 | last meaningful line 0.1 h ago (395/395 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_4161538_ff_28127 | so_4161538_ff_28127 | sta | 1.0 | last meaningful line 0.2 h ago (91723/91723 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_4161538_tt_28127 | so_4161538_tt_28127 | sta | 1.0 | last meaningful line 0.1 h ago (91753/91753 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 5.5 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 3.1 | last meaningful line 0.5 h ago (435/436 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | dpkit-kit-948366 | kit | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (8887/8887 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-kit-963935 | kit | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (8914/8914 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-684544 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.9 | last meaningful line 0.0 h ago (832/832 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 20.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | 5_1_grt | 3.4 | last meaningful line 2.8 h ago (1503/2516 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | 5_1_grt | 3.4 | last meaningful line 2.3 h ago (1857/2874 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1978456-24253 | 1978456 | route | 1.6 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-2388830-7187 | 2388830 | route | 1.0 | last meaningful line 0.2 h ago (410/410 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-2489850-11062 | 2489850 | route | 0.8 | last meaningful line 0.1 h ago (387/387 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2596064-6168 | 2596064 | route | 0.6 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2601969-26334 | 2601969 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-2662708-2823 | 2662708 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2767010-2315 | 2767010 | macros_only_1 | 0.4 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2921850-23757 | 2921850 | s2close_sk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2921855-2238 | 2921855 | s2close_sk | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-485277-8504 | 485277 | route | 3.0 | last meaningful line 0.2 h ago (448/448 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | seamrev_01efb58687 | seamrev_01efb58687 | check | 1.0 | last meaningful line 0.9 h ago (118/118 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | seamrev_786ac8c951 | seamrev_786ac8c951 | check | 1.0 | last meaningful line 0.8 h ago (120/120 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | seamrev_945c7edd75 | seamrev_945c7edd75 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_c10f16663d | seamrev_c10f16663d | check | 0.6 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_ccabfbad00 | seamrev_ccabfbad00 | regrid2 | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | seamrev_ed33695e9b | seamrev_ed33695e9b | check | 1.1 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_2608789_short_9d13c03eed | so_2608789_short_9d13c03eed | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2746629_short_3ecdae8dd9 | so_2746629_short_3ecdae8dd9 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | affectionate_driscoll | affectionate_driscoll | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1104881 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 5.1 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-2056597 | kv3_hub_Eo | 3_1_place_gp_skip_io | 1.5 | overflow best 0.1457 last 0.1457 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1451526 | kv3_hub_Wo | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-3039976 | kv3_io_ft | 5_2_route | 1.0 | last meaningful line 0.1 h ago (328/329 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft_v1-3016431 | kv3_io_ft_v1 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (347/348 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 1.4 | last meaningful line 0.8 h ago (2504/3513 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3875162 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.4 | last meaningful line 0.1 h ago (658/658 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 4_1_cts | 1.6 | repair_Violations best 1257 last 1257 rows 127 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (1859/1863 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-t5 | m11hi-nr34-grt-t5 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (1438/1440 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | naughty_bhabha | naughty_bhabha | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3864408-3-check_gaps | ot-rb-3864408-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-105810-587 | 105810 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-4013638-1655 | 4013638 | route | 0.4 | last meaningful line 0.1 h ago (172/172 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-467175-14025 | 467175 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_3a9685bac3 | seamrev_3a9685bac3 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | seamrev_4e8cdefa7d | seamrev_4e8cdefa7d | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_ab1ff4f028 | seamrev_ab1ff4f028 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-P-T6-M11 | closure-svc-lo-m11-P-T6-M11 | 4_1_cts | 4.0 | last meaningful line 4.0 h ago (17725/17725 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__eng-818822 | phy_bridge__eng | 5_2_route | 1.7 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-160142 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.4249 last 0.4249 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 6.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 0.5 | last meaningful line 0.0 h ago (21406/21406 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-0-check | ot-rb-3168230-0-check | check | 0.3 | last meaningful line 0.2 h ago (21287/21287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-0-check | ot-rb-3396133-0-check | check | 0.2 | last meaningful line 0.0 h ago (332257/332257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-0-check | ot-rb-3402092-0-check | check | 0.2 | last meaningful line 0.0 h ago (21067/21067 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-3491980-0-check | ot-rb-3491980-0-check | check | 0.1 | last meaningful line 0.0 h ago (21064/21064 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1582126-21336 | 1582126 | route | 1.4 | last meaningful line 0.1 h ago (389/389 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 0.7 | last meaningful line 0.2 h ago (142/142 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 0.6 | last meaningful line 0.1 h ago (227/227 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 0.4 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3405636-13506 | 3405636 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | practical_napier | practical_napier | netdiff.json | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_24d51969c6 | seamrev_24d51969c6 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | seamrev_255d599c14 | seamrev_255d599c14 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | seamrev_72eb04cc38 | seamrev_72eb04cc38 | check | 0.7 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | seamrev_8eab98e7a8 | seamrev_8eab98e7a8 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_ae71c78178 | seamrev_ae71c78178 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_dbf29d3b27 | seamrev_dbf29d3b27 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | seamrev_ef13393120 | seamrev_ef13393120 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | seamrev_f95fdc6799 | seamrev_f95fdc6799 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 7.1 | last meaningful line 0.3 h ago (390/391 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 3.0 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 4.9 | last meaningful line 1.2 h ago (368/1381 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.5 | overflow best 0.863 last 0.8667 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-4128933 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.5111 last 0.5111 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3881783 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.4 | overflow best 0.2704 last 0.2787 rows 43 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3328535 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | funny_chebyshev | funny_chebyshev | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 4.1 | last meaningful line 2.8 h ago (1892/1893 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | otc-1103833-32019 | 1103833 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-1385503-19067 | 1385503 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2448143-19311 | 2448143 | route | 2.0 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-801959-24140 | 801959 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-581259-ins | s2eco-first_kv_leaf_t5-581259-ins | drv | 0.7 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | seamrev_92ac435229 | seamrev_92ac435229 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (366/368 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.8 | last meaningful line 0.2 h ago (220/220 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 3.7 | last meaningful line 0.5 h ago (367/1376 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2325676 | slw_su_l0 | 5_2_route | 2.5 | last meaningful line 0.0 h ago (328/329 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2272041 | slw_su_l0 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (332/333 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 21.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2990190-31382 | 2990190 | shorts | 2.0 |  | NO-DATA: empty log |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 30.3 |  | NO-DATA: no log found |  |
| intel3 | so_4105457_pg_25340 | so_4105457_pg_25340 | pg_check | 0.3 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2001280-11044 | 2001280 | macros_only_27 | 2.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1467781 | s2eco-dp_col_h9_r2__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_600064_short_6c2ff3dc88 | so_600064_short_6c2ff3dc88 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-pass3-col_h9_r1__t1__cl49d7a23e__pva2370bfd | s2eco-pass3-col_h9_r1__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_90132_pg_79372 | so_90132_pg_79372 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_921859_short_5a6d19c013 | so_921859_short_5a6d19c013 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2739558 | s2eco-dp_col_h9_r0_p4__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 14.4 | last meaningful line 0.0 h ago (779/779 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 3.1 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 80.4 | last meaningful line 5.0 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
