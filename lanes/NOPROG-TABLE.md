# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 16:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 74, 'NO-DATA': 34, 'KEEP': 8, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 22.9 | drt_violations best 754 last 1048 rows 20 | before-window best 754, window best 1048 | NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 5.8 | drt_violations best 2036 last 2036 rows 13 | R5 iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 21.9 | drt_violations best 1770 last 1770 rows 15 | before-window best 2890, window best 1770 | R5 iteration 10 report: 1892 of | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | acl-56366 | acl | s2close.queue | 2.4 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 69.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2672668-0-digest | ot-rb-2672668-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3109084-24029 | 3109084 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3714123-25053 | 3714123 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-3716951-23001 | 3716951 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 18.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2067960_short_88b61ed2e2 | so_2067960_short_88b61ed2e2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_2670755_pg_61923 | so_2670755_pg_61923 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3007476_short_7bf7521a79 | so_3007476_short_7bf7521a79 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 3.1 | last meaningful line 0.8 h ago (359/361 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 9.7 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 5.9 | last meaningful line 4.3 h ago (70/70 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 21.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3545376-1-check | ot-rb-3545376-1-check | check | 1.6 | last meaningful line 0.1 h ago (10444/10444 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-20097-17850 | 20097 | route | 1.8 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2096942-10292 | 2096942 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-214055-30544 | 214055 | route | 1.6 | last meaningful line 0.1 h ago (409/409 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | merged_0 | 3.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2426961-12072 | 2426961 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | macros_only_4 | 2.5 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-313041-27221 | 313041 | route | 1.6 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3802141-16274 | 3802141 | route | 2.1 | last meaningful line 0.0 h ago (450/450 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-494541-16828 | 494541 | route | 1.4 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-860561 | s2eco-dp_kv3_pv_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 3.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 2.2 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 1.9 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 2.2 | last meaningful line 0.2 h ago (405/405 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 6.2 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 3.8 | last meaningful line 0.5 h ago (439/440 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-kit-948366 | kit | 4_1_cts | 3.5 | last meaningful line 0.3 h ago (8916/8916 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-kit-963935 | kit | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (8929/8929 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-684544 | svc_lo_dsdv_svc_rs__t1 | 3_4_place_resized | 3.6 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 21.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | otrun_grt | 4.1 | last meaningful line 0.7 h ago (2522/2523 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-1978456-24253 | 1978456 | route | 2.3 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-2388830-7187 | 2388830 | route | 1.7 | last meaningful line 0.1 h ago (426/426 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-3139661-10648 | 3139661 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-3232432-3911 | 3232432 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-3387445-24444 | 3387445 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3473660-22321 | 3473660 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-3048719 | s2eco-dp_kv3_pv_v3n | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_06b041eab3 | seamrev_06b041eab3 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_0c46ab53c1 | seamrev_0c46ab53c1 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_0d727d0669 | seamrev_0d727d0669 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | seamrev_6f0856cc26 | seamrev_6f0856cc26 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | thirsty_wright | thirsty_wright | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-2056597 | kv3_hub_Eo | 3_3_place_gp | 2.2 | overflow best 0.0993 last 0.5682 rows 376 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1451526 | kv3_hub_Wo | 3_3_place_gp | 2.4 | overflow best 0.0984 last 0.0994 rows 147 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_io_ft-3039976 | kv3_io_ft | 5_2_route | 1.7 | drt_violations best 12609 last 12609 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft_v1-3016431 | kv3_io_ft_v1 | 5_2_route | 1.7 | drt_violations best 13276 last 13276 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 2.1 | last meaningful line 1.5 h ago (2504/3517 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3875162 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 4_1_cts | 2.4 | repair_Violations best 898 last 1414 rows 52 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | 5_1_grt | 2.2 | last meaningful line 0.8 h ago (1859/2866 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-4013638-1655 | 4013638 | route | 1.1 | last meaningful line 0.0 h ago (436/436 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-828095-14079 | 828095 | parent_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | seamrev_d1e6f69d0a | seamrev_d1e6f69d0a | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_1509568_ff_11168 | so_1509568_ff_11168 | sta | 0.1 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_1509568_tt_11168 | so_1509568_tt_11168 | sta | 0.1 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_754964_pg_14826 | so_754964_pg_14826 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__eng-818822 | phy_bridge__eng | 5_2_route | 2.5 | drt_violations best 3693 last 3693 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.2388 last 0.2388 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-160142 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.9 | overflow best 0.1983 last 0.1983 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 6.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 1.2 | last meaningful line 0.2 h ago (21418/21418 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-0-check | ot-rb-3168230-0-check | check | 1.1 | last meaningful line 0.1 h ago (21414/21414 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-0-check | ot-rb-3396133-0-check | check | 0.9 | last meaningful line 0.1 h ago (332414/332414 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-0-check | ot-rb-3402092-0-check | check | 0.9 | last meaningful line 0.2 h ago (21200/21200 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-3491980-0-check | ot-rb-3491980-0-check | check | 0.8 | last meaningful line 0.1 h ago (21200/21200 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-0-check | ot-rb-3623110-0-check | check | 0.7 | last meaningful line 0.0 h ago (21197/21197 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1582126-21336 | 1582126 | route | 2.2 | last meaningful line 0.1 h ago (442/442 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 1.5 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 1.3 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 1.1 | last meaningful line 0.2 h ago (488/488 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3405636-13506 | 3405636 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 0.8 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_3ffe520cc7 | seamrev_3ffe520cc7 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_7fe11db2c2 | seamrev_7fe11db2c2 | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_de42fd50e5 | seamrev_de42fd50e5 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (396/397 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (392/393 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 5.6 | last meaningful line 2.0 h ago (368/1387 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 2.2 | last meaningful line 0.0 h ago (878/878 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3328535 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.3 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 4.8 | last meaningful line 3.5 h ago (1892/1893 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-1103833-32019 | 1103833 | macros_only_31 | 1.1 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1991228-1511 | 1991228 | truth | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-2366847-20150 | 2366847 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-581259 | s2eco-first_kv_leaf_t5 | route | 0.5 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | seamrev_42f2d1502d | seamrev_42f2d1502d | check | 0.5 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 3.6 | last meaningful line 0.8 h ago (366/1379 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 4.5 | last meaningful line 1.3 h ago (367/1382 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2325676 | slw_su_l0 | 5_2_route | 3.2 | drt_violations best 52205 last 52205 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2272041 | slw_su_l0 | 5_2_route | 3.2 | drt_violations best 6685 last 6685 rows 2 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 21.9 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 31.1 |  | NO-DATA: no log found |  |
| intel3 | so_4105457_pg_25340 | so_4105457_pg_25340 | pg_check | 1.1 | last meaningful line 0.5 h ago (50/50 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2001280-11044 | 2001280 | deck_pin | 3.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1467781 | s2eco-dp_col_h9_r2__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-pass3-col_h9_r1__t1__cl49d7a23e__pva2370bfd | s2eco-pass3-col_h9_r1__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-823558 | s2eco-dp_col_h9_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 13.5 | last meaningful line 5.3 h ago (1561/2582 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | pregrt_ff_hold | 1.4 | repair_TNS best 0 last 0 rows 508 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.1 | last meaningful line 0.0 h ago (836/836 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 3.8 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 81.2 | last meaningful line 5.8 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
