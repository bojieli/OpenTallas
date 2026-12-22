# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 15:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 105, 'NO-DATA': 35, 'KEEP': 12, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 21.9 | drt_violations best 754 last 1048 rows 20 | before-window best 754, window best 1048 | NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 4.8 | drt_violations best 2183 last 2183 rows 10 | R5 iteration 5 report: 2287 of 2290 markers inside one 100 um box at x2300  | DRT-BOX-STALL: iteration 5 report: 2287 of 2290 markers inside one 100 um box at x2300 y150 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 20.9 | drt_violations best 1791 last 1791 rows 14 | before-window best 3550, window best 1791 | R5 iteration 10 report: 1892 of | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 2.6 | grt rounds 3 overflow 5:8734 -> 10:1801 -> 15:697 | GRT-LABEL: DESIGN-FAIL: overflow 1801 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 12.5 | last meaningful line 4.3 h ago (1561/2580 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 68.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-119385-2121 | 119385 | route | 1.4 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2075464-24189 | 2075464 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-333514-2637 | 333514 | route | 1.3 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-3714123-25053 | 3714123 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-3716951-23001 | 3716951 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-3733552-599 | 3733552 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-51511-10702 | 51511 | route | 1.4 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 17.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2067960_ff_97233 | so_2067960_ff_97233 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2067960_tt_97233 | so_2067960_tt_97233 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (283/295 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 4_1_cts | 8.7 | last meaningful line 0.0 h ago (15644/15644 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl086d85ba-41994 | sle_su_l0 | 3_5_place_dp | 0.8 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3266/3266 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 4.9 | last meaningful line 3.3 h ago (70/70 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 20.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3545376-1-check | ot-rb-3545376-1-check | check | 0.6 | last meaningful line 0.2 h ago (10428/10428 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1041608-19761 | 1041608 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-20097-17850 | 20097 | route | 0.8 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 0.6 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | macros_only_1 | 2.1 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | macros_only.clip | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-313041-27221 | 313041 | route | 0.6 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3802141-16274 | 3802141 | route | 1.1 | last meaningful line 0.2 h ago (263/263 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-494541-16828 | 494541 | route | 0.4 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-508633-20298 | 508633 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-860561-ins | s2eco-dp_kv3_pv_v1-860561-ins | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v4e-3518930 | s2eco-dp_kv3_pv_v4e | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 1.2 | last meaningful line 0.2 h ago (389/389 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 0.9 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 1.2 | last meaningful line 0.2 h ago (389/389 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_4161538_ff_28127 | so_4161538_ff_28127 | sta | 0.8 | last meaningful line -0.0 h ago (16825/16825 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_4161538_tt_28127 | so_4161538_tt_28127 | sta | 0.8 | last meaningful line 0.1 h ago (1899/1899 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 5.2 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 2.8 | last meaningful line 0.3 h ago (435/436 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-kit-948366 | kit | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (8839/8839 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-kit-963935 | kit | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (8839/8839 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-684544 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.6 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 20.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | 5_1_grt | 3.1 | last meaningful line 2.5 h ago (1503/2514 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | 5_1_grt | 3.1 | last meaningful line 2.0 h ago (1857/2870 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | otc-1978456-24253 | 1978456 | route | 1.3 | last meaningful line 0.2 h ago (412/412 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2388830-7187 | 2388830 | route | 0.7 | last meaningful line 0.0 h ago (400/400 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2489850-11062 | 2489850 | route | 0.6 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2596064-6168 | 2596064 | route | 0.4 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2601969-26334 | 2601969 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-2662708-2823 | 2662708 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2767010-2315 | 2767010 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-485277-8504 | 485277 | route | 2.8 | last meaningful line 0.2 h ago (446/446 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-1551218 | s2eco-dp_kv3_pv_v3n | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_01efb58687 | seamrev_01efb58687 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_6a2d6df4d4 | seamrev_6a2d6df4d4 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | seamrev_786ac8c951 | seamrev_786ac8c951 | regrid2 | 0.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_c10f16663d | seamrev_c10f16663d | check | 0.4 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_ccabfbad00 | seamrev_ccabfbad00 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_e9eef127cd | seamrev_e9eef127cd | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_ed33695e9b | seamrev_ed33695e9b | check | 0.9 | last meaningful line 0.8 h ago (134/134 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | so_2608789_pg_84031 | so_2608789_pg_84031 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_2746629_ff_70366 | so_2746629_ff_70366 | sta | 0.2 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2746629_tt_70366 | so_2746629_tt_70366 | sta | 0.2 | last meaningful line 0.0 h ago (659/659 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1104881 | dsdv_slice_c1x_C__t8 | 3_4_place_resized | 4.9 | last meaningful line 0.0 h ago (463/463 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-2056597 | kv3_hub_Eo | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6915 last 0.6915 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1451526 | kv3_hub_Wo | 3_1_place_gp_skip_io | 1.4 | overflow best 0.3932 last 0.3932 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_io_ft-3039976 | kv3_io_ft | 5_2_route | 0.7 | last meaningful line 0.1 h ago (320/321 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft_v1-3016431 | kv3_io_ft_v1 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (340/340 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (2504/3511 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3875162 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.5551 last 0.5551 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 1.4 | repair_Violations best 1944 last 1944 rows 102 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | otrun_grt | 1.2 | last meaningful line 0.4 h ago (2013/2014 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | ot-rb-3864408-2-check_digest | ot-rb-3864408-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3319819-12363 | 3319819 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3459556-13492 | 3459556 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-4013638-1655 | 4013638 | route | 0.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-45140-30096 | 45140 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_23ea594dea | seamrev_23ea594dea | check | 0.5 | last meaningful line 0.4 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_3a9685bac3 | seamrev_3a9685bac3 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_ab1ff4f028 | seamrev_ab1ff4f028 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_ce8b6c2b64 | seamrev_ce8b6c2b64 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-P-T6-M11 | closure-svc-lo-m11-P-T6-M11 | 4_1_cts | 3.8 | last meaningful line 3.7 h ago (17725/17725 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__eng-818822 | phy_bridge__eng | 5_2_route | 1.5 | last meaningful line 0.1 h ago (278/279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.3 | last meaningful line 0.2 h ago (1526/1526 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-160142 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8879 last 0.8879 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 5.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 0.2 | last meaningful line 0.0 h ago (21285/21285 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-0-check | ot-rb-3168230-0-check | check | 0.1 | last meaningful line 0.0 h ago (21278/21278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1582126-21336 | 1582126 | route | 1.2 | last meaningful line 0.1 h ago (385/385 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 0.5 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2766233-1443 | 2766233 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 0.3 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 0.1 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3075993-22618 | 3075993 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_24d51969c6 | seamrev_24d51969c6 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_255d599c14 | seamrev_255d599c14 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_3e5dd990ef | seamrev_3e5dd990ef | regrid2 | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | seamrev_72eb04cc38 | seamrev_72eb04cc38 | check | 0.5 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_8b4396e14a | seamrev_8b4396e14a | regrid2 | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_8eab98e7a8 | seamrev_8eab98e7a8 | check | 0.1 | last meaningful line 0.1 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_9caf2f47c9 | seamrev_9caf2f47c9 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | seamrev_ae71c78178 | seamrev_ae71c78178 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_b37a5a5cdb | seamrev_b37a5a5cdb | regrid2 | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_d80c7f001d | seamrev_d80c7f001d | regrid2 | 1.1 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | seamrev_dbf29d3b27 | seamrev_dbf29d3b27 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_ef13393120 | seamrev_ef13393120 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | seamrev_f95fdc6799 | seamrev_f95fdc6799 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | crazy_curie | crazy_curie | short | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.8 | last meaningful line 0.3 h ago (388/389 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 2.7 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 4.6 | last meaningful line 1.0 h ago (368/1381 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7002 last 0.7002 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-4128933 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9569 last 0.9569 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3881783 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.1 | overflow best 0.6565 last 0.6565 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3328535 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 3.8 | last meaningful line 2.7 h ago (1890/1891 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-1103833-32019 | 1103833 | parent | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1136366-3982 | 1136366 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2448143-19311 | 2448143 | route | 1.8 | last meaningful line 0.1 h ago (450/450 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-801959-24140 | 801959 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-958699-16027 | 958699 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-581259-ins | s2eco-first_kv_leaf_t5-581259-ins | drv | 0.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | seamrev_0ca6ea24b1 | seamrev_0ca6ea24b1 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_92ac435229 | seamrev_92ac435229 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.5 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 3.5 | last meaningful line 0.3 h ago (367/1374 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2325676 | slw_su_l0 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2272041 | slw_su_l0 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 20.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2990190-31382 | 2990190 | merged_24 | 1.8 | last meaningful line 0.0 h ago (824/824 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 30.1 |  | NO-DATA: no log found |  |
| intel3 | so_4105457_pg_25340 | so_4105457_pg_25340 | pg_check | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2001280-11044 | 2001280 | macros_only_32 | 2.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1467781 | s2eco-dp_col_h9_r2__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_600064_ff_4764 | so_600064_ff_4764 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_600064_tt_4764 | so_600064_tt_4764 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-pass3-col_h9_r1__t1__cl49d7a23e__pva2370bfd | s2eco-pass3-col_h9_r1__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-42115-23202 | 42115 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_921859_ff_27024 | so_921859_ff_27024 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_921859_tt_27024 | so_921859_tt_27024 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2739558 | s2eco-dp_col_h9_r0_p4__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 14.1 | last meaningful line 0.0 h ago (742/742 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 2.8 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | m11hi-nr34-grt-t5 | m11hi-nr34-grt-t5 | otrun_grt | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 80.2 | last meaningful line 4.8 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
