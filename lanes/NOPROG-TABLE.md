# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 123, 'NO-DATA': 16, 'KEEP': 151, 'EXCLUDED': 7, 'PROGRESS': 7, 'PAUSED': 99}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2483954 | kv3_pc_v1 | 5_1_grt | 5.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-651561 | kv3_pc_v1 | 5_1_grt | 5.6 | grt rounds 1 overflow 5:20393 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:6227 -> 10:1007 | GRT-LABEL: DESIGN-FAIL: overflow 1007 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3263502 | dsdv_slice_iq_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (311/313 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-91267 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (309/310 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1360865 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8282 last 0.8282 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1__r88f4bfb40-1363563 | kv3_hg_v1__r88f4bfb40 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.749 last 0.749 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1__r8dffc461a-1367172 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8806 last 0.8806 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-1368977 | kv3_hg_v1p3__r81da466fe | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8732 last 0.8732 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-1370853 | kv3_hg_v1p3__r838481cd7 | 3_1_place_gp_skip_io | 0.7 | last meaningful line -0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r8c662a835-1371542 | kv3_hg_v1p3__r8c662a835 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8809 last 0.8809 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p4-1371952 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7151 last 0.7151 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p6-1373865 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (559/559 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1235919 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 4_1_cts | 2.1 | last meaningful line 0.3 h ago (6762/6762 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6569/6569 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 4_1_cts | 1.1 | last meaningful line 0.3 h ago (7161/7161 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 4_1_cts | 1.5 | last meaningful line 0.8 h ago (7182/7182 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 4_1_cts | 1.1 | last meaningful line 0.3 h ago (7194/7194 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 4_1_cts | 2.0 | last meaningful line 1.0 h ago (7265/7265 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1562314 | ot_s81sl_leaf__t2 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (307/307 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1363545 | ot_s81sl_leaf__t24 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (301/302 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-223294 | ot_s81sl_leaf__t28 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3213890 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.5 | overflow best 0.3028 last 0.5465 rows 242 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-3432167 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.4 | overflow best 0.3044 last 0.3079 rows 175 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t75-3096198 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.5 | overflow best 0.3077 last 0.6045 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-2709256 | ot_s81sl_leaf__t8 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1364728 | serdes__t15 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (329/329 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-2387835 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 1.8 | last meaningful line 1.3 h ago (99/99 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-279950 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 1.0 | last meaningful line 0.5 h ago (87/87 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2951245-22364 | 2951245 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3916380_pg_65862 | so_3916380_pg_65862 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_528770_ff_31719 | so_528770_ff_31719 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_528770_tt_31719 | so_528770_tt_31719 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_942000_ff_47707 | so_942000_ff_47707 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_942000_tt_47707 | so_942000_tt_47707 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-3003447 | dsdv_slice_c1x_C__t4 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2467624_short_b51199abd0 | so_2467624_short_b51199abd0 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2701954_pg_29312 | so_2701954_pg_29312 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2958306_pg_27093 | so_2958306_pg_27093 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hgi_v4-1537227 | kv3_hgi_v4 | generate_abstract | 8.5 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-2174827 | ot_s81sl_kv_leaf__t3 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (300/301 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2175075 | ot_s81sl_leaf__t17 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (306/307 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t23-2175475 | ot_s81sl_leaf__t23 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (305/306 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-2185059 | ot_s81sl_leaf__t25 | 5_2_route | 2.3 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-2185247 | ot_s81sl_leaf__t4 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2185714 | ot_s81sl_leaf__t40 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (308/309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t50-2179211 | ot_s81sl_leaf__t50 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-2179459 | ot_s81sl_leaf__t53 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (298/299 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t55-2182807 | ot_s81sl_leaf__t55 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (296/296 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2170822 | ot_s81sl_leaf__t70 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (301/302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-2183031 | ot_s81sl_leaf__t71 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-2476557-12312 | 2476557 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2301673_short_23763255e0 | so_2301673_short_23763255e0 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | so_2496757_short_1dfd6f4870 | so_2496757_short_1dfd6f4870 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_plan | tiles_headv3_tiles_plan | plan | 1.3 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-960490 | cbx_q10 | 5_2_route | 3.9 | drt_violations best 31721 last 31721 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_kv512_C__t1-3721496 | dsdv_slice_kv512_C__t1 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 5_2_route | 15.5 | drt_violations best 50023 last 50023 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-779212 | kv3_pc | 4_1_cts | 2.0 | last meaningful line 0.5 h ago (4673/4673 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2484352 | kv3_pc_v1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-636095 | ot_s81sl_leaf__t1 | 5_2_route | 2.0 | last meaningful line 0.3 h ago (177/177 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t22-652999 | ot_s81sl_leaf__t22 | 4_1_cts | 2.0 | last meaningful line 0.3 h ago (6275/6275 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t26-654839 | ot_s81sl_leaf__t26 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (297/299 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-656561 | ot_s81sl_leaf__t35 | 5_2_route | 2.0 | last meaningful line 0.8 h ago (290/291 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-1110637 | ot_s81sl_leaf__t36 | 4_1_cts | 1.9 | last meaningful line 0.8 h ago (5425/5425 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-657273 | ot_s81sl_leaf__t43 | 5_1_grt | 2.0 | last meaningful line 0.7 h ago (300/1308 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-658678 | ot_s81sl_leaf__t44 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (295/295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-660037 | ot_s81sl_leaf__t5 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (295/296 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-994504 | ot_s81sl_leaf__t51 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (297/297 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-209213 | ot_s81sl_leaf__t61 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-662081 | ot_s81sl_leaf__t72 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (321/1334 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 6_report | 15.4 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 2.7 | overflow best 0.3103 last 0.5243 rows 84 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-662474 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.0 | overflow best 0.2975 last 0.408 rows 177 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1571436 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 1.7 | last meaningful line 0.3 h ago (314/316 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | epic_goldberg | epic_goldberg | fresh_drc | 0.0 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_1_grt | 1.9 | last meaningful line 1.0 h ago (1233/1248 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2581294-1266 | 2581294 | sqh_pads | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-579128-9473 | 579128 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3736794 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (296/297 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b1__t1-1649941 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (263/1276 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1650912 | ot_s81_spine_h9r0c__t1 | 5_2_route | 3.4 | drt_violations best 30560 last 30560 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-3725588 | ot_s81sl_kv_leaf__t4 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (302/303 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-3725660 | ot_s81sl_kv_leaf__t5 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (307/308 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3740542 | ot_s81sl_leaf__t10 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3741532 | ot_s81sl_leaf__t12 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (299/300 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 3_3_place_gp | 0.7 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-396938 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.8 | overflow best 0.3 last 0.5279 rows 92 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1787017 | ot_s81sl_leaf__t52 | 3_3_place_gp | 1.0 | overflow best 0.3271 last 0.3271 rows 37 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_2_route | 2.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3981341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | STAGE1_ADVISORY | 2.2 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-108469 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3748025 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 2.3 | last meaningful line 1.3 h ago (2459/3465 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | ladder-hgi-kitM9-560867 | ladder-hgi-kitM9 | 5_1_grt | 1.7 | last meaningful line 1.3 h ago (376/1417 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1568654-20036 | 1568654 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (31/31 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2121650-20601 | 2121650 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2643596-17044 | 2643596 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-285204-17041 | 285204 | deck_pin | 1.9 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-3640333-4445 | 3640333 | pg | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | abstract_exact | 18.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | abstract_exact | 17.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-3251450 | dsdv_slice_c1x_C__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-47604 | dsdv_slice_c1x_C__t10 | 5_1_grt | 1.4 | last meaningful line 0.4 h ago (192/192 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2033670 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 7.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2046388 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.0 | last meaningful line 0.8 h ago (60/60 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-794310 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 1.1 | last meaningful line 0.3 h ago (193/193 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-1586719 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 0.8 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v3-1679945 | kv3_hg_v3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9971 last 0.9971 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 2_1_floorplan | 0.7 | repair_Viol best 1691 last 1691 rows 922 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 2_1_floorplan | 0.7 | last meaningful line 0.5 h ago (123/123 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 2_1_floorplan | 0.6 | repair_Viol best 2755 last 2755 rows 435 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wo-1909180 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor-1915607 | kv3_io_cor | 3_3_place_gp | 0.7 | overflow best 0.4004 last 0.4026 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (7301/7301 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (7202/7202 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 4_1_cts | 1.5 | last meaningful line 0.8 h ago (9340/9340 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_2_route | 4.7 | last meaningful line 0.7 h ago (389/390 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-3648059 | ot_s81sl_leaf__t59 | 5_2_route | 1.7 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 3_4_place_resized | 2.0 | repair_Remaining best 95873 last 95873 rows 297 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 3.1 | last meaningful line 0.3 h ago (177/177 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3862577 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.8 h ago (74/74 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2834857 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 1.9 | last meaningful line 0.3 h ago (318/319 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | ladder-pv-kitM11-3560660 | ladder-pv-kitM11 | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (241/241 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-3381906-32495 | 3381906 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3404245-15919 | 3404245 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3406504-29209 | 3406504 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3407706-22847 | 3407706 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3412063-9882 | 3412063 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3413596-11800 | 3413596 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3414942-32285 | 3414942 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3420514-17705 | 3420514 | gen | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3453914-13433 | 3453914 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_180770_short_88b5ba4cec | so_180770_short_88b5ba4cec | abstract_exact | 1.4 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | so_181932_pg_8893 | so_181932_pg_8893 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_921172_short_b7bc11a3f7 | so_921172_short_b7bc11a3f7 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-2900028 | col_h10_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2376430 | col_h10_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3105243 | col_h10_r1__t1 | synth_odb_v | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3880199 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-4065786 | col_h9_r0_p2__t1 | 3_5_place_dp | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2430706 | col_h9_r0_p2__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3576708 | col_h9_r0_p3__t1 | 3_5_place_dp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2913812 | col_h9_r0_p3__t1 | 5_2_route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2378693 | col_h9_r0_p3__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-3825741 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3729291 | col_h9_r0_p5__t1 | 3_4_place_resized | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3690131 | col_h9_r0_p5__t1 | 3_5_place_dp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-386087 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2462560 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2544175 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2565014 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1433467 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-106074 | col_h9_r2__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-4175628 | col_h9_r2__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-2082349 | col_h9_r2__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-56605 | col_h9_r2__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-113682 | col_h9_r2__t1 | 3_1_place_gp_skip_io | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2492486 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | otc-1048884-16716 | 1048884 | extract | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2409584-790 | 2409584 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3969422-5627 | 3969422 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4064644-27109 | 4064644 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | phscan-3015856 | phscan | 4_1_cts | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_3809453_pg_6967 | so_3809453_pg_6967 | pg_check | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 3_5_place_dp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_1_grt | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3769532 | col_h9_r0_p2__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3770432 | col_h9_r0_p2__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2041062 | col_h9_r0_p4__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3771553 | col_h9_r0_p5__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1176842-32492 | 1176842 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2449682-14462 | 2449682 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2623942-4886 | 2623942 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1652762 | col_h10_r0_p4__t1 | 5_1_grt | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-4148485 | col_h10_r2__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2467910 | col_h10_r2__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-2479403 | col_h10_r2__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-4150540 | col_h10_r2__t1 | sdc_lint | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2476466 | col_h10_r2__t1 | 5_2_route | 3.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-2497347 | col_h10_r2__t1 | 5_2_route | 3.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-2470727 | col_h10_r2__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-2521348 | col_h10_r2__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 4_1_cts | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2472196 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2508608 | col_h9_r1__t1 | 5_1_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2469528 | col_h9_r1__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2519522 | col_h9_r1__t1 | 5_1_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1912885 | col_h9_r1__t1 | 5_2_route | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2000989 | col_h9_r1__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2507269 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2015816 | col_h9_r1__t1 | 5_2_route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2513768 | col_h9_r1__t1 | 5_1_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 4_1_cts | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2505027 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2662627 | col_h9_r1__t1 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2510907 | col_h9_r1__t1 | 5_1_grt | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 4_1_cts | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2666076 | col_h9_r1__t1 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2668763 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2687687 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 4_1_cts | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 4_1_cts | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 4_1_cts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 4_1_cts | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2231713 | col_h10_r1__t1 | 1_1_yosys_canonicalize | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2318402 | col_h10_r1__t1 | 1_1_yosys_canonicalize | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cld01bb4ae-1428048 | col_h10_r1__t1 | 3_1_place_gp_skip_io | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2340817 | col_h9_r0_p1__t1 | 1_2_yosys | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-959500 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2278677 | col_h9_r0_p3__t1 | 1_1_yosys_canonicalize | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-684582 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2408780 | col_h9_r0_p4__t1 | 1_2_yosys | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-2174562 | col_h9_r0_p5__t1 | 1_2_yosys | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2159235 | col_h9_r0_p5__t1 | 1_1_yosys_canonicalize | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p6__t1__pv0012ba28-757955 | col_h9_r0_p6__t1 | 3_3_place_gp | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-911906 | col_h9_r1__t1 | 3_3_place_gp | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2487032 | col_h9_r1__t1 | 2_1_floorplan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 19.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2977758 | col_h10_r2__t1 | 5_2_route | 1.2 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3490347 | col_h9_r0_p1__t1 | 3_4_place_resized | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | reg_fanout | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2579880 | col_h9_r0_p3__t1 | reg_fanout | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-167862 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf71da13a-144832 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-229710 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-74859 | col_h9_r1__t1 | 3_5_place_dp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-4190596 | col_h9_r1__t1 | 3_5_place_dp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-77557 | col_h9_r1__t1 | 3_5_place_dp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-503578 | col_h9_r2__t1 | 3_5_place_dp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2041230-32679 | 2041230 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-325987-150 | 325987 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 3_5_place_dp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2608501 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2643587 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-3081062 | col_h9_r0_p3__t1 | 2_4_floorplan_pdn | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2917481 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2869537 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc1b82625-2458920 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1711685 | col_h9_r0_p6__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-3384013 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3158708 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3216253 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3256312 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-3259271 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3298129 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | otc-2988397-23037 | 2988397 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3633533-12003 | 3633533 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3633554-6956 | 3633554 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | 5_2_route | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1382918 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_1_grt | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3977691-2136 | 3977691 | s2close.queue | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-554116-20175 | 554116 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | signs81-rtB | signs81-rtB | 5_2_route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-kv3_hgi_v5-1457694 | kv3_hgi_v5 | 5_2_route | 8.6 | drt_violations best 18 last 21 rows 54 | before-window best 45985, window best 18 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-kv3_hgi_v6-1372976 | kv3_hgi_v6 | 5_2_route | 8.8 | drt_violations best 256 last 256 rows 8 | before-window best 154204, window best 256 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc14 | dpkit-kv3_hgi_v7-1761641 | kv3_hgi_v7 | 5_2_route | 8.2 | drt_violations best 93 last 93 rows 11 | before-window best 221098, window best 93 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-kv3_hgi_v8-1499199 | kv3_hgi_v8 | 5_2_route | 8.6 | drt_violations best 100 last 114 rows 18 | before-window best 207543, window best 100 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_2_route | 14.5 | drt_violations best 30 last 30 rows 7 | before-window best 55315, window best 30 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-serdes__t16-4167853 | serdes__t16 | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t16-597875 | serdes__t16 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | ap-render-7b04220cb1a1-2139018 | ap-render-7b04220cb1a1 | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ap-render-otc-1045124-8352-1197350 | ap-render-otc-1045124-8352 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-292132 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2103 last 0.2103 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-781125 | sle_fw_v1 | 4_1_cts | 9.8 | last meaningful line 0.1 h ago (5822/5822 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | 5_1_grt | 10.0 | last meaningful line 0.2 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 10.0 | last meaningful line 0.1 h ago (9351/9351 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 25.7 | LEC last write 1.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1045124-8352 | 1045124 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1539058-27946 | 1539058 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2159301-11412 | 2159301 | deck_pin | 1.9 | last meaningful line 1.8 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2159511-5149 | 2159511 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2174083-10491 | 2174083 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2177528-19190 | 2177528 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2178429-29182 | 2178429 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2188146-13606 | 2188146 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2763014-13226 | 2763014 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2763018-12024 | 2763018 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2918377-22686 | 2918377 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2918385-7502 | 2918385 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2939897-28221 | 2939897 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2941676-11775 | 2941676 | exact | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2947761-5081 | 2947761 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3511840-11099 | 3511840 | deck_pin | 1.4 | last meaningful line 1.3 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3533737-28337 | 3533737 | merged.clip | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-422121-16127 | 422121 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-821947-8787 | 821947 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-bk_sel__t2-208082 | bk_sel__t2 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (331/332 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-2373648 | cbn_q11 | 5_2_route | 4.6 | last meaningful line 1.8 h ago (287/288 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1957976 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 1.1 | overflow best 0.7481 last 0.7481 rows 8 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1958301 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (43/43 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1958437 | dsdv_slice_c1x_C__t9 | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (194/194 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1958093 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (44/44 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1958659 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.1 | last meaningful line 0.5 h ago (192/192 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-gunit__t1-468746 | gunit__t1 | 5_2_route | 2.1 | last meaningful line 0.5 h ago (1303/1304 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-1569643 | hd_lep0N | 3_3_place_gp | 1.5 | overflow best 0.2427 last 0.2427 rows 40 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_2_route | 6.5 | drt_violations best 146301 last 146301 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | 4_1_cts | 1.5 | last meaningful line 0.8 h ago (4323/4323 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (57/57 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573107 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (48/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-581381 | kv3_pc_v1 | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-200335 | ot_s81sl_leaf__t34 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (295/296 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl501e5681-209724 | ot_s81sl_leaf__t54 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (292/293 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-212053 | ot_s81sl_leaf__t6 | 4_1_cts | 2.3 | last meaningful line 0.8 h ago (7423/7423 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-serdes__t14-1199746 | serdes__t14 | 3_3_place_gp | 1.7 | overflow best 0.563 last 0.563 rows 54 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 5 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-3575534 | slw_su_c | 3_3_place_gp | 3.2 | overflow best 0.3008 last 0.3587 rows 218 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (12584/12584 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-413024 | svc_hi_dsdv_svc_rs__t1 | STAGE1_ADVISORY | 2.2 | last meaningful line 1.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-278681 | svc_hi_dsdv_svc_rs__t5 | STAGE1_ADVISORY | 2.2 | last meaningful line 1.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (335/337 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 2.0 | overflow best 0.1951 last 0.1951 rows 42 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-hg-kitM11-1172890 | ladder-hg-kitM11 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (291/291 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM11-1193056 | ladder-lep0N-kitM11 | 5_1_grt | 1.7 | last meaningful line 1.0 h ago (364/1371 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2469682-27299 | 2469682 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (13/13 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2626743 | dsdv_slice_c1x_C__t3 | STAGE1_ADVISORY | 7.0 | last meaningful line 4.1 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hg-3453583 | kv3_hg | 2_1_floorplan | 1.7 | last meaningful line 0.1 h ago (536/536 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v3-1571629 | kv3_hgi_v3 | generate_abstract | 8.5 | last meaningful line 0.0 h ago (69/69 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3872662 | sle_hc0 | 3_3_place_gp | 5.1 | overflow best 0.7323 last 0.7323 rows 28 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3621134-8521 | 3621134 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3640259-9497 | 3640259 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ckfix_t14_12 | ckfix_t14_12 | drt | 0.1 | last meaningful line 0.1 h ago (217/217 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | compassionate_kilby | compassionate_kilby | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-170997 | dsdv_slice_c1x_C__t6 | sdc_lint | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-464283 | dsdv_slice_c1x_C__t7 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-451717 | dsdv_slice_c1x_C__t8 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-426092 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 9.9 | last meaningful line 0.0 h ago (271/271 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-751054 | ot_s81_spine_h9r2__t1 | s2bal | 3.5 | last meaningful line 1.0 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-4024377 | ot_s81sl_leaf__t54 | 4_1_cts | 1.6 | last meaningful line 0.5 h ago (3830/3830 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t62-2292680 | ot_s81sl_leaf__t62 | 1_1_yosys_canonicalize | 0.3 | last meaningful line 0.3 h ago (135/135 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 3_3_place_gp | 2.1 | overflow best 0.3034 last 0.4123 rows 261 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t12-2173145 | serdes__t12 | 5_2_route | 2.3 | last meaningful line 0.5 h ago (323/324 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | abstract_exact | 21.8 | last meaningful line 4.0 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t2-2173912 | serdes__t2 | 5_2_route | 2.3 | last meaningful line 0.4 h ago (327/328 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 2.3 | last meaningful line 0.2 h ago (16/16 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1292059-13764 | 1292059 | s2port2 | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 0.5 | last meaningful line 0.5 h ago (11/11 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | phscan-1079774 | phscan | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t50-2179211-2411389 | ppr-dpkit-ot_s81sl_leaf__t50-2179211 | 5_2_route | 0.2 | last meaningful line 0.1 h ago (304/305 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t53__clb66fa5cb-218-2108307 | ppr-dpkit-ot_s81sl_leaf__t53 | 5_2_route | 0.5 | last meaningful line 0.3 h ago (293/294 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t55-2182807-1816417 | ppr-dpkit-ot_s81sl_leaf__t55-2182807 | tcl | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t71-2183031-1515873 | ppr-dpkit-ot_s81sl_leaf__t71-2183031 | tcl | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t74-994901 | ot_s81sl_leaf__t74 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (168/168 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1463513 | serdes__t15 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-serdes__t4-1455725 | serdes__t4 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 14 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-serdes__t4-2258846 | serdes__t4 | 3_3_place_gp | 1.4 | overflow best 0.231 last 0.231 rows 78 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | gracious_wilbur | gracious_wilbur | fresh_drc | 2.2 | last meaningful line 0.0 h ago (56/56 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1945799-3554 | 1945799 | static | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1977542-7101 | 1977542 | deck_pin | 1.6 | last meaningful line 1.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2052537-20197 | 2052537 | deck_pin | 1.5 | last meaningful line 1.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 4.1 | last meaningful line 4.0 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-528329-27440 | 528329 | psm | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-739152-20307 | 739152 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-916809-26255 | 916809 | sqh_s2 | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2085094-15033 | 2085094 | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-305502-28931 | 305502 | macros_only_1 | 1.9 | last meaningful line 0.0 h ago (113/113 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-348186-28333 | 348186 | macros_only_5 | 1.8 | last meaningful line 0.0 h ago (40/40 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-987147-22164 | 987147 | macros_only_0 | 1.5 | last meaningful line 0.0 h ago (194/194 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
