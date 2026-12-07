# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 15:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 84, 'NO-DATA': 6, 'KEEP': 127, 'PROGRESS': 12, 'PAUSED': 27}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 9.0 | overflow best 0.2992 last 0.3099 rows 779 | before-window best 0.3012, window best 0.2992 | NO-PROGRESS: overflow best 0.2992 vs 0.3012 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-ot_s81sl_leaf__t8-3319466 | ot_s81sl_leaf__t8 | 3_3_place_gp | 7.4 | overflow best 0.2998 last 0.6058 rows 1080 | before-window best 0.2998, window best 0.2999 | NO-PROGRESS: overflow best 0.2999 vs 0.2998 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 20.6 | overflow best 0.2105 last 0.4164 rows 730 | before-window best 0.2105, window best 0.3937 | NO-PROGRESS: overflow best 0.3937 vs 0.2105 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (SVC-ARRIVAL decides; ne |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 5_1_grt | 9.8 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_2_route | 14.1 | drt_violations best 50721 last 50721 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 5_2_route | 8.8 | drt_violations best 38541 last 38541 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1740805 | ot_s81sl_leaf__t2 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (8642/8642 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-840327 | ot_s81sl_leaf__t62 | 5_2_route | 8.4 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1089944 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 6.1 | last meaningful line 4.8 h ago (70/70 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-2516412-8868 | 2516412 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-2373648 | cbn_q11 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4682/4682 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2075313 | dsdv_slice_c1x_C__t4 | 4_1_cts | 6.2 | last meaningful line 0.2 h ago (5902/5902 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_2_route | 2.8 | last meaningful line 0.2 h ago (382/383 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t14-2980393 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8564 last 0.9054 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3313201 | ot_s81sl_leaf__t3 | 5_1_grt | 4.7 | last meaningful line 1.0 h ago (280/1289 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2698930 | ot_s81sl_leaf__t36 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2069420 | sle_fw_v2 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1493522 | sle_sc_v1 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 5_2_route | 14.6 | drt_violations best 8 last 8 rows 50 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3833532 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.1 | last meaningful line 3.0 h ago (82/82 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | kv_hgeco | kv_hgeco | stack14_go | 1.9 | last meaningful line 1.0 h ago (87/87 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1317608-4680 | 1317608 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2843536-30788 | 2843536 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (21/21 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3112710-2363 | 3112710 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 8.6 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v3-1571629 | kv3_hgi_v3 | 5_2_route | 5.0 | drt_violations best 53805 last 53805 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v4-1537227 | kv3_hgi_v4 | 5_2_route | 5.0 | drt_violations best 53749 last 53749 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v5-1457694 | kv3_hgi_v5 | 5_2_route | 5.1 | drt_violations best 45985 last 45985 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v6-1372976 | kv3_hgi_v6 | 5_2_route | 5.3 | drt_violations best 154204 last 154204 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v7-1761641 | kv3_hgi_v7 | 5_2_route | 4.7 | drt_violations best 221098 last 221098 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v8-1499199 | kv3_hgi_v8 | 5_2_route | 5.1 | drt_violations best 207543 last 207543 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2198717 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2185451 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.5 h ago (66/66 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2184801 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2200446 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2187035 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2183898 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-2187494 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2186183 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2180400 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-2189255 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2186365 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.0 h ago (78/78 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2-190051 | kv3_pv_v2 | 3_4_place_resized | 1.3 | last meaningful line 0.1 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-170163 | kv3_pv_v3 | 3_3_place_gp | 1.3 | overflow best 0.3347 last 0.3347 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v5e-19099 | kv3_pv_v5e | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (319/319 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6n-79676 | kv3_pv_v6n | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t57-1719231 | ot_s81sl_leaf__t57 | 3_3_place_gp | 4.8 | overflow best 0.2996 last 0.4964 rows 843 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t61-1685267 | ot_s81sl_leaf__t61 | 3_3_place_gp | 4.8 | overflow best 0.219 last 0.3296 rows 716 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1766475 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.7 | last meaningful line 1.3 h ago (73/73 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1761723 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.7 | last meaningful line 1.8 h ago (98/98 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1758626 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.7 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-1188930 | dsdv_slice_c1x_C__t7 | 4_1_cts | 6.7 | last meaningful line 0.1 h ago (6561/6561 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2163163 | dsdv_slice_c1x_C__t8 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2809421 | dsdv_slice_kv512_C__t1 | 5_1_grt | 8.2 | last meaningful line 1.8 h ago (287/1292 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1741125 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (10687/10687 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-2963426 | ot_s81sl_leaf__t33 | 3_3_place_gp | 5.3 | overflow best 0.3002 last 0.362 rows 1126 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-376998 | ot_s81sl_leaf__t40 | 5_2_route | 3.9 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | abstract_exact | 18.3 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-2909724 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.3 | last meaningful line 1.8 h ago (99/99 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-686274-27176 | 686274 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-708483-21233 | 708483 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | tiles_headv3_tiles_plan | tiles_headv3_tiles_plan | plan | 2.0 | last meaningful line 0.0 h ago (863/863 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-960490 | cbx_q10 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5501/5501 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_2_route | 11.3 | drt_violations best 55315 last 55315 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 5_2_route | 12.3 | last meaningful line 0.3 h ago (279/280 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2483954 | kv3_pc_v1 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (7091/7092 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2484352 | kv3_pc_v1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7628/7628 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-651561 | kv3_pc_v1 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (7707/7707 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-234037 | ot_s81sl_leaf__t1 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-878246 | ot_s81sl_leaf__t39 | 5_1_grt | 5.6 | last meaningful line 0.5 h ago (275/1284 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-2880048 | ot_s81sl_leaf__t51 | 5_2_route | 7.5 | drt_violations best 38513 last 38513 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | abstract_exact | 13.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4065670 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 7.3 | last meaningful line 1.5 h ago (279/1285 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (22/22 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_5_place_dp | 13.3 | last meaningful line 1.5 h ago (84/84 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-322805 | ot_s81sl_leaf__t67 | 5_1_grt | 6.5 | last meaningful line 1.5 h ago (280/1290 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3880911 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 7.0 | last meaningful line 5.0 h ago (81/81 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-3668718 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (8159/8159 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-4051877-3870 | 4051877 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-436885-29640 | 436885 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | generate_abstract | 15.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 6_report | 14.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-2062594 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 3.5 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 5_1_grt | 12.6 | last meaningful line 2.5 h ago (284/1290 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2033670 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 3.5 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-1115990 | dsdv_slice_c1x_C__t6 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2046388 | dsdv_slice_c3x_C__t1 | 2_1_floorplan | 3.5 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3051710 | kv3_pc_v1 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1582/1586 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 5_1_grt | 13.0 | last meaningful line 1.0 h ago (315/1334 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2593220 | svc_hi_dsdv_svc_rs__t4_att | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (10442/10442 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | so_1703446_pg_40751 | so_1703446_pg_40751 | pg_check | 0.6 | last meaningful line 0.1 h ago (2021/2021 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-448326 | col_h10_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-456273 | col_h10_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2008495 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-808466 | col_h9_r0_p1__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-454192 | col_h9_r0_p2__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-1320271 | col_h9_r0_p2__t1 | 5_1_grt | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3934970 | col_h9_r0_p2__t1 | 5_1_grt | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1736754 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-69226 | col_h9_r0_p4__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-805677 | col_h9_r0_p5__t1 | 5_1_grt | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-3609543 | col_h9_r2__t1 | 6_report | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-3944788 | col_h9_r2__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3612564 | col_h9_r2__t1 | abstract_exact | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3615562 | col_h9_r2__t1 | abstract_exact | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-81601 | col_h9_r2__t1 | abstract_exact | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3619032 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-78121 | col_h9_r2__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3948781 | col_h9_r2__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3622999 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-81970 | col_h9_r2__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1674835-19256 | 1674835 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_3853857_pg_88257 | so_3853857_pg_88257 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_4056527_short_8a00f7d698 | so_4056527_short_8a00f7d698 | stage1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_4075022_short_b786d4d0d7 | so_4075022_short_b786d4d0d7 | stage1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_4080362_short_b9b41e6e78 | so_4080362_short_b9b41e6e78 | stage1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_1_grt | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3769532 | col_h9_r0_p2__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3770432 | col_h9_r0_p2__t1 | 5_1_grt | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3771553 | col_h9_r0_p5__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2670693 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2685204 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3532116 | col_h9_r2__t1 | abstract_exact | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3416052 | col_h9_r2__t1 | abstract_exact | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-3417158 | col_h9_r2__t1 | abstract_exact | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3782569 | col_h9_r2__t1 | abstract_exact | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2986038_pg_54693 | so_2986038_pg_54693 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3098987_ff_24646 | so_3098987_ff_24646 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3098987_tt_24646 | so_3098987_tt_24646 | s2close.queue | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1652762 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-4105209 | col_h10_r2__t1 | 3_3_place_gp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-4160181 | col_h10_r2__t1 | 3_3_place_gp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4121025 | col_h10_r2__t1 | 3_3_place_gp | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1912885 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2000989 | col_h9_r1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2015816 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1432077 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1457673 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1523880 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1414635 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1426895 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1546623 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1438530 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1560437 | col_h9_r1__t1 | 3_5_place_dp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1406932 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-1421051 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1546401 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1595316 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-1425869 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1457014 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1567496 | col_h9_r1__t1 | 3_5_place_dp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-1590706 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1487319 | col_h9_r1__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1624919 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1646793 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-1625523 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4166763 | col_h9_r2__t1 | 3_3_place_gp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-4162222 | col_h9_r2__t1 | 3_3_place_gp | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1455036 | col_h10_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1153032 | col_h10_r1__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1256618 | col_h10_r1__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv697f40c9-2340715 | col_h9_r0_p1__t1 | 5_1_grt | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2423663 | col_h9_r0_p1__t1 | 5_1_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-2158808 | col_h9_r0_p2__t1 | 5_1_grt | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-874507 | col_h9_r0_p5__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1006070 | col_h9_r0_p5__t1 | 5_2_route | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-876547 | col_h9_r2__t1 | abstract_exact | 7.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-878919 | col_h9_r2__t1 | abstract_exact | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-958786 | col_h9_r2__t1 | abstract_exact | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_518287_pg_72132 | so_518287_pg_72132 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_717875_short_3bb2ea673a | so_717875_short_3bb2ea673a | stage1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-187408 | col_h9_r0_p2__t1 | 5_1_grt | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-873056 | col_h9_r0_p3__t1 | 5_1_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-317986 | col_h9_r0_p3__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-321194 | col_h9_r0_p3__t1 | 5_1_grt | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-921246 | col_h9_r0_p4__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-288368 | col_h9_r0_p5__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-874692 | col_h9_r0_p5__t1 | 5_1_grt | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-887517 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-964910 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1004403 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-926337 | col_h9_r2__t1 | 6_report | 7.1 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-1018109 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-1041510 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1015216 | col_h9_r2__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 46.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-308148 | col_h10_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-312037 | col_h10_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-922371 | col_h9_r0_p1__t1 | 5_1_grt | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3942978 | col_h9_r0_p2__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3945196 | col_h9_r0_p2__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv8995e794-40319 | col_h9_r0_p5__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-51734 | col_h9_r0_p5__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1272789 | col_h9_r0_p5__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3409564 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-3424055 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-238420 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-246160 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-249626 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-246144 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_1_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1041146 | col_h9_r0_p5__t1 | 5_2_route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-2970730 | col_h9_r1__t1 | 3_4_place_resized | 0.5 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2950620 | col_h9_r1__t1 | 3_4_place_resized | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2958709 | col_h9_r1__t1 | 3_4_place_resized | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2930428 | col_h9_r1__t1 | 3_4_place_resized | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-665401 | col_h9_r2__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-4135074 | col_h9_r2__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-1993583 | col_h9_r2__t1 | 5_2_route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1447231-11382 | 1447231 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 26.4 | drt_violations best 484 last 2113 rows 26 | before-window best 484, window best 646 | PROGRESS: drt_violations: falling inside the active iteration (2113 -> 1861) |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_2_route | 9.4 | drt_violations best 9086 last 9086 rows 12 | before-window best 198812, window best 9086 | PROGRESS: drt_violations improved 95.4 % in window |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (11640/11640 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 13.9 | last meaningful line 9.0 h ago (296/1305 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 11.1 | drt_violations best 21 last 21 rows 52 | before-window best 37171, window best 21 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 12.3 | drt_violations best 27337 last 27337 rows 1 | before-window best 27337, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_2_route | 12.2 | drt_violations best 3801 last 3801 rows 4 | before-window best 133632, window best 3801 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 22.9 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 21.8 | last meaningful line 0.0 h ago (826/826 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_2_route | 9.0 | drt_violations best 100777 last 100777 rows 1 | before-window best 100777, window best 100777 | PROGRESS: drt_violations: active iteration at 68420 < best completed total 100777 (in-iter |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-4030867 | ot_s81sl_leaf__t75 | 3_3_place_gp | 6.9 | overflow best 0.2163 last 0.3223 rows 985 | before-window best 0.4136, window best 0.2163 | PROGRESS: overflow improved 47.7 % in window |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_2_route | 13.8 | drt_violations best 151945 last 151945 rows 1 | before-window best 151945, window best 151945 | PROGRESS: drt_violations: active iteration at 81907 < best completed total 151945 (in-iter |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2226235 | kv3_pc_v1 | 3_1_place_gp_skip_io | 5.3 | overflow best 0.2853 last 0.2853 rows 39 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2173652 | kv3_pc_v1 | 3_3_place_gp | 5.3 | overflow best 0.7707 last 0.7707 rows 18 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-1512067 | native59 | 4_1_cts | 5.8 | last meaningful line 0.1 h ago (5596/5596 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2914210 | ot_s81sl_leaf__t28 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (240/240 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-781125 | sle_fw_v1 | 4_1_cts | 6.3 | last meaningful line 0.1 h ago (147/147 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1724701 | sle_fw_v1 | 4_1_cts | 5.6 | last meaningful line 0.1 h ago (116/116 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | 4_1_cts | 6.5 | last meaningful line 0.0 h ago (170/170 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3717185 | sle_hc0 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (408/408 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (133/133 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fw_v3-2889382 | slw_fw_v3 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (110/110 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2216816 | slw_su_l1 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (5696/5696 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | eco2-base-388564 | eco2-base | - | 6.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 22.2 | LEC last write 0.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2626743 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 3.5 | last meaningful line 0.5 h ago (134/134 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1919524 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-1035088 | kv3_hgi_v1 | abstract_exact | 6.4 | last meaningful line 0.6 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-1019100 | kv3_hgi_v1 | abstract_exact | 6.4 | last meaningful line 0.9 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-1908627 | kv3_pc_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv-796703 | kv3_pv | 3_3_place_gp | 0.9 | overflow best 0.2088 last 0.2088 rows 38 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v5n-337487 | kv3_pv_v5n | 3_3_place_gp | 1.3 | overflow best 0.4735 last 0.5466 rows 7 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v7e-424710 | kv3_pv_v7e | 3_3_place_gp | 1.2 | overflow best 0.5578 last 0.5578 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pv_v8-1077856 | kv3_pv_v8 | 3_3_place_gp | 0.7 | overflow best 0.5536 last 0.5701 rows 15 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t65-3983808 | ot_s81sl_leaf__t65 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.4873 last 0.4873 rows 31 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3872662 | sle_hc0 | 1_2_yosys | 1.6 | last meaningful line 0.3 h ago (398/398 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1651131 | slw_fw_v1 | 3_5_place_dp | 4.9 | last meaningful line 0.3 h ago (132/132 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1666566 | slw_st_b_v1 | postplace_setup | 4.9 | last meaningful line 0.3 h ago (39/39 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3953098-4935 | 3953098 | gen_lint_yosys | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
