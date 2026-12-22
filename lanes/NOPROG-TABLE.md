# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'YOUNG': 106, 'NO-DATA': 30, 'KEEP': 6, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 17.6 | drt_violations best 1922 last 1922 rows 11 | before-window best 60196, window best 1922 | R5 iteration 10 report: 1892 o | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-3598862 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 36.7 | drt_violations best 1652 last 3793 rows 22 | before-window best 1652, window best 3793 | NO-PROGRESS: drt_violations best 3793 vs 1652 before window: < 2 % in 7.5 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 7.3 | drt_violations best 145102 last 145102 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1013850 | kv3_pc | 5_1_grt | 0.3 | last meaningful line 0.2 h ago (334/1349 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 9.3 | last meaningful line 1.0 h ago (1561/2568 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 64.9 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-295483-3-check_gaps | ot-rb-295483-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-3951800-0-digest | ot-rb-3951800-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-1535907-14224 | 1535907 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 13.9 |  | NO-DATA: no log found |  |
| epyc10 | s81columns1221_p9A_eco | s81columns1221_p9A_eco | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_0924da2222 | seamrev_0924da2222 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_fa6ef74de3 | seamrev_fa6ef74de3 | check | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1092356_ff_5971 | so_1092356_ff_5971 | sta | 0.2 | last meaningful line 0.0 h ago (1598/1598 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1092356_tt_5971 | so_1092356_tt_5971 | sta | 0.2 | last meaningful line 0.0 h ago (2300/2300 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1450078_ff_83393 | so_1450078_ff_83393 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_1450078_tt_83393 | so_1450078_tt_83393 | sta | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_874090_short_19bd416723 | so_874090_short_19bd416723 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_DIE-S81_tiles_a5b_r03_03_t5_6 | tiles_DIE-S81_tiles_a5b_r03_03_t5_6 | drt | 0.2 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 7.8 | last meaningful line 3.3 h ago (61/61 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.8 | last meaningful line 3.3 h ago (72/72 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 3_3_place_gp | 5.2 | overflow best 0.3022 last 0.516 rows 169 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 9.0 | last meaningful line 1.8 h ago (418/1429 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 17.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3184118-0-check | ot-rb-3184118-0-check | check | 0.8 | last meaningful line 0.1 h ago (15364/15364 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-179292-18265 | 179292 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v4e-3650884-ins | s2eco-dp_kv3_pv_v4e-3650884-ins | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-slw_su_l0__cl76fb247e-1461147 | s2eco-slw_su_l0 | route | 1.7 | last meaningful line 0.0 h ago (806/806 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | s81sp-k4b-16799 | s81sp-k4b | grt | 0.1 | last meaningful line 0.0 h ago (943/943 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3116754_ff_79283 | so_3116754_ff_79283 | s2close_sk | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_3116754_tt_79283 | so_3116754_tt_79283 | s2close_sk | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_3291905_ff_68570 | so_3291905_ff_68570 | s2close_sk | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_3291905_tt_68570 | so_3291905_tt_68570 | s2close_sk | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_9054_ff_42182 | so_9054_ff_42182 | sta | 0.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_9054_tt_42182 | so_9054_tt_42182 | sta | 0.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 2.0 | last meaningful line 0.3 h ago (431/432 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 10.9 | last meaningful line 1.0 h ago (336/336 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-2791723 | slw_su_l0 | postcts_gate_FF | 1.6 | last meaningful line 0.0 h ago (720/720 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 17.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3771903-10182 | 3771903 | route | 0.6 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3939560-9981 | 3939560 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | otc-4187692-5090 | 4187692 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_b1a50f1e87 | seamrev_b1a50f1e87 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3387242_ff_35110 | so_3387242_ff_35110 | s2close_sk | 1.1 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_3707083_ff_26589 | so_3707083_ff_26589 | s2close_sk | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_3707083_tt_26589 | so_3707083_tt_26589 | s2close_sk | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | so_4041293_short_3e62f1bcb8 | so_4041293_short_3e62f1bcb8 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1104881 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-2730813 | hd_lep0N | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-phy_bridge__2-2229574 | phy_bridge__2 | 5_2_route | 1.1 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | headlep0n_tapbal | headlep0n_tapbal | 4_2_tapbal_grt | 0.6 | last meaningful line 0.2 h ago (72/73 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | m11hi-nr34-pvso_t2 | m11hi-nr34-pvso_t2 | otrun | 0.7 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | m11hi-nr34-rs_t6 | m11hi-nr34-rs_t6 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | m11hi-nr34-t5 | m11hi-nr34-t5 | otrun | 0.2 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1108270-17159 | 1108270 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1126980-14600 | 1126980 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-896467-3468 | 896467 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-907955-25499 | 907955 | bm | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | pipe_runs_t1_2 | pipe_runs_t1_2 | drt | 1.3 | last meaningful line 0.1 h ago (597/597 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | pipe_runs_t1_4 | pipe_runs_t1_4 | drt | 2.0 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | pipe_runs_t2_1 | pipe_runs_t2_1 | drt | 1.3 | last meaningful line 0.0 h ago (822/822 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | pipe_runs_t3_1 | pipe_runs_t3_1 | drt | 1.3 | last meaningful line 0.0 h ago (947/947 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | seamrev_2c146afffa | seamrev_2c146afffa | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_beae63ee85 | seamrev_beae63ee85 | check | 0.6 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_248041_short_27a629be06 | so_248041_short_27a629be06 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2729071_ff_18715 | so_2729071_ff_18715 | sta | 1.0 | last meaningful line -0.0 h ago (17126/17126 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_2729071_tt_18715 | so_2729071_tt_18715 | sta | 1.0 | last meaningful line -0.0 h ago (29277/29277 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_713225_ff_6108 | so_713225_ff_6108 | sta | 0.2 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_713225_tt_6108 | so_713225_tt_6108 | sta | 0.2 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-P-T6-M11 | closure-svc-lo-m11-P-T6-M11 | 4_1_cts | 0.5 | last meaningful line 0.5 h ago (17725/17725 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1221998-10824 | 1221998 | base.drc | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1634877-23313 | 1634877 | mdrc.run | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1656191-2359 | 1656191 | pe_old | 0.2 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1728266-21953 | 1728266 | route | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1749367-19322 | 1749367 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1757074-4048 | 1757074 | passes | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1826551-25080 | 1826551 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1840236-5934 | 1840236 | route | 0.1 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1882833-22513 | 1882833 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1922304-26471 | 1922304 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1934079-146 | 1934079 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-840432 | s2eco-dp_cbf_q01_s2 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_0af21b179d | seamrev_0af21b179d | passes | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_23698f568d | seamrev_23698f568d | check | 0.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_32d73c54e0 | seamrev_32d73c54e0 | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_56bc189192 | seamrev_56bc189192 | pin_gap | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_7026343c1b | seamrev_7026343c1b | check | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_8113922a08 | seamrev_8113922a08 | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_b6f5cffc56 | seamrev_b6f5cffc56 | check | 0.2 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | sle_sutapq | sle_sutapq | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | slwpr_suc | slwpr_suc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_1943401_ff_69052 | so_1943401_ff_69052 | sta | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1943401_tt_69052 | so_1943401_tt_69052 | sta | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (365/1372 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 5_1_grt | 8.7 | last meaningful line 1.8 h ago (386/1403 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-hd_lep0N-2375850 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 1.5 | last meaningful line 0.3 h ago (325/326 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-445699 | svc_lo_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.2959 last 0.2959 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 0.6 | last meaningful line 0.1 h ago (1676/1676 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | ot-rb-265132-1-check | ot-rb-265132-1-check | check | 1.7 | last meaningful line 0.2 h ago (10440/10440 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | ot-rb-3732288-0-check | ot-rb-3732288-0-check | check | 0.3 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-398697-0-check | ot-rb-398697-0-check | check | 2.3 | last meaningful line 0.1 h ago (15380/15380 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2085599-9066 | 2085599 | landing | 1.2 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2710085-10986 | 2710085 | route | 0.8 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2841207-15339 | 2841207 | route | 0.8 | last meaningful line 0.1 h ago (399/399 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-575613 | s2eco-first_kv_leaf_t5 | route | 2.0 | last meaningful line 0.2 h ago (448/448 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | s81columns1221_p8A_eco | s81columns1221_p8A_eco | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_0d80a00576 | seamrev_0d80a00576 | check | 0.4 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_54707eddfe | seamrev_54707eddfe | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | seamrev_96fc4b0220 | seamrev_96fc4b0220 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_bc3d73ce17 | seamrev_bc3d73ce17 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3629088_tt_94904 | so_3629088_tt_94904 | sta | 0.3 | last meaningful line 0.0 h ago (52530/52530 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2749498 | slw_su_l0 | 6_report | 4.3 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2667301 | slw_su_l0 | 6_report | 4.4 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t5-1692461 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 17.7 |  | NO-DATA: no log found |  |
| intel3 | otc-2157240-23140 | 2157240 | route | 7.5 | last meaningful line 0.2 h ago (468/468 lines) | YOUNG: evidence 7.5 h < 7.5 h |  |
| intel3 | otc-3054001-19287 | 3054001 | route | 4.1 | last meaningful line 0.2 h ago (561/561 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-306009-31927 | 306009 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-4096964-20997 | 4096964 | merged_8 | 0.6 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-449362-31198 | 449362 | bm | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-479715-16568 | 479715 | bm | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-596317-23435 | 596317 | bm | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-621795-25408 | 621795 | bm | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2312760 | s2eco-dp_kv3_pc_v1 | - | 4.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 26.8 |  | NO-DATA: no log found |  |
| intel3 | s81columns1221_ca574_eco | s81columns1221_ca574_eco | - | 9.9 |  | NO-DATA: no log found |  |
| intel3 | s81columns1221_ca911s9_eco | s81columns1221_ca911s9_eco | - | 2.8 |  | NO-DATA: no log found |  |
| intel3 | seamrev_017fad19eb | seamrev_017fad19eb | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_14017f3ff7 | seamrev_14017f3ff7 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_19061ba7e4 | seamrev_19061ba7e4 | check | 0.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_4418f4cd96 | seamrev_4418f4cd96 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | seamrev_8bcf36fcb7 | seamrev_8bcf36fcb7 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1532921-29571 | 1532921 | shorts | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177 | s2eco-dp_col_h9_r1__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-2325387 | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2830472 | s2eco-dp_col_h9_r1__t1 | - | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-49470 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-3691861 | sle_su_l0 | 5_1_grt | 0.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 7.6 | last meaningful line 0.2 h ago (551/551 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 7.3 | last meaningful line 0.2 h ago (478/478 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 18.6 | drt_violations best 754 last 2818 rows 18 | before-window best 785, window best 754 | PROGRESS: drt_violations improved 3.9 % in window |  |
| epyc9 | otc-479720-26751 | 479720 | route | 7.4 | last meaningful line 0.2 h ago (482/482 lines) | PROGRESS: log still growing |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 76.9 | last meaningful line 1.5 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
| intel3 | otc-2077726-22282 | 2077726 | route | 7.5 | last meaningful line 0.1 h ago (469/469 lines) | PROGRESS: log still growing |  |
