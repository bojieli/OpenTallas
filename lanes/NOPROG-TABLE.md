# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 68, 'NO-DATA': 30, 'KEEP': 8, 'PROGRESS': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 23.1 | drt_violations best 754 last 1048 rows 20 | before-window best 754, window best 1048 | NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 6.0 | drt_violations best 2036 last 2036 rows 13 | before-window best 30427, window best 2036 | R5 iteration 10 report: 2114 o | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 22.1 | drt_violations best 1770 last 1770 rows 15 | before-window best 2446, window best 1770 | R5 iteration 10 report: 1892 of | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 81.4 | last meaningful line 6.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc10 | acl-56366 | acl | s2close.queue | 2.7 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 69.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-2672668-0-digest | ot-rb-2672668-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3514719-23580 | 3514719 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3714123-25053 | 3714123 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3716951-23001 | 3716951 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3430495 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 18.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 3.3 | last meaningful line 1.0 h ago (359/361 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 9.9 | last meaningful line 0.1 h ago (367/367 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 6.1 | last meaningful line 4.5 h ago (70/70 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 22.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3545376-3-check_digest | ot-rb-3545376-3-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-20097-17850 | 20097 | route | 2.0 | last meaningful line 0.2 h ago (272/272 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-2096942-10292 | 2096942 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-214055-30544 | 214055 | route | 1.9 | last meaningful line 0.2 h ago (411/411 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | deck_pin | 3.3 | last meaningful line 2.7 h ago (1/1 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-2426961-12072 | 2426961 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | merged_16 | 2.7 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-313041-27221 | 313041 | route | 1.8 | last meaningful line 0.2 h ago (264/264 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3802141-16274 | 3802141 | route | 2.3 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-494541-16828 | 494541 | route | 1.7 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-860561 | s2eco-dp_kv3_pv_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 2.5 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 2.1 | last meaningful line 0.1 h ago (407/407 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 2.4 | last meaningful line 0.2 h ago (448/448 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 6.5 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 4.1 | last meaningful line 0.5 h ago (441/442 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | dpkit-kit-948366 | kit | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (8947/8947 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-kit-963935 | kit | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (9059/9059 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-684544 | svc_lo_dsdv_svc_rs__t1 | 3_4_place_resized | 3.9 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 21.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | otrun_grt | 4.4 | last meaningful line 0.8 h ago (2522/2523 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | ot-rb-3681852-0-check | ot-rb-3681852-0-check | check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1978456-24253 | 1978456 | route | 2.6 | last meaningful line 0.1 h ago (474/474 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-3505678-11570 | 3505678 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3555745-11355 | 3555745 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-3048719 | s2eco-dp_kv3_pv_v3n | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_0c46ab53c1 | seamrev_0c46ab53c1 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Eo-2056597 | kv3_hub_Eo | 3_3_place_gp | 2.5 | overflow best 0.084 last 0.0989 rows 439 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1451526 | kv3_hub_Wo | 3_4_place_resized | 2.7 | last meaningful line 0.1 h ago (490/490 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft_v1-3016431 | kv3_io_ft_v1 | 5_2_route | 2.0 | drt_violations best 13276 last 13276 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 2.4 | last meaningful line 1.8 h ago (2504/3519 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3875162 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | otrun_grt | 2.6 | repair_Violations best 627 last 627 rows 91 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | otrun_grt | 2.5 | last meaningful line 0.1 h ago (3020/3021 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-1864829-29057 | 1864829 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-4013638-1655 | 4013638 | route | 1.4 | last meaningful line 0.0 h ago (446/446 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-828095-14079 | 828095 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | seamrev_b5460c7b29 | seamrev_b5460c7b29 | check | 0.2 | last meaningful line 0.2 h ago (125/125 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_1509568_short_74238911ba | so_1509568_short_74238911ba | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__eng-818822 | phy_bridge__eng | 5_2_route | 2.7 | drt_violations best 3693 last 3693 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 2.6 | last meaningful line 0.1 h ago (514/514 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-160142 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 3.1 | last meaningful line -0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 7.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 1.5 | last meaningful line 0.4 h ago (21418/21418 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-0-check | ot-rb-3168230-0-check | check | 1.3 | last meaningful line 0.2 h ago (21416/21416 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-0-check | ot-rb-3396133-0-check | check | 1.2 | last meaningful line 0.1 h ago (332416/332416 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-0-check | ot-rb-3402092-0-check | check | 1.2 | last meaningful line 0.2 h ago (21202/21202 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | ot-rb-3491980-0-check | ot-rb-3491980-0-check | check | 1.1 | last meaningful line 0.1 h ago (21204/21204 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-0-check | ot-rb-3623110-0-check | check | 1.0 | last meaningful line 0.1 h ago (21199/21199 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1582126-21336 | 1582126 | route | 2.4 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 1.7 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 1.6 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 1.4 | last meaningful line 0.1 h ago (492/492 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 1.1 | last meaningful line 0.2 h ago (513/513 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_3ffe520cc7 | seamrev_3ffe520cc7 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | seamrev_7fe11db2c2 | seamrev_7fe11db2c2 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | seamrev_de42fd50e5 | seamrev_de42fd50e5 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (398/399 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 4.0 | last meaningful line 0.4 h ago (392/393 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 5.9 | last meaningful line 2.3 h ago (368/1387 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3328535 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.6 | overflow best 0.6618 last 0.6618 rows 28 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 5.1 | last meaningful line 3.8 h ago (1892/1893 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-1103833-32019 | 1103833 | merged_2 | 1.3 | last meaningful line 0.0 h ago (2124/2124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2366847-20150 | 2366847 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2599985-26229 | 2599985 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-581259 | s2eco-first_kv_leaf_t5 | route | 0.8 | last meaningful line 0.0 h ago (479/479 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | seamrev_9d2477837d | seamrev_9d2477837d | check | 0.2 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 3.8 | last meaningful line 1.0 h ago (366/1381 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 3.8 | last meaningful line 0.3 h ago (55/55 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 4.7 | last meaningful line 1.5 h ago (367/1384 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2325676 | slw_su_l0 | 5_2_route | 3.5 | drt_violations best 4166 last 4166 rows 3 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2272041 | slw_su_l0 | 6_report | 3.5 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 22.2 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 31.3 |  | NO-DATA: no log found |  |
| intel3 | so_4105457_pg_25340 | so_4105457_pg_25340 | pg_check | 1.3 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2001280-11044 | 2001280 | merged_24 | 3.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3680574-6688 | 3680574 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-823558 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.4 | last meaningful line 0.0 h ago (864/864 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_io_ft-3039976 | kv3_io_ft | 5_2_route | 2.0 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 4.1 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
