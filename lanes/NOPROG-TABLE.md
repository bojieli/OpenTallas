# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 31, 'KEEP': 7, 'PROGRESS': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 23.6 | drt_violations best 754 last 1024 rows 21 | before-window best 754, window best 1024 | NO-PROGRESS: drt_violations best 1024 vs 754 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 6.5 | drt_violations best 1979 last 1979 rows 14 | before-window best 30427, window best 1979 | R5 iteration 10 report: 2114 o | DRT-BOX-STALL: iteration 10 report: 2114 of 2114 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 22.6 | drt_violations best 1770 last 1770 rows 15 | before-window best 2184, window best 1770 | R5 iteration 10 report: 1892 of | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 81.9 | last meaningful line 6.5 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 6.4 | grt rounds 11 overflow 5:118347 -> 6:87945 -> 7:66566 -> 8:34259 -> 9:28598 -> 10:23221 | GRT-LABEL: DESIGN-FAIL: overflow 23221 at round 10 > 1000 |  |
| epyc10 | acl-56366 | acl | s2close.queue | 3.2 | last meaningful line 3.0 h ago (5/5 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 69.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3714123-25053 | 3714123 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3716951-23001 | 3716951 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-3822559 | s2eco-dp_kv3_hgi_v8 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r8b421e514-3430495 | s2eco-dp_kv3_pc | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 18.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v5-3747500 | s2eco-dp_kv3_pv_v5 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-hd_lep0N-2158098 | hd_lep0N | 5_1_grt | 3.8 | last meaningful line 1.5 h ago (359/361 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 10.4 | last meaningful line 0.2 h ago (373/373 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-592877 | sle_su_l0 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (695/695 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 6.6 | last meaningful line 5.0 h ago (70/70 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 22.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3545376-4-check_gaps | ot-rb-3545376-4-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-20097-17850 | 20097 | route | 2.5 | last meaningful line 0.5 h ago (273/273 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-214055-30544 | 214055 | route | 2.4 | last meaningful line 0.2 h ago (415/415 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-2159100-16073 | 2159100 | merged_3 | 3.8 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2426961-12072 | 2426961 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888214-21226 | 2888214 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2888610-9624 | 2888610 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2889364-19417 | 2889364 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2984199-15514 | 2984199 | merged_8 | 3.2 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-313041-27221 | 313041 | route | 2.3 | last meaningful line 0.1 h ago (400/400 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-3340137-1965 | 3340137 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3802141-16274 | 3802141 | route | 2.8 | last meaningful line 0.1 h ago (464/464 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-494541-16828 | 494541 | route | 2.2 | last meaningful line 0.3 h ago (271/271 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v1-860561 | s2eco-dp_kv3_pv_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pve-1708135 | s2eco-dp_kv3_pve | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_su_l0__cl086d85ba-3470998 | s2eco-sle_su_l0 | route | 3.0 | last meaningful line 0.2 h ago (454/454 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl1a1c1f8f-3834969 | s2eco-slw_su_l0 | route | 2.6 | last meaningful line 0.2 h ago (451/451 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-3507478 | s2eco-slw_su_l0 | route | 2.9 | last meaningful line 0.1 h ago (458/458 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-418828 | dsdv_slice_iq_C__t1 | 5_2_route | 4.6 | drt_violations best 197275 last 197275 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t1-684544 | svc_lo_dsdv_svc_rs__t1 | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 22.0 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | 5_1_grt | 4.9 | last meaningful line 4.3 h ago (1503/2520 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-3993326-27855 | 3993326 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v3n-3739535-ins | s2eco-dp_kv3_pv_v3n-3739535-ins | s2close_sk | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_2b3e5739ed | seamrev_2b3e5739ed | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | zen_galileo | zen_galileo | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1623600 | dsdv_slice_c1x_C__t8 | selrange | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_hub_Eo-2056597 | kv3_hub_Eo | 3_4_place_resized | 3.0 | last meaningful line 0.2 h ago (508/508 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1451526 | kv3_hub_Wo | 3_5_place_dp | 3.2 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-3039976 | kv3_io_ft | abstract_exact_cuts | 2.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft_v1-3016431 | kv3_io_ft_v1 | abstract_exact_cuts | 2.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2243001 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 2.9 | last meaningful line 2.3 h ago (2504/3521 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-pvso_t2 | m11hi-nr34-grt-pvso_t2 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | otrun_grt | 3.0 | last meaningful line 0.1 h ago (3032/3033 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-4013638-1655 | 4013638 | route | 1.9 | last meaningful line 0.1 h ago (503/503 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-828095-14079 | 828095 | merged_23 | 1.3 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_a3c5b8986f | seamrev_a3c5b8986f | check | 0.2 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2639607_short_de1bd91afa | so_2639607_short_de1bd91afa | abstract_exact_cuts | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2727170_short_f0b7238ebd | so_2727170_short_f0b7238ebd | abstract_exact_cuts | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-phy_bridge__eng-818822 | phy_bridge__eng | abstract_exact_cuts | 3.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-1011895 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 3.1 | overflow best 0.3295 last 0.3295 rows 35 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-160142 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 3.6 | last meaningful line 0.2 h ago (147/147 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 7.5 |  | NO-DATA: no log found |  |
| epyc8 | mystifying_chaum | mystifying_chaum | rip | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2877772-0-check | ot-rb-2877772-0-check | check | 2.0 | last meaningful line 0.1 h ago (21424/21424 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | ot-rb-3168230-0-check | ot-rb-3168230-0-check | check | 1.8 | last meaningful line 0.2 h ago (21422/21422 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | ot-rb-3396133-0-check | ot-rb-3396133-0-check | check | 1.7 | last meaningful line 0.1 h ago (332422/332422 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | ot-rb-3402092-0-check | ot-rb-3402092-0-check | check | 1.7 | last meaningful line 0.1 h ago (21206/21206 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | ot-rb-3491980-0-check | ot-rb-3491980-0-check | check | 1.6 | last meaningful line 0.2 h ago (21210/21210 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ot-rb-3623110-0-check | ot-rb-3623110-0-check | check | 1.5 | last meaningful line 0.1 h ago (21203/21203 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-2562032-18204 | 2562032 | route | 2.2 | last meaningful line 0.2 h ago (275/275 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2793180-22770 | 2793180 | route | 2.1 | last meaningful line 0.2 h ago (359/359 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-3067792-29474 | 3067792 | route | 1.9 | last meaningful line 0.2 h ago (496/496 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-3537940-31365 | 3537940 | route | 1.6 | last meaningful line 0.1 h ago (519/519 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-1418887 | s2eco-dp_cbf_q01_s2 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_de42fd50e5 | seamrev_de42fd50e5 | regrid2 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_1238683_short_e870df71bb | so_1238683_short_e870df71bb | abstract_exact_cuts | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | closure-svc-lo-qgrt-Q-T6-35 | closure-svc-lo-qgrt-Q-T6 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_2_route | 8.6 | last meaningful line 0.3 h ago (402/403 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-944971 | dsdv_slice_c1x_C__t6 | 5_2_route | 4.5 | last meaningful line 0.3 h ago (396/397 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.0 | last meaningful line 0.3 h ago (87/87 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3328535 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 5.6 | last meaningful line 0.2 h ago (2896/2896 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | otc-1103833-32019 | 1103833 | deck_pin | 1.8 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2599985-26229 | 2599985 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3307577-3218 | 3307577 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-581259 | s2eco-first_kv_leaf_t5 | route | 1.3 | last meaningful line 0.1 h ago (532/532 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | seamrev_2ed1f32047 | seamrev_2ed1f32047 | check | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1750880 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 4.3 | last meaningful line 1.5 h ago (366/1385 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 5.2 | last meaningful line 2.0 h ago (367/1388 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 22.7 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 31.8 |  | NO-DATA: no log found |  |
| intel3 | so_3350921_ff_30257 | so_3350921_ff_30257 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel3 | so_3350921_tt_30257 | so_3350921_tt_30257 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel3 | so_3540538_ff_88564 | so_3540538_ff_88564 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel3 | so_3540538_tt_88564 | so_3540538_tt_88564 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel3 | so_4105457_short_4e439c39a5 | so_4105457_short_4e439c39a5 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2001280-11044 | 2001280 | merged_34 | 3.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2618285-895 | 2618285 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1707532 | s2eco-dp_col_h10_r1__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3483561 | s2eco-dp_col_h9_r1__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-823558 | s2eco-dp_col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2400222 | s2eco-dp_col_h10_r1__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-2517378-14550 | 2517378 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 7.0 | drt_violations best 197275 last 197275 rows 1 | before-window best 197275, window best 197275 | PROGRESS: drt_violations: active iteration at 63035 < best completed total 197275 (in-iter |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.9 | last meaningful line 0.0 h ago (927/927 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 4.6 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
