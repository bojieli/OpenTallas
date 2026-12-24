# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-23 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 132, 'NO-DATA': 33, 'PROGRESS': 14, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-511996 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 18.2 | grt_overflow best 0 last 298 rows 2 | before-window best 0, window best 298 | NO-PROGRESS: grt_overflow best 298 vs 0 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CLOSURE-SVC-LO decides; |
| epyc13 | m11hi-nr34-t6rsa13c | m11hi-nr34-t6rsa13c | 5_1_grt | 7.9 | grt rounds 16 overflow 10:2765 -> 11:2190 -> 12:2312 -> 13:1655 -> 14:1472 -> 15:1314 | GRT-LABEL: DESIGN-FAIL: overflow 2765 at round 10 > 1000 |  |
| epyc10 | otc-1761543-5656 | 1761543 | merged_0 | 3.7 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2837850-19798 | 2837850 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-574070-29625 | 574070 | macros_only_3 | 1.7 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-849039 | s2eco-dp_kv3_pv_v4n | - | 6.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-sc1_eco_eco-2512542 | s2eco-sc1_eco_eco | route | 3.1 | last meaningful line 0.1 h ago (577/577 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | so_2879522_ff_83380 | so_2879522_ff_83380 | k3_clk_d | 0.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2879522_tt_83380 | so_2879522_tt_83380 | k3_clk_d | 0.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 10.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 10.9 |  | NO-DATA: no log found |  |
| epyc10 | so_518617_short_fe84b8f3b5 | so_518617_short_fe84b8f3b5 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 50.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-349982-0-check | ot-rb-349982-0-check | check | 0.8 | last meaningful line 0.0 h ago (21002/21002 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1140212-16024 | 1140212 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-1459959-11632 | 1459959 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1506679-13183 | 1506679 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1581626-25873 | 1581626 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1601620-18893 | 1601620 | parent | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1624592-25530 | 1624592 | check | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-358431-4745 | 358431 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-358541-3449 | 358541 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-367782-7179 | 367782 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-736805-29376 | 736805 | deck_pin | 0.5 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-777648-11332 | 777648 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-896356-29177 | 896356 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | prd-s2eco-dp_phy_bridge__8_12-3520233 | s2eco-dp_phy_bridge__8_12 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | seamrev_086528bafe | seamrev_086528bafe | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_0939d0aa6b | seamrev_0939d0aa6b | check | 0.2 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_1bfa971d49 | seamrev_1bfa971d49 | check | 0.2 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_22f8696295 | seamrev_22f8696295 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_31778d38c0 | seamrev_31778d38c0 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_6997478995 | seamrev_6997478995 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1428297_ff_68314 | so_1428297_ff_68314 | sta | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1428297_tt_68314 | so_1428297_tt_68314 | sta | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1486104_ff_59658 | so_1486104_ff_59658 | sta | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1486104_tt_59658 | so_1486104_tt_59658 | sta | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1508756_ff_8773 | so_1508756_ff_8773 | sta | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1508756_tt_8773 | so_1508756_tt_8773 | sta | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_189447_ff_31436 | so_189447_ff_31436 | sta | 0.8 | last meaningful line 0.0 h ago (1730/1730 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_189447_tt_31436 | so_189447_tt_31436 | sta | 0.8 | last meaningful line 0.0 h ago (1731/1731 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_211532_short_54dc3460bb | so_211532_short_54dc3460bb | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_401186_ff_15092 | so_401186_ff_15092 | sta | 0.7 | last meaningful line -0.0 h ago (54253/54253 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_401186_tt_15092 | so_401186_tt_15092 | sta | 0.7 | last meaningful line -0.0 h ago (22347/22347 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3275503 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 2.9 | last meaningful line 1.5 h ago (137/137 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | selrange | 2.8 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-3394555 | dsdv_slice_c1x_C__t5 | selrange | 2.7 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | 5_2_route | 6.4 | last meaningful line 0.5 h ago (433/434 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-3281971 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 2.9 | last meaningful line 1.2 h ago (146/146 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-114117 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.8 | overflow best 0.6861 last 0.6861 rows 21 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.8 | overflow best 0.2938 last 0.3162 rows 228 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-114402 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (82/82 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-114491 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.8 | repair_Remaining best 327781 last 327781 rows 52 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-2646702 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2718278 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.5 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-114393 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.8 | overflow best 0.3013 last 0.508 rows 61 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1212549 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 5.1 | overflow best 0.8383 last 0.8383 rows 2 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1583751 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 4.7 | overflow best 0.4294 last 0.4294 rows 42 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 49.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-646975-601 | 646975 | shorts | 5.6 |  | NO-DATA: empty log |  |
| epyc14 | prd-s2eco-pv88_eco3-3350671 | s2eco-pv88_eco3 | route | 2.8 | last meaningful line 0.1 h ago (493/493 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v2_eco-1136897 | s2eco-slw_sc_v2_eco | route | 5.1 | last meaningful line 0.1 h ago (668/668 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | s81dsdvlive-iqcont2 | s81dsdvlive-iqcont2 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_22f8696295 | seamrev_22f8696295 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_2148402_ff_68191 | so_2148402_ff_68191 | sta | 4.1 | last meaningful line 2.0 h ago (18981/18981 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | so_2148402_tt_68191 | so_2148402_tt_68191 | sta | 4.1 | last meaningful line 1.5 h ago (19956/19956 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | so_3595728_pg_71478 | so_3595728_pg_71478 | pg_check | 0.1 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3999116_ff_54903 | so_3999116_ff_54903 | sta | 2.1 | last meaningful line 0.2 h ago (99488/99488 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | so_3999116_tt_54903 | so_3999116_tt_54903 | sta | 2.1 | last meaningful line 0.1 h ago (99497/99497 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | so_771931_ff_68494 | so_771931_ff_68494 | sta | 0.8 | last meaningful line 0.0 h ago (42101/42101 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_771931_tt_68494 | so_771931_tt_68494 | sta | 0.8 | last meaningful line 0.0 h ago (42117/42117 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_runs_kit2h_tiles_plan | tiles_runs_kit2h_tiles_plan | plan | 1.5 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | distracted_nobel | distracted_nobel | stage1 | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl19bb38ef-2605928 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.5832 last 0.5832 rows 21 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-329247 | svc_hi_dsdv_svc_rs__t4_att | 6_report | 19.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-2973903-0-check | ot-rb-2973903-0-check | check | 0.8 | last meaningful line 0.1 h ago (120888/120888 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-3884932-0-check | ot-rb-3884932-0-check | check | 0.3 | last meaningful line 0.1 h ago (15230/15230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-182631-13101 | 182631 | stage1 | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-776839-16204 | 776839 | shorts | 4.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-81000-7929 | 81000 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft-772550 | s2eco-dp_kv3_io_ft | s2close.queue | 2.0 | last meaningful line 2.0 h ago (22/22 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197-ins | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-3651197-ins | s2close.queue | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-pv88_eco3-3751401 | s2eco-pv88_eco3 | route | 0.3 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-sle_su_c_eco-651666 | s2eco-sle_su_c_eco | route | 4.0 | last meaningful line 0.2 h ago (554/554 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | seamrev_bcaecede00 | seamrev_bcaecede00 | check | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2973715_pg_23181 | so_2973715_pg_23181 | pg_check | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-3955669 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 10.8 | last meaningful line 4.3 h ago (59/59 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t7-1168773 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.9 | overflow best 0.2712 last 0.2712 rows 445 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v8-1301757 | kv3_hgi_v8 | generate_abstract | 9.8 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3893980 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.8 | overflow best 0.5583 last 0.5583 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v3-5334 | kv3_pv_v3 | 3_5_place_dp | 2.7 | last meaningful line 0.5 h ago (78/78 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 35.3 |  | NO-DATA: no log found |  |
| epyc8 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | 5_1_grt | 2.6 | last meaningful line 1.5 h ago (723/1730 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-2631060-20540 | 2631060 | macros_only_3 | 1.1 | last meaningful line 0.0 h ago (824/824 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3545735-25064 | 3545735 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | prd-s2eco-cc_eco3-300814 | s2eco-cc_eco3 | route | 2.5 | last meaningful line 0.1 h ago (499/499 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | so_2202695_tt_98009 | so_2202695_tt_98009 | sta | 1.3 | last meaningful line 0.0 h ago (90150/90150 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_398835_short_f43859de5d | so_398835_short_f43859de5d | generate_abstract | 0.1 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_518668_ff_14221 | so_518668_ff_14221 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_518668_tt_14221 | so_518668_tt_14221 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1353216 | kv3_hgi_v1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.4679 last 0.4679 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wo-1632738 | kv3_hub_Wo | 3_1_place_gp_skip_io | 0.2 | overflow best 0.741 last 0.741 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1891626 | kv3_pv_v1n | 3_5_place_dp | 7.8 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-543081 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.6 | last meaningful line 0.0 h ago (1233/1233 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-phy_bridge__8_12-1655067 | phy_bridge__8_12 | 3_3_place_gp | 0.2 | overflow best 0.1433 last 0.1463 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-phy_bridge__8_12-3678242 | phy_bridge__8_12 | abstract_exact | 6.4 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw2-t1r2 | m11hi-nr34-grtw2-t1r2 | otrun_grtw | 1.3 | last meaningful line 0.4 h ago (842/843 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | ot-rb-1844514-0-check | ot-rb-1844514-0-check | check | 0.0 | last meaningful line 0.0 h ago (21008/21008 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1579552-20415 | 1579552 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1618326-30195 | 1618326 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1670658-6246 | 1670658 | abstract_exact | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1686177-31801 | 1686177 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1806329-24525 | 1806329 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1862948-13723 | 1862948 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3588779-19376 | 3588779 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_20a2772f1a | seamrev_20a2772f1a | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_4ae849f74d | seamrev_4ae849f74d | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | seamrev_6cbd8b81ef | seamrev_6cbd8b81ef | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_adf44c1ca1 | seamrev_adf44c1ca1 | check | 0.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | seamrev_d5cef0bb55 | seamrev_d5cef0bb55 | check | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | seamrev_ec19c79e1a | seamrev_ec19c79e1a | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-926240 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6204 last 0.6204 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | ot-rb-1293657-0-check | ot-rb-1293657-0-check | check | 0.3 | last meaningful line 0.1 h ago (6039/6039 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-1840375-0-check | ot-rb-1840375-0-check | check | 0.1 | last meaningful line 0.0 h ago (15220/15220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-1906592-2-check_digest | ot-rb-1906592-2-check_digest | check_digest | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-2600504-0-check | ot-rb-2600504-0-check | check | 2.7 | last meaningful line 0.1 h ago (15373/15373 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-1294185-16730 | 1294185 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1294660-26900 | 1294660 | check | 0.3 | last meaningful line 0.1 h ago (6039/6039 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1554987-7341 | 1554987 | drc_truth | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1629303-11341 | 1629303 | drc_truth | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1842203-14780 | 1842203 | check | 0.1 | last meaningful line 0.0 h ago (15220/15220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-326684-5351 | 326684 | macros_only_0 | 2.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-3682836-31892 | 3682836 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | otc-371561-23925 | 371561 | parent_only.clip | 0.6 |  | NO-DATA: empty log |  |
| intel2 | otc-3991567-11461 | 3991567 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| intel2 | otc-406958-15280 | 406958 | macros_only_1 | 2.0 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-685791-2272 | 685791 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (158/158 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-813281-3064 | 813281 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-88359-25092 | 88359 | lb_1995_1995 | 0.7 | last meaningful line 0.5 h ago (116/116 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | prd-s2eco-sc2h_eco_eco-1091711 | s2eco-sc2h_eco_eco | route | 1.8 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | so_344758_pg_64248 | so_344758_pg_64248 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_406555_ff_80153 | so_406555_ff_80153 | sta | 2.0 | last meaningful line -0.0 h ago (15859/15859 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | so_406555_tt_80153 | so_406555_tt_80153 | sta | 2.0 | last meaningful line -0.0 h ago (18931/18931 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1079123 | cbf_q00_s2 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (376/376 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 50.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-113412-2-check | ot-rb-113412-2-check | check | 1.5 | last meaningful line 0.2 h ago (432577/432577 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | ot-rb-1249644-0-check | ot-rb-1249644-0-check | check | 2.0 | last meaningful line 0.1 h ago (16629/16629 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | ot-rb-1900922-0-check | ot-rb-1900922-0-check | check | 1.6 | last meaningful line 0.3 h ago (11318/11318 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | ot-rb-4113416-0-check | ot-rb-4113416-0-check | check | 2.8 | last meaningful line 0.2 h ago (217032/217032 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | ot-rb-909484-0-check | ot-rb-909484-0-check | check | 2.2 | last meaningful line 0.2 h ago (333481/333481 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-3599190-8855 | 3599190 | dt2 | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-4126407-32173 | 4126407 | base | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-44202-6619 | 44202 | base | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-970081-30614 | 970081 | merged_7 | 5.4 | last meaningful line -0.0 h ago (551/551 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | prd-s2eco-c79_eco3-629485 | s2eco-c79_eco3 | route | 2.3 | last meaningful line 0.1 h ago (439/439 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | prd-s2eco-pvdf_eco3-130512 | s2eco-pvdf_eco3 | route | 2.7 | last meaningful line 0.2 h ago (482/482 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_c_ecoC-2718031-ins | s2eco-sle_su_c_ecoC-2718031-ins | drv | 1.1 | last meaningful line 1.0 h ago (35/35 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l0__cl086d85ba-682059 | s2eco-sle_su_l0 | route | 2.3 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | prd-s2eco-slw_su_l0__cl1a1c1f8f-1611433 | s2eco-slw_su_l0 | route | 1.7 | last meaningful line 0.1 h ago (399/399 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | seamrev_2d3c8baa71 | seamrev_2d3c8baa71 | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_849d1ec1aa | seamrev_849d1ec1aa | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_d4aa2128ba | seamrev_d4aa2128ba | check | 0.2 | last meaningful line 0.2 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1956522_ff_80925 | so_1956522_ff_80925 | check | 1.6 | last meaningful line 0.3 h ago (11318/11318 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_1956522_tt_80925 | so_1956522_tt_80925 | check | 1.6 | last meaningful line 0.3 h ago (11318/11318 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_83927_pg_22345 | so_83927_pg_22345 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_964883_short_c0c3f6b522 | so_964883_short_c0c3f6b522 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_cldd_ff10 | so_cldd_ff10 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2653082 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 16.5 | last meaningful line 0.1 h ago (1120/1120 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2657711 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 16.5 | last meaningful line 9.8 h ago (1485/2496 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-3826893 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 17.1 | last meaningful line 9.8 h ago (1502/2519 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | dpkit-dsdv_slice_kv512_C__t1-3154427 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 12.0 | last meaningful line 6.3 h ago (71/71 lines) | PROGRESS: computing (0.99 cores), quiet 6.26 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-dsdv_slice_lepe_mu_C__t1-392359 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 10.4 | overflow best 0.2153 last 0.3616 rows 1135 | before-window best 0.2907, window best 0.2153 | PROGRESS: overflow improved 25.9 % in window |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | 5_2_route | 21.0 | drt_violations best 128310 last 128310 rows 1 | before-window best 128310, window best 128310 | PROGRESS: drt_violations: active iteration at 85740 < best completed total 128310 (in-iter |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-1017620 | svc_hi_dsdv_svc_rs__t3 | 5_2_route | 19.4 | drt_violations best 173647 last 173647 rows 1 | before-window best 173647, window best 173647 | PROGRESS: drt_violations: active iteration at 86472 < best completed total 173647 (in-iter |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-1536641 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 9.6 | overflow best 0.1982 last 0.3401 rows 1020 | before-window best 0.7723, window best 0.1982 | PROGRESS: overflow improved 74.3 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3956230 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 10.8 | overflow best 0.1977 last 0.4034 rows 1133 | before-window best 0.2183, window best 0.1977 | PROGRESS: overflow improved 9.4 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3359057 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 2.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-1675373-10935 | 1675373 | s2close.queue | 15.0 | last meaningful line 5.8 h ago (11/11 lines) | PROGRESS: log still growing |  |
| intel2 | m11hi-nr34-grtw-rs_t6 | m11hi-nr34-grtw-rs_t6 | 5_1_grt | 19.0 | last meaningful line 16.8 h ago (1840/2859 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel2 | m11hi-nr34-pvso_t2a | m11hi-nr34-pvso_t2a | otrun_rr | 10.0 | last meaningful line 2.8 h ago (1474/1475 lines) | PROGRESS: log still growing |  |
| intel3 | m11hi-nr34-t5atta3 | m11hi-nr34-t5atta3 | otrun_rr | 7.9 | last meaningful line 0.8 h ago (1442/1443 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-hd_lep0N-656192 | hd_lep0N | 5_2_route | 19.6 | drt_violations best 6 last 6 rows 56 | before-window best 6, window best - | END-EARLY: flat low plateau at 6 violations: would end early (report mode) |  |
