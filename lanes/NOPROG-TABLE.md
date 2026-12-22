# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 12:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'YOUNG': 110, 'NO-DATA': 36, 'KEEP': 10, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2168492 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 17.9 | drt_violations best 1922 last 1922 rows 11 | before-window best 60196, window best 1922 | R5 iteration 10 report: 1892 o | DRT-BOX-STALL: iteration 10 report: 1892 of 1922 markers inside one 100 um box at x450 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-3598862 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 37.0 | drt_violations best 1652 last 3793 rows 22 | before-window best 1652, window best 3793 | NO-PROGRESS: drt_violations best 3793 vs 1652 before window: < 2 % in 7.5 h | REPORT-ONLY: lane-own kit (S81-OVFSTOP-10 decides; |
| epyc10 | dpkit-kv3_hgi_v8-2025500 | kv3_hgi_v8 | 5_2_route | 7.5 | drt_violations best 145102 last 145102 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1013850 | kv3_pc | 5_2_route | 0.5 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3428981 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 9.5 | last meaningful line 1.3 h ago (1561/2570 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 65.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3574064-0-digest | ot-rb-3574064-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3951800-0-digest | ot-rb-3951800-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1823267-2283 | 1823267 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 14.2 |  | NO-DATA: no log found |  |
| epyc10 | s81columns1221_p9A_eco | s81columns1221_p9A_eco | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_27e1572370 | seamrev_27e1572370 | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | seamrev_413162d05a | seamrev_413162d05a | check | 0.0 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_9958e35eab | seamrev_9958e35eab | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_d4be14dfbd | seamrev_d4be14dfbd | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | seamrev_e32ddd46d8 | seamrev_e32ddd46d8 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1092356_short_0114babfbd | so_1092356_short_0114babfbd | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1450078_ff_83393 | so_1450078_ff_83393 | sta | 0.3 | last meaningful line 0.0 h ago (65278/65278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1450078_tt_83393 | so_1450078_tt_83393 | sta | 0.3 | last meaningful line 0.0 h ago (65285/65285 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1822162_pg_87422 | so_1822162_pg_87422 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t10-633975 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 8.3 | last meaningful line 3.8 h ago (61/61 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-550172 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 8.3 | last meaningful line 3.8 h ago (72/72 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 3_3_place_gp | 5.7 | overflow best 0.0997 last 0.0997 rows 197 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l0__cl7a55c676-3691861 | sle_su_l0 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (334/335 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3052553 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 9.5 | last meaningful line 2.3 h ago (418/1431 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2413225 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.9 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 17.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3184118-0-check | ot-rb-3184118-0-check | check | 1.3 | last meaningful line 0.1 h ago (15372/15372 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | ot-rb-731693-0-check | ot-rb-731693-0-check | check | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-782177-0-check | ot-rb-782177-0-check | check | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-791519-0-check | ot-rb-791519-0-check | check | 0.1 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-771905-9167 | 771905 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-824768-20224 | 824768 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-875534-1023 | 875534 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v4e-3650884-ins | s2eco-dp_kv3_pv_v4e-3650884-ins | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | so_3116754_ff_79283 | so_3116754_ff_79283 | s2close_sk | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_3116754_tt_79283 | so_3116754_tt_79283 | s2close_sk | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_3291905_pg_68570 | so_3291905_pg_68570 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_9054_short_6368563f60 | so_9054_short_6368563f60 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | 5_2_route | 2.2 | last meaningful line 0.2 h ago (433/434 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.1 | last meaningful line 1.3 h ago (336/336 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_l0__cl76fb247e-2791723 | slw_su_l0 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 17.3 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grt-pvso_t2_rs | m11hi-nr34-grt-pvso_t2_rs | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (1304/1304 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | m11hi-nr34-grt-rs_t3 | m11hi-nr34-grt-rs_t3 | 5_1_grt | 0.1 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-187639-21584 | 187639 | route | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-203245-7288 | 203245 | route | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-253177-22687 | 253177 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3939560-9981 | 3939560 | macros_only_2 | 0.7 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-78118-31463 | 78118 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-95686-31567 | 95686 | route | 0.2 | last meaningful line 0.1 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-98512-11719 | 98512 | base.drc | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_b1a50f1e87 | seamrev_b1a50f1e87 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | sle_sutapq_ffi | sle_sutapq_ffi | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | sle_sutapq_tt | sle_sutapq_tt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_3707083_ff_26589 | so_3707083_ff_26589 | s2close_sk | 1.0 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3707083_tt_26589 | so_3707083_tt_26589 | s2close_sk | 1.0 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1104881 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-2730813 | hd_lep0N | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t3-1411914 | ot_s81sl_leaf__t3 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-phy_bridge__2-2229574 | phy_bridge__2 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (293/294 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | m11hi-nr34-pvso_t2 | m11hi-nr34-pvso_t2 | otrun | 0.9 | last meaningful line 0.3 h ago (180/180 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1405033-32659 | 1405033 | bm | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1469201-20977 | 1469201 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1544888-20265 | 1544888 | bm | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-382946-11334 | 382946 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-428360-8897 | 428360 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-549912-21885 | 549912 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-986964-19636 | 986964 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | pipe_runs_t1_2 | pipe_runs_t1_2 | drt | 1.5 | last meaningful line 0.0 h ago (603/603 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | pipe_runs_t1_4 | pipe_runs_t1_4 | drt | 2.2 | last meaningful line 0.2 h ago (744/744 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | pipe_runs_t2_1 | pipe_runs_t2_1 | drt | 1.5 | last meaningful line 0.0 h ago (944/944 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | seamrev_2c146afffa | seamrev_2c146afffa | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_beae63ee85 | seamrev_beae63ee85 | check | 0.9 | last meaningful line 0.8 h ago (127/127 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_2729071_short_2686106a7c | so_2729071_short_2686106a7c | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_713225_short_e1d6ed88d5 | so_713225_short_e1d6ed88d5 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-P-T6-M11 | closure-svc-lo-m11-P-T6-M11 | 4_1_cts | 0.8 | last meaningful line 0.7 h ago (17725/17725 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-1221998-10824 | 1221998 | base.drc | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1634877-23313 | 1634877 | mdrc.run | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1656191-2359 | 1656191 | pe_old | 0.4 | last meaningful line 0.1 h ago (215/215 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1728266-21953 | 1728266 | route | 0.4 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1749367-19322 | 1749367 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1757074-4048 | 1757074 | passes | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1970345-15673 | 1970345 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2023757-9373 | 2023757 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2037263-14051 | 2037263 | base.drc | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2065373-16909 | 2065373 | deck_pin | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2081220-12873 | 2081220 | passes | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2334883-16307 | 2334883 | base.drc | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbf_q01_s2-840432 | s2eco-dp_cbf_q01_s2 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8d9b5d53e-2870653 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_050a55e4a5 | seamrev_050a55e4a5 | check | 0.0 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_0af21b179d | seamrev_0af21b179d | passes | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_2273792319 | seamrev_2273792319 | check | 0.1 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_23698f568d | seamrev_23698f568d | check | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_282c4a6156 | seamrev_282c4a6156 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_32d73c54e0 | seamrev_32d73c54e0 | check | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_38c1a10722 | seamrev_38c1a10722 | check | 0.2 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_7026343c1b | seamrev_7026343c1b | check | 0.3 | last meaningful line 0.2 h ago (164/164 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | seamrev_8113922a08 | seamrev_8113922a08 | check | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_a0259789d0 | seamrev_a0259789d0 | check | 0.2 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_b3a47c357e | seamrev_b3a47c357e | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | seamrev_b6f5cffc56 | seamrev_b6f5cffc56 | check | 0.5 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | seamrev_be1c3dd67d | seamrev_be1c3dd67d | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | seamrev_c7c6880d2f | seamrev_c7c6880d2f | passes | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | seamrev_e6e35af011 | seamrev_e6e35af011 | check | 0.0 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | slwpr_suc | slwpr_suc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.8 | last meaningful line 0.5 h ago (365/1374 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3343651 | dsdv_slice_c1x_C__t9 | 5_1_grt | 8.9 | last meaningful line 2.0 h ago (386/1403 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1788980 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 1.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-hd_lep0N-2375850 | hd_lep0N | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (327/328 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-445699 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 2.5 | overflow best 0.8491 last 0.8491 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | m11hi-nr34-grt-pvso_t1 | m11hi-nr34-grt-pvso_t1 | otrun_grt | 0.8 | last meaningful line 0.0 h ago (1824/1824 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | ot-canary-484043 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-265132-1-check | ot-rb-265132-1-check | check | 1.9 | last meaningful line 0.1 h ago (10444/10444 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | ot-rb-3732288-0-check | ot-rb-3732288-0-check | check | 0.5 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | ot-rb-398697-2-check_digest | ot-rb-398697-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2085599-9066 | 2085599 | landing | 1.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2710085-10986 | 2710085 | route | 1.1 | last meaningful line 0.1 h ago (409/409 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2841207-15339 | 2841207 | route | 1.0 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-first_kv_leaf_t5-575613 | s2eco-first_kv_leaf_t5 | route | 2.3 | last meaningful line 0.2 h ago (450/450 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | s81columns1221_p8A_eco | s81columns1221_p8A_eco | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_04a4384c9a | seamrev_04a4384c9a | check | 0.0 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_0d80a00576 | seamrev_0d80a00576 | regrid2 | 0.7 | last meaningful line 0.7 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | seamrev_54707eddfe | seamrev_54707eddfe | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_96fc4b0220 | seamrev_96fc4b0220 | check | 0.8 | last meaningful line 0.8 h ago (118/118 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_3629088_short_b353a1f9b2 | so_3629088_short_b353a1f9b2 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-493554 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t57-1132913 | ot_s81sl_leaf__t57 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-slw_su_l0__cl1a1c1f8f-2749498 | slw_su_l0 | abstract_exact_cuts | 4.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-slw_su_l0__cl1e5219ea-2667301 | slw_su_l0 | abstract_exact_cuts | 4.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t5-1692461 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 2.5 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 17.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1138650-3059 | 1138650 | bm | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3054001-19287 | 3054001 | route | 4.4 | last meaningful line 0.2 h ago (563/563 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | otc-997922-1497 | 997922 | bm | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2312760 | s2eco-dp_kv3_pc_v1 | - | 4.2 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | - | 27.1 |  | NO-DATA: no log found |  |
| intel3 | s81columns1221_ca574_eco | s81columns1221_ca574_eco | - | 10.2 |  | NO-DATA: no log found |  |
| intel3 | s81columns1221_ca911s9_eco | s81columns1221_ca911s9_eco | - | 3.1 |  | NO-DATA: no log found |  |
| intel3 | seamrev_017fad19eb | seamrev_017fad19eb | check | 0.3 | last meaningful line 0.3 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_19061ba7e4 | seamrev_19061ba7e4 | check | 0.3 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_39b3d9ff43 | seamrev_39b3d9ff43 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_8bcf36fcb7 | seamrev_8bcf36fcb7 | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1013511_short_c942d6ac7b | so_1013511_short_c942d6ac7b | abstract_exact_cuts | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1043289_short_5dbc5b28c1 | so_1043289_short_5dbc5b28c1 | abstract_exact_cuts | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-550277-2695 | 550277 | witness_parent | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4134177 | s2eco-dp_col_h9_r1__t1 | - | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-2325387 | s2eco-dp_col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-pass2-col_h9_r0_p5__t1__pvc93af856 | s2eco-pass2-col_h9_r0_p5__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_258070_pg_1051 | so_258070_pg_1051 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_274302_ff_63507 | so_274302_ff_63507 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3331793 | s2eco-dp_col_h9_r2__t1 | - | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1588071_ff_75960 | so_1588071_ff_75960 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1588071_tt_75960 | so_1588071_tt_75960 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-49470 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | headlep0n_tapbal | headlep0n_tapbal | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-1204333-10919 | 1204333 | route | 7.8 | last meaningful line 0.1 h ago (555/555 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1634249-32036 | 1634249 | route | 7.6 | last meaningful line 0.2 h ago (480/480 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 18.9 | drt_violations best 754 last 2818 rows 18 | before-window best 784, window best 754 | PROGRESS: drt_violations improved 3.8 % in window |  |
| epyc9 | otc-479720-26751 | 479720 | route | 7.6 | last meaningful line 0.2 h ago (484/484 lines) | PROGRESS: log still growing |  |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 77.2 | last meaningful line 1.8 h ago (3565/3565 lines) | PROGRESS: log still growing |  |
| intel3 | otc-2077726-22282 | 2077726 | route | 7.8 | last meaningful line 0.2 h ago (471/471 lines) | PROGRESS: log still growing |  |
| intel3 | otc-2157240-23140 | 2157240 | route | 7.7 | last meaningful line 0.1 h ago (472/472 lines) | PROGRESS: log still growing |  |
