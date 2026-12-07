# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 81, 'NO-DATA': 4, 'KEEP': 144, 'PROGRESS': 11, 'PAUSED': 49}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 25.4 | drt_violations best 484 last 2113 rows 26 | before-window best 484, window best 646 | NO-PROGRESS: drt_violations best 646 vs 484 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX3-SERDES decides;  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 19.6 | overflow best 0.2105 last 0.4359 rows 673 | before-window best 0.2105, window best 0.3937 | NO-PROGRESS: overflow best 0.3937 vs 0.2105 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (SVC-ARRIVAL decides; ne |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_2_route | 13.1 | drt_violations best 50721 last 50721 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 5_2_route | 7.8 | drt_violations best 38541 last 38541 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-840327 | ot_s81sl_leaf__t62 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2516412-8868 | 2516412 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-2373648 | cbn_q11 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2075313 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.4 | last meaningful line 0.1 h ago (5695/5695 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3313201 | ot_s81sl_leaf__t3 | 5_1_grt | 4.0 | last meaningful line 0.3 h ago (280/1285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2069420 | sle_fw_v2 | 5_2_route | 5.4 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1493522 | sle_sc_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (6209/6209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 5_2_route | 13.8 | drt_violations best 8 last 8 rows 45 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-47637 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.5 | last meaningful line 5.0 h ago (83/83 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3833532 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.4 | last meaningful line 2.3 h ago (82/82 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | kv_hgeco | kv_hgeco | stack14_go | 1.2 | last meaningful line 0.3 h ago (87/87 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1317608-4680 | 1317608 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2102465-1171 | 2102465 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_2376322_pg_44697 | so_2376322_pg_44697 | pg_check | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (9853/9853 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi-990342 | kv3_hgi | abstract_exact | 5.5 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-1035088 | kv3_hgi_v1 | abstract_exact | 5.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-1019100 | kv3_hgi_v1 | abstract_exact | 5.4 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v3-1571629 | kv3_hgi_v3 | 5_2_route | 4.0 | drt_violations best 53805 last 53805 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v4-1537227 | kv3_hgi_v4 | 5_2_route | 4.0 | drt_violations best 53749 last 53749 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v5-1457694 | kv3_hgi_v5 | 5_2_route | 4.1 | drt_violations best 45985 last 45985 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v6-1372976 | kv3_hgi_v6 | 5_2_route | 4.3 | drt_violations best 154204 last 154204 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v7-1761641 | kv3_hgi_v7 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (427/428 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v8-1499199 | kv3_hgi_v8 | 5_2_route | 4.1 | drt_violations best 207543 last 207543 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2185451 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2184801 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2183898 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1632727 | kv3_pc_v1 | 3_5_place_dp | 3.9 | last meaningful line 1.8 h ago (79/79 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2186183 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2180400 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2186365 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-170163 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6n-79676 | kv3_pv_v6n | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t57-1719231 | ot_s81sl_leaf__t57 | 3_3_place_gp | 3.8 | overflow best 0.2996 last 0.3137 rows 672 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t61-1685267 | ot_s81sl_leaf__t61 | 3_3_place_gp | 3.8 | overflow best 0.2374 last 0.2374 rows 607 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1766475 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.7 | last meaningful line 0.3 h ago (73/73 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1761723 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.7 | last meaningful line 0.8 h ago (98/98 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1758626 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3804861-21904 | 3804861 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-1188930 | dsdv_slice_c1x_C__t7 | 4_1_cts | 5.7 | last meaningful line 0.1 h ago (6186/6186 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2163163 | dsdv_slice_c1x_C__t8 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2809421 | dsdv_slice_kv512_C__t1 | 5_1_grt | 7.2 | last meaningful line 0.8 h ago (287/289 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1741125 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (10371/10372 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 4_1_cts | 5.4 | last meaningful line 0.3 h ago (11318/11318 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2963426 | ot_s81sl_leaf__t33 | 3_3_place_gp | 4.3 | overflow best 0.3002 last 0.558 rows 873 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-376998 | ot_s81sl_leaf__t40 | 5_2_route | 2.9 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | abstract_exact | 17.3 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2909724 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.3 | last meaningful line 0.8 h ago (99/99 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2226451-9763 | 2226451 | s2port | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | so_1661537_pg_2236 | so_1661537_pg_2236 | pg_check | 0.3 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_plan | tiles_headv3_tiles_plan | plan | 1.0 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-3817860 | cbx_q10 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_2_route | 10.3 | last meaningful line 0.7 h ago (295/296 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 5_2_route | 11.3 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2483954 | kv3_pc_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2484352 | kv3_pc_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7229/7229 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-651561 | kv3_pc_v1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7430/7431 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-234037 | ot_s81sl_leaf__t1 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (8620/8620 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-878246 | ot_s81sl_leaf__t39 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-2880048 | ot_s81sl_leaf__t51 | 5_2_route | 6.5 | drt_violations best 38513 last 38513 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-4048829 | ot_s81sl_leaf__t66 | 5_1_grt | 6.3 | last meaningful line 1.3 h ago (282/1292 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-4052196 | ot_s81sl_leaf__t9 | 5_1_grt | 6.3 | last meaningful line 0.8 h ago (274/1283 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_2_route | 11.2 | drt_violations best 24018 last 24018 rows 2 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | generate_abstract | 12.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4065670 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 6.3 | last meaningful line 0.5 h ago (279/1283 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_5_place_dp | 12.3 | last meaningful line 0.5 h ago (84/84 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_2_route | 8.0 | drt_violations best 100777 last 100777 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-322805 | ot_s81sl_leaf__t67 | 5_1_grt | 5.5 | last meaningful line 0.5 h ago (280/1286 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-4030867 | ot_s81sl_leaf__t75 | 3_3_place_gp | 5.9 | overflow best 0.2163 last 0.2423 rows 870 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-3319466 | ot_s81sl_leaf__t8 | 3_3_place_gp | 6.4 | overflow best 0.2998 last 0.6048 rows 943 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3880911 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.0 | last meaningful line 4.0 h ago (81/81 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-3668718 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-436885-29640 | 436885 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_658980_pg_45669 | so_658980_pg_45669 | pg_check | 0.4 | last meaningful line 0.1 h ago (27/27 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-2062594 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.8 h ago (129/129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 5_1_grt | 11.6 | last meaningful line 1.5 h ago (284/1288 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2033670 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-1115990 | dsdv_slice_c1x_C__t6 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2046388 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.8 h ago (134/134 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2593220 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (10279/10279 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | so_1703446_ff_40751 | so_1703446_ff_40751 | sta | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1703446_tt_40751 | so_1703446_tt_40751 | sta | 0.1 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-448326 | col_h10_r1__t1 | 5_2_route | 5.5 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-456273 | col_h10_r1__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2008495 | col_h9_r0_p1__t1 | 4_1_cts | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-808466 | col_h9_r0_p1__t1 | 5_1_grt | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-454192 | col_h9_r0_p2__t1 | 5_1_grt | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-1320271 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3934970 | col_h9_r0_p2__t1 | 5_1_grt | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1736754 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-69226 | col_h9_r0_p4__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-805677 | col_h9_r0_p5__t1 | 5_1_grt | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3941978 | col_h9_r0_p6__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-14701 | col_h9_r1__t1 | 6_report | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3592968 | col_h9_r2__t1 | 5_3_fillcell | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3604720 | col_h9_r2__t1 | 5_3_fillcell | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-3609543 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-3944788 | col_h9_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3612564 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3615562 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-81601 | col_h9_r2__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3619032 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-78121 | col_h9_r2__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3948781 | col_h9_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3622999 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-81970 | col_h9_r2__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3951424 | col_h9_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1674835-19256 | 1674835 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_1_grt | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_1_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3769532 | col_h9_r0_p2__t1 | 5_1_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3770432 | col_h9_r0_p2__t1 | 5_1_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3771553 | col_h9_r0_p5__t1 | 5_1_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3532116 | col_h9_r2__t1 | 5_2_route | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3309530 | col_h9_r2__t1 | abstract_exact | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3416052 | col_h9_r2__t1 | 5_3_fillcell | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-3417158 | col_h9_r2__t1 | generate_abstract | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3417971 | col_h9_r2__t1 | abstract_exact | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3782569 | col_h9_r2__t1 | 5_2_route | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2366608_short_17a1326527 | so_2366608_short_17a1326527 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2426793_short_af7f4c716b | so_2426793_short_af7f4c716b | generate_abstract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-4045380 | col_h10_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-4105209 | col_h10_r2__t1 | 1_1_yosys_canonicalize | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4057428 | col_h10_r2__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-4160181 | col_h10_r2__t1 | 1_1_yosys_canonicalize | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4121025 | col_h10_r2__t1 | 1_2_yosys | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3178031 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3183587 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-3174396 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-4183861 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4152393 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3816739 | col_h9_r0_p4__t1 | 3_4_place_resized | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-4101118 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-197853 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-225431 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-263795 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-206229 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-212505 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-234691 | col_h9_r1__t1 | 2_1_floorplan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-213080 | col_h9_r1__t1 | 2_1_floorplan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-286821 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-284666 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-297334 | col_h9_r1__t1 | 1_2_yosys | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-227368 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-360097 | col_h9_r1__t1 | 1_2_yosys | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-282244 | col_h9_r1__t1 | synth_odb_v | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-348063 | col_h9_r1__t1 | 1_2_yosys | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-236450 | col_h9_r1__t1 | 2_1_floorplan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-356662 | col_h9_r1__t1 | 1_2_yosys | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-361577 | col_h9_r1__t1 | 1_2_yosys | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4166763 | col_h9_r2__t1 | 1_2_yosys | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-4162222 | col_h9_r2__t1 | 1_2_yosys | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-3720595-19967 | 3720595 | macros_only_3 | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1455036 | col_h10_r1__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1153032 | col_h10_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1256618 | col_h10_r1__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv697f40c9-2340715 | col_h9_r0_p1__t1 | 5_1_grt | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2423663 | col_h9_r0_p1__t1 | 5_1_grt | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-2158808 | col_h9_r0_p2__t1 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-874507 | col_h9_r0_p5__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1006070 | col_h9_r0_p5__t1 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-248875 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-876547 | col_h9_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-281582 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-300889 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-273368 | col_h9_r2__t1 | 6_report | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-878919 | col_h9_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-309806 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-317131 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-312813 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-958786 | col_h9_r2__t1 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-595276 | col_h9_r2__t1 | abstract_exact | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 15.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 16.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-187408 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-873056 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-317986 | col_h9_r0_p3__t1 | 5_1_grt | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3232232 | col_h9_r0_p3__t1 | 5_1_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3246256 | col_h9_r0_p3__t1 | 5_1_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-3263717 | col_h9_r0_p3__t1 | 5_1_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-321194 | col_h9_r0_p3__t1 | 5_1_grt | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-921246 | col_h9_r0_p4__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-288368 | col_h9_r0_p5__t1 | 5_1_grt | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-874692 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-887517 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-964910 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1004403 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-926337 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-1018109 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-987946 | col_h9_r2__t1 | abstract_exact | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-1041510 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1015216 | col_h9_r2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 45.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-308148 | col_h10_r1__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-312037 | col_h10_r1__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-922371 | col_h9_r0_p1__t1 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3942978 | col_h9_r0_p2__t1 | 5_1_grt | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3945196 | col_h9_r0_p2__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 5_2_route | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3677995 | col_h9_r0_p4__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv8995e794-40319 | col_h9_r0_p5__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-51734 | col_h9_r0_p5__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1272789 | col_h9_r0_p5__t1 | 5_2_route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1154929 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-1154920 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1167055 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1182660 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-1286679 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1208518 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1249884 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__cl87f3ff59-3955237 | col_h9_r2__t1 | abstract_exact | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-3422212 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3956013 | col_h9_r2__t1 | abstract_exact | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-3432441 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-3443504 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3451103 | col_h9_r2__t1 | abstract_exact | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3963125 | col_h9_r2__t1 | abstract_exact | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3709997 | col_h9_r2__t1 | abstract_exact | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_1546892_short_dadd44168c | so_1546892_short_dadd44168c | stage1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2115655 | col_h9_r0_p3__t1 | 5_1_grt | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_1_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1041146 | col_h9_r0_p5__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-665401 | col_h9_r2__t1 | 5_2_route | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-4135074 | col_h9_r2__t1 | 5_2_route | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-1993583 | col_h9_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1447231-11382 | 1447231 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_1_grt | 2.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_2_route | 8.4 | drt_violations best 9086 last 9086 rows 12 | before-window best 198812, window best 9086 | PROGRESS: drt_violations improved 95.4 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 12.9 | last meaningful line 8.0 h ago (296/1304 lines) | PROGRESS: computing (0.97 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 10.1 | drt_violations best 21 last 21 rows 13 | before-window best 37171, window best 21 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 11.3 | drt_violations best 27337 last 27337 rows 1 | before-window best 27337, window best 27337 | PROGRESS: drt_violations: active iteration at 15644 < best completed total 27337 (in-itera |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 21.9 | LEC last write 0.3 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.8 | last meaningful line 0.0 h ago (763/763 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 5_2_route | 14.0 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 5_2_route | 13.1 | drt_violations best 15968 last 15968 rows 2 | before-window best 98078, window best 15968 | PROGRESS: drt_violations improved 83.7 % in window |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_2_route | 12.8 | drt_violations best 151945 last 151945 rows 1 | before-window best 151945, window best 151945 | PROGRESS: drt_violations: active iteration at 94568 < best completed total 151945 (in-iter |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 5_1_grt | 12.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | ap-render-dpkit-ot_s81sl_leaf__t14-837923-173334 | ap-render-dpkit-ot_s81sl_leaf__t14-837923 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:21154 -> 10:8363 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ap-render-ppr-dpkit-ot_s81sl_leaf__t2-1740805-1545-2046328 | ap-render-ppr-dpkit-ot_s81sl_leaf__t2-1740805-1545 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8385/8385 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 4_1_cts | 8.8 | last meaningful line 0.1 h ago (9516/9516 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2210729 | kv3_pc_v1 | 2_4_floorplan_pdn | 4.3 | last meaningful line 3.3 h ago (68/68 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2226235 | kv3_pc_v1 | 2_1_floorplan | 4.3 | last meaningful line 3.3 h ago (1344/1344 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2173652 | kv3_pc_v1 | 3_1_place_gp_skip_io | 4.3 | overflow best 0.9968 last 0.9968 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-1512067 | native59 | 4_1_cts | 4.8 | last meaningful line 4.3 h ago (5335/5335 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1740805 | ot_s81sl_leaf__t2 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (8385/8385 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 8.0 | overflow best 0.2992 last 0.5017 rows 668 | before-window best 0.3028, window best 0.2992 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-781125 | sle_fw_v1 | 4_1_cts | 5.3 | last meaningful line 4.0 h ago (130/130 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1724701 | sle_fw_v1 | 4_1_cts | 4.6 | last meaningful line 4.1 h ago (57/57 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | 4_1_cts | 5.5 | last meaningful line 4.0 h ago (126/126 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 5.5 | last meaningful line 4.0 h ago (120/120 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fw_v3-2889382 | slw_fw_v3 | 4_1_cts | 3.6 | last meaningful line 3.5 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2216816 | slw_su_l1 | 4_1_cts | 4.3 | last meaningful line 4.0 h ago (5262/5262 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.1 | last meaningful line 3.8 h ago (70/70 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | eco2-base-388564 | eco2-base | - | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 21.2 | LEC last write 4.7 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | phscan-3629434 | phscan | - | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-native59-1512067-3781800 | ppr-dpkit-native59-1512067 | - | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-ot_s81sl_leaf__t14-837923-1797900 | ppr-dpkit-ot_s81sl_leaf__t14-837923 | tcl | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-ot_s81sl_leaf__t2-1740805-1545924 | ppr-dpkit-ot_s81sl_leaf__t2-1740805 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8385/8385 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-sle_fw_v1__cl9d029624-781125-4040829 | ppr-dpkit-sle_fw_v1 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-sle_fw_v1__clf58b4dfb-1724701-697979 | ppr-dpkit-sle_fw_v1 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-sle_hc0__cl05696ed1-426926-157092 | ppr-dpkit-sle_hc0 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-slw_fe_v1__clfe325744__cl08d14f0d--3482549 | ppr-dpkit-slw_fe_v1 | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-slw_fw_v3-2889382-1277977 | ppr-dpkit-slw_fw_v3-2889382 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-slw_su_l1__clcc9d0155-2216816-437541 | ppr-dpkit-slw_su_l1 | - | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944-974389 | ppr-dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944 | tcl | 1.7 | last meaningful line 0.6 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2626743 | dsdv_slice_c1x_C__t3 | sdc_lint | 2.5 | last meaningful line 2.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2194776 | kv3_pc | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (307/307 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2198717 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.2258 last 0.2274 rows 39 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2200446 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.6491 last 0.6491 rows 27 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2187035 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-2187494 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.0987 last 0.0987 rows 46 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2189255 | kv3_pc_v1 | 3_3_place_gp | 3.1 | overflow best 0.2028 last 0.2028 rows 40 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v1e-3248110 | kv3_pv_v1e | 3_3_place_gp | 0.9 | overflow best 0.2054 last 0.2054 rows 36 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v2-190051 | kv3_pv_v2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v5e-19099 | kv3_pv_v5e | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (85/85 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v5n-337487 | kv3_pv_v5n | rtl_lint | 0.3 | last meaningful line 0.0 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v7-3274043 | kv3_pv_v7 | 3_3_place_gp | 0.9 | overflow best 0.6295 last 0.6295 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v7e-424710 | kv3_pv_v7e | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (345/345 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v8e-3263459 | kv3_pv_v8e | 3_3_place_gp | 0.9 | overflow best 0.2155 last 0.2155 rows 37 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pve-3265295 | kv3_pve | 3_3_place_gp | 0.9 | overflow best 0.2019 last 0.2019 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t65-3983808 | ot_s81sl_leaf__t65 | 1_1_yosys_canonicalize | 0.6 | last meaningful line 0.5 h ago (38/38 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3872662 | sle_hc0 | 1_2_yosys | 0.6 | last meaningful line 0.5 h ago (59/59 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1651131 | slw_fw_v1 | 3_4_place_resized | 3.9 | repair_Remaining best 87646 last 87646 rows 211 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1666566 | slw_st_b_v1 | 3_4_place_resized | 3.9 | last meaningful line 0.3 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3953098-4935 | 3953098 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
